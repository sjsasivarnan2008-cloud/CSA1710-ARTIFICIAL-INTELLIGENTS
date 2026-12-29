# CSA1710-ARTIFICIAL-INTELLIGENTS

Python implementations of classic Artificial Intelligence state-space search problems for CSA1710 internals.

## Problems Solved

| # | Problem | File | AI Technique |
|---|---------|------|--------------|
| 1 | Missionaries and Cannibals | [`missionaries_and_cannibals.py`](missionaries_and_cannibals.py) | State-Space Search with Breadth-First Search (BFS) |
| 2 | Water Jug Problem | [`water_jug.py`](water_jug.py) | State-Space Representation, Production Rules & BFS |
| 3 | *To be added* | — | — |
| 4 | *To be added* | — | — |

## How to Run

Ensure Python 3 is installed, then run either script:

```bash
python missionaries_and_cannibals.py
python water_jug.py
```

## Overview

### 1. Missionaries and Cannibals
- **State representation:** `(missionaries_left, cannibals_left, boat_side)` where `1` = left bank and `0` = right bank.
- **Goal:** Move all 3 missionaries and 3 cannibals from `(3, 3, 1)` to `(0, 0, 0)` without cannibals ever outnumbering missionaries on either bank.
- **Algorithm:** BFS guarantees the shortest (optimal) crossing sequence (11 crossings).

### 2. Water Jug Problem
- **State representation:** `(jug_a, jug_b)` for a 4L jug and a 3L jug, targeting 2L.
- **Production rules:** Fill A, Fill B, Empty A, Empty B, Pour A → B, Pour B → A.
- **Algorithm:** Checks solvability via Bézout's identity (`target % gcd(cap_a, cap_b) == 0`) and uses BFS to guarantee the minimum number of operations (4 steps).
