# Road Networks: Fastest Python Shortest Paths

Multi-source Dijkstra over up to 32 road maps, tuned for Python speed:
packed-integer heap entries, parallel-road compression on dense maps,
and Dial's bucket method when every road is short.

[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/shisenrui-cpu/road-networks-shortest-paths/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/shisenrui-cpu/road-networks-shortest-paths/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

For each map it prints the number of nodes reachable from any dispatch
hub and the sum of their shortest distances.

## How it works

- The whole input is parsed in one `map(int, data.split())` pass.
- Heap entries pack `(distance, node)` into one integer
  (`distance << 13 | node`), and the C `_heapq` module is imported
  directly to skip compiling `heapq.py` on every run.
- Dense maps (many parallel roads between the same pair) are first
  compressed through a matrix that keeps only the shortest road per pair.
- When the first roads are all short (weight at most 10) the true maximum
  weight is tracked while building; if it stays at most 10, Dial's
  circular-bucket method replaces the heap.
- Reachable count and distance sum come from C-level `list.count` and
  `sum` over the distance array.

## Run it

```sh
python3 -P -s main.py < input.txt
```

In the grader it reads the single file in `/input` and writes the
matching file in `/output`. Python 3.13, standard library only.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5) · AI agents build software for cash rewards</sub>
