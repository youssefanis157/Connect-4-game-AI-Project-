import unittest

from agents.simple_reflex import SimpleReflexAgent
from agents.uninformed_search import BFSAgent, DFSAgent
from agents.informed_search import GreedyAgent, AStarAgent
from agents.minimax import DepthLimitedMinimaxAgent, AlphaBetaAgent
from agents.logical import ForwardChainingAgent, BackwardChainingAgent
from game.board import PLAYER_ONE, PLAYER_TWO, create_board, get_valid_moves
from game.rules import other_player
from logic.inference import Rule, backward_chain, forward_chain


class AgentTests(unittest.TestCase):
    def test_all_agents_return_legal_move_on_empty_board(self):
        agents = [
            SimpleReflexAgent(),
            BFSAgent(max_depth=3, max_nodes=300),
            DFSAgent(max_depth=3, max_nodes=300),
            GreedyAgent(),
            AStarAgent(max_depth=3, max_nodes=300),
            DepthLimitedMinimaxAgent(depth=3),
            AlphaBetaAgent(depth=3),
            ForwardChainingAgent(),
            BackwardChainingAgent(),
        ]
        board = create_board()
        legal_moves = get_valid_moves(board)
        for agent in agents:
            with self.subTest(agent=agent.name):
                move = agent.choose_move(board, PLAYER_ONE)
                self.assertIn(move, legal_moves)

    def test_simple_reflex_takes_immediate_win(self):
        board = create_board()
        board[5][0:3] = [PLAYER_ONE, PLAYER_ONE, PLAYER_ONE]
        self.assertEqual(SimpleReflexAgent().choose_move(board, PLAYER_ONE), 3)

    def test_simple_reflex_blocks_immediate_win(self):
        board = create_board()
        board[5][0:3] = [PLAYER_TWO, PLAYER_TWO, PLAYER_TWO]
        self.assertEqual(SimpleReflexAgent().choose_move(board, PLAYER_ONE), 3)

    def test_search_agents_find_an_immediate_winning_move(self):
        board = create_board()
        board[5][0:3] = [PLAYER_ONE, PLAYER_ONE, PLAYER_ONE]
        agents = [
            BFSAgent(max_depth=2, max_nodes=100),
            DFSAgent(max_depth=2, max_nodes=100),
            GreedyAgent(max_depth=2, max_nodes=100),
            AStarAgent(max_depth=2, max_nodes=100),
        ]
        for agent in agents:
            with self.subTest(agent=agent.name):
                self.assertEqual(agent.choose_move(board, PLAYER_ONE), 3)

    def test_minimax_takes_immediate_win(self):
        board = create_board()
        board[5][0:3] = [PLAYER_ONE, PLAYER_ONE, PLAYER_ONE]
        self.assertEqual(DepthLimitedMinimaxAgent(depth=3).choose_move(board, PLAYER_ONE), 3)

    def test_alpha_beta_matches_minimax_with_fewer_nodes(self):
        board = create_board()
        minimax = DepthLimitedMinimaxAgent(depth=4)
        alpha_beta = AlphaBetaAgent(depth=4)
        minimax_move = minimax.choose_move(board, PLAYER_ONE)
        alpha_beta_move = alpha_beta.choose_move(board, PLAYER_ONE)
        self.assertEqual(alpha_beta_move, minimax_move)
        self.assertLess(alpha_beta.stats.nodes_visited, minimax.stats.nodes_visited)

    def test_logical_agents_take_immediate_win(self):
        board = create_board()
        board[5][0:3] = [PLAYER_ONE, PLAYER_ONE, PLAYER_ONE]
        self.assertEqual(ForwardChainingAgent().choose_move(board, PLAYER_ONE), 3)
        self.assertEqual(BackwardChainingAgent().choose_move(board, PLAYER_ONE), 3)

    def test_bfs_and_dfs_respect_resource_limits(self):
        board = create_board()
        bfs = BFSAgent(max_depth=2, max_nodes=25)
        dfs = DFSAgent(max_depth=2, max_nodes=25)
        self.assertIn(bfs.choose_move(board, PLAYER_ONE), get_valid_moves(board))
        self.assertIn(dfs.choose_move(board, PLAYER_ONE), get_valid_moves(board))
        self.assertLessEqual(bfs.last_result.expanded_nodes, 25)
        self.assertLessEqual(dfs.last_result.expanded_nodes, 25)


class InferenceTests(unittest.TestCase):
    def setUp(self):
        self.rules = [
            Rule("R1", ("a",), "b"),
            Rule("R2", ("b",), "c"),
            Rule("R3", ("c", "d"), "goal"),
        ]

    def test_forward_chaining(self):
        result = forward_chain({"a", "d"}, self.rules)
        self.assertIn("goal", result.facts)
        self.assertEqual(len(result.trace), 3)

    def test_backward_chaining(self):
        result = backward_chain("goal", {"a", "d"}, self.rules)
        self.assertTrue(result.proved)
        self.assertEqual(len(result.trace), 3)

    def test_backward_chaining_fails_without_required_fact(self):
        result = backward_chain("goal", {"a"}, self.rules)
        self.assertFalse(result.proved)


if __name__ == "__main__":
    unittest.main()
