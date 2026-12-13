# Connect 4 AI Arena

A Python project that uses Connect 4 to demonstrate the AI topics covered in the course labs.

## Requirements

- Python 3.10 or newer
- No third-party libraries are required for the current console version.
- Pygame will be added in the graphical-interface phase.

## Run the game against an AI agent

```bash
python ai_lab_demo.py
```

Choose one of the nine options:

1. Simple Reflex Agent
2. BFS Search
3. DFS Search
4. Greedy Best-First Search
5. A* Search
6. Depth-Limited Minimax
7. Minimax + Alpha-Beta Pruning
8. Forward Chaining Agent
9. Backward Chaining Agent

You play as X (Player 1), and the selected AI plays as O (Player 2). Enter a column from 1 to 7. Enter `q` to quit.

## Run the original two-player engine demo

```bash
python demo.py
```

## Run automated tests

```bash
python -m unittest discover -s tests -v
```

## Project structure

```text
Connect4_AI_Arena/
├── agents/
│   ├── common.py
│   ├── simple_reflex.py
│   ├── uninformed_search.py
│   ├── informed_search.py
│   ├── minimax.py
│   ├── logical.py
│   └── registry.py
├── game/
│   ├── board.py
│   └── rules.py
├── logic/
│   └── inference.py
├── tests/
│   ├── test_game_engine.py
│   └── test_ai_labs.py
├── ai_lab_demo.py
├── demo.py
├── lab_topics.md
└── requirements.txt
```

## Lab mapping

See [lab_topics.md](lab_topics.md) for the detailed mapping and important modeling notes about search algorithms and Wumpus World.

## Team split suggestion (3 members)

- **Member 1 — Game Engine & Testing:** board representation, legal moves, win/draw rules, and engine tests.
- **Member 2 — AI & Logic:** Reflex, BFS/DFS, Greedy/A*, Minimax, Alpha-Beta, and chaining agents.
- **Member 3 — Interface & Experiments:** Pygame GUI, tournament runner, benchmark collection, charts, and final report.

All members should understand the shared board representation and the `choose_move(board, player)` agent interface before integration.

## Current status

- Phase 1: Connect 4 game engine — complete.
- AI Labs: first implementation of the six lab topics — complete and tested.
- Next: improve the agents, add AI-vs-AI tournaments and benchmark metrics, then build the Pygame interface.
