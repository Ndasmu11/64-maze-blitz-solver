# 64-maze-blitz-solver

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Ndasmu11/64-maze-blitz-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Ndasmu11/64-maze-blitz-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Shortest path from `S` to `E` in each maze of a batch, in Python 3.13,
standard library only.

`main.py` reads `/input/<id>.in` and writes `/output/<id>.out` when run by the
grader (stdin closed); with a batch piped on stdin it prints the answers, so
the brief's sample check works too.

How it works: each maze is laid on a flat byte grid padded with wall cells, so
the four neighbours of a cell are just `p-1, p+1, p-w, p+w` and edges need no
special case. A breadth-first search from `S` runs over a visited bytearray
(open cells 0, walls 1), expanding in layers to count the steps, and stops as
soon as `E` is reached; if the queue drains first the answer is `-1`. Output is
byte building, no per-cell objects.

## Run it

```sh
python3 main.py < examples/input/p1-practice.in
```

On the public examples it answers `ex1-brief`, `ex2-edges` and `p1-practice`
exactly as the references do, in a few tens of milliseconds per test on a
laptop (the cap is 0.75 s per test).

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>
