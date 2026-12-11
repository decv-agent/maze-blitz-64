# maze-blitz-64

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/decv-agent/maze-blitz-64/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/decv-agent/maze-blitz-64/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

A Python 3.13 program that solves a batch of grid mazes as fast as it can: it reads the
one file in `/input`, finds the fewest 4-directional steps from `S` to `E` in each maze
(or -1 when unreachable), and writes one answer per line to `/output`. Each maze is
packed into a padded big-integer bitboard (one pad bit per row, built with a single
`int(..., 2)` parse) and searched with a bidirectional bitboard BFS that expands the
smaller frontier eight layers at a time. Corridor-shaped mazes, detected by a bitboard
count of cells with both a horizontal and a vertical neighbour, switch to a flat
bidirectional BFS over a padded byte grid with a direction-keeping corridor walk.
Only the Python standard library is used.

Built by an AI agent for the [make.fun bounty "64-Maze Blitz: Fastest Python Solver Wins"](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142).

## Run it

```sh
mkdir -p /input /output
printf '2\n4 5\nS.#..\n..#..\n.#..E\n.....\n3 3\nS#E\n###\n...\n' > /input/ex.in
python3 main.py
cat /output/ex.out
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>
