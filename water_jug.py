"""
Water Jug Problem (Artificial Intelligence - State-Space Search)

Problem Statement:
Given two jugs of capacities X liters and Y liters (with no measuring markings)
and an unlimited supply of water, measure out exactly Z liters in either jug
using the minimum number of operations.

Classic Example:
- Jug A capacity: 4 liters
- Jug B capacity: 3 liters
- Target amount : 2 liters

AI Concept Used:
- State-Space Representation: (jug_a, jug_b)
  where jug_a and jug_b represent the current water levels in Jug A and Jug B.
- Production Rules:
  1. Fill Jug A completely
  2. Fill Jug B completely
  3. Empty Jug A
  4. Empty Jug B
  5. Pour water from Jug A into Jug B (until A is empty or B is full)
  6. Pour water from Jug B into Jug A (until B is empty or A is full)
- Breadth-First Search (BFS) to guarantee the minimum number of steps.
"""

from collections import deque
import math


def is_solvable(cap_a, cap_b, target):
    """By Bezout's identity, target is reachable iff target <= max(cap_a, cap_b) and target % gcd(cap_a, cap_b) == 0."""
    if target < 0 or target > max(cap_a, cap_b):
        return False
    if target == 0:
        return True
    return target % math.gcd(cap_a, cap_b) == 0


def get_successors(state, cap_a, cap_b):
    """Apply all 6 production rules to generate valid next states."""
    a, b = state
    successors = []

    # Rule 1: Fill Jug A
    if a < cap_a:
        successors.append(((cap_a, b), f"Fill Jug A ({cap_a}L)"))

    # Rule 2: Fill Jug B
    if b < cap_b:
        successors.append(((a, cap_b), f"Fill Jug B ({cap_b}L)"))

    # Rule 3: Empty Jug A
    if a > 0:
        successors.append(((0, b), "Empty Jug A"))

    # Rule 4: Empty Jug B
    if b > 0:
        successors.append(((a, 0), "Empty Jug B"))

    # Rule 5: Pour Jug A -> Jug B
    if a > 0 and b < cap_b:
        pour = min(a, cap_b - b)
        successors.append(((a - pour, b + pour), f"Pour {pour}L from Jug A -> Jug B"))

    # Rule 6: Pour Jug B -> Jug A
    if b > 0 and a < cap_a:
        pour = min(b, cap_a - a)
        successors.append(((a + pour, b - pour), f"Pour {pour}L from Jug B -> Jug A"))

    return successors


def bfs_solve(cap_a, cap_b, target):
    """Find the shortest sequence of operations to measure target liters using BFS."""
    if not is_solvable(cap_a, cap_b, target):
        return None

    start_state = (0, 0)
    queue = deque([(start_state, [(start_state, "Start State")])])
    visited = {start_state}

    while queue:
        current_state, path = queue.popleft()
        a, b = current_state

        if a == target or b == target:
            return path

        for next_state, action in get_successors(current_state, cap_a, cap_b):
            if next_state not in visited:
                visited.add(next_state)
                queue.append((next_state, path + [(next_state, action)]))

    return None


def print_solution(path, cap_a, cap_b, target):
    """Display the step-by-step water jug solution clearly."""
    print(f"Water Jug Problem (Jug A = {cap_a}L, Jug B = {cap_b}L, Target = {target}L) - Solved using BFS")
    print("=" * 70)

    if not path:
        print(f"No solution exists to measure {target}L with {cap_a}L and {cap_b}L jugs.")
        return

    print(f"{'Step':<5} | {'Jug A':<7} | {'Jug B':<7} | Action")
    print("-" * 70)

    for step, ((a, b), action) in enumerate(path):
        jug_a_str = f"{a}L"
        jug_b_str = f"{b}L"
        print(f"{step:<5} | {jug_a_str:<7} | {jug_b_str:<7} | {action}")

    print("-" * 70)
    print(f"Total steps required (optimal): {len(path) - 1}")


if __name__ == "__main__":
    JUG_A_CAPACITY = 4
    JUG_B_CAPACITY = 3
    TARGET_LITERS = 2

    solution_path = bfs_solve(JUG_A_CAPACITY, JUG_B_CAPACITY, TARGET_LITERS)
    print_solution(solution_path, JUG_A_CAPACITY, JUG_B_CAPACITY, TARGET_LITERS)
