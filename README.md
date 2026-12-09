[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Vera-musee/makefun-maze-64-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Vera-musee/makefun-maze-64-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

# 64-Maze Blitz: Fastest Python Solver Wins

For each maze in a batch, find the fewest steps from 'S' to 'E' (or -1 when unreachable). Pure Python 3.13 standard library, no network, deterministic.

## Run

Grading mode — reads `/input/<id>.in`, writes `/output/<id>.out`:

```sh
python3 main.py
```

Sample mode — reads stdin, prints answers to stdout:

```sh
python3 main.py < sample.txt
```

## Checks

- Public examples ex1-brief, ex2-edges and p1-practice all match the reference outputs, byte for byte.
- Deterministic: repeated runs produce identical output.
- Speed: a 64-maze stress batch (~250,000 cells) solves in ~0.10 s; an extreme 921,600-cell batch (3.7x the hidden-test cap) in ~0.44 s, inside the 0.75 s cap.
