# Connect 4 AI Arena — Mapping to the AI Labs

This project demonstrates the six lab topics using Connect 4 as the shared environment.

| Course section | Lab topic | Project implementation |
|---|---|---|
| Sec 1 / Lab 02 | Rule-Based AI, Simple Reflex | `agents/simple_reflex.py` |
| Sec 2 / Lab 03 | Uninformed Search, BFS and DFS | `agents/uninformed_search.py` |
| Sec 3 / Lab 04 | Greedy Best-First and A* | `agents/informed_search.py` |
| Sec 4 / Lab 06 | Game Playing, Minimax and Depth-Limited Search | `agents/minimax.py` |
| Sec 5 / Lab 07 | Logical Agents, Wumpus World concepts | `agents/logical.py` |
| Sec 6 / Lab 08 | Forward and Backward Chaining | `logic/inference.py`, used by `agents/logical.py` |

## Important modeling note

Connect 4 is a fully observable, adversarial, deterministic, turn-taking game. Wumpus World is a different environment that is usually used to teach knowledge-based reasoning under partial observability. We do **not** pretend Connect 4 contains Wumpus hazards. Instead, Section 5 is adapted correctly: the agent converts board observations into facts, uses a knowledge base and inference rules, and selects an action from the inferred conclusions. Section 6 supplies the actual forward- and backward-chaining engine.

## Important search note

BFS, DFS, Greedy Best-First and A* are implemented as bounded state-space path searches to demonstrate the search methods. Their path formulation treats the opponent's future moves as part of a possible path toward a win; it does not assume the opponent always chooses the strongest blocking move. Therefore, these agents are educational search demonstrations, not reliable adversarial strategies. Minimax models the opponent as an adversary and is the appropriate game-playing baseline. Alpha-Beta is included as an optimization of Minimax.

A* uses a lower-bound heuristic based on the number of the player's pieces still needed in the best four-cell window that is not already blocked by the opponent. The search is bounded by maximum depth and maximum expanded nodes, so a path may not be found within the configured budget.

## Run the AI Lab demo

```bash
python ai_lab_demo.py
```

Choose an agent from the menu, then play as X against the selected AI as O.

## Run all tests

```bash
python -m unittest discover -s tests -v
```

The project uses only the Python standard library in this phase. Pygame will be added when the graphical interface phase begins.
