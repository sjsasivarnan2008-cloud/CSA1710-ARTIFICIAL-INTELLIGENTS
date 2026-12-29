"""
Missionaries and Cannibals Problem (Artificial Intelligence - State-Space Search)

Problem Statement:
Three missionaries and three cannibals are on the left bank of a river with a
boat that can carry at most two people at a time. Everyone must cross safely to
the right bank. On neither bank may cannibals outnumber missionaries (unless
there are zero missionaries on that bank).

AI Concept Used:
- State-Space Representation: (missionaries_left, cannibals_left, boat_side)
  where boat_side = 1 means left bank and 0 means right bank.
- Breadth-First Search (BFS) to guarantee the shortest (optimal) sequence of moves.
"""

from collections import deque

TOTAL_MISSIONARIES = 3
TOTAL_CANNIBALS = 3

# All valid boat moves: (missionaries_in_boat, cannibals_in_boat)
MOVES = [
    (1, 0),  # 1 missionary
    (2, 0),  # 2 missionaries
    (0, 1),  # 1 cannibal
    (0, 2),  # 2 cannibals
    (1, 1),  # 1 missionary and 1 cannibal
]


def is_valid_state(state):
    """Check whether a state satisfies bounds and safety constraints."""
    m_left, c_left, _ = state
    m_right = TOTAL_MISSIONARIES - m_left
    c_right = TOTAL_CANNIBALS - c_left

    # Counts must stay within valid bounds
    if not (0 <= m_left <= TOTAL_MISSIONARIES and 0 <= c_left <= TOTAL_CANNIBALS):
        return False

    # On left bank, cannibals cannot outnumber missionaries (if any missionaries present)
    if m_left > 0 and c_left > m_left:
        return False

    # On right bank, cannibals cannot outnumber missionaries (if any missionaries present)
    if m_right > 0 and c_right > m_right:
        return False

    return True


def get_successors(state):
    """Generate all valid next states and the corresponding boat move."""
    m_left, c_left, boat = state
    successors = []

    for dm, dc in MOVES:
        if boat == 1:
            # Boat moves from Left bank to Right bank
            next_state = (m_left - dm, c_left - dc, 0)
            direction = "Left -> Right"
        else:
            # Boat moves from Right bank to Left bank
            next_state = (m_left + dm, c_left + dc, 1)
            direction = "Right -> Left"

        if is_valid_state(next_state):
            action = f"Move {dm}M, {dc}C ({direction})"
            successors.append((next_state, action))

    return successors


def bfs_solve(start_state, goal_state):
    """Find the shortest solution path using Breadth-First Search (BFS)."""
    queue = deque([(start_state, [(start_state, "Start State")])])
    visited = {start_state}

    while queue:
        current_state, path = queue.popleft()

        if current_state == goal_state:
            return path

        for next_state, action in get_successors(current_state):
            if next_state not in visited:
                visited.add(next_state)
                queue.append((next_state, path + [(next_state, action)]))

    return None


def print_solution(path):
    """Display the step-by-step crossing plan clearly."""
    if not path:
        print("No solution found.")
        return

    print("Missionaries and Cannibals Problem (Solved using BFS)")
    print("=" * 65)
    print(f"{'Step':<5} | {'Left Bank':<12} | {'Right Bank':<12} | {'Boat':<6} | Action")
    print("-" * 65)

    for step, (state, action) in enumerate(path):
        m_left, c_left, boat = state
        m_right = TOTAL_MISSIONARIES - m_left
        c_right = TOTAL_CANNIBALS - c_left
        boat_pos = "Left" if boat == 1 else "Right"
        left_str = f"{m_left}M, {c_left}C"
        right_str = f"{m_right}M, {c_right}C"
        print(
            f"{step:<5} | "
            f"{left_str:<12} | "
            f"{right_str:<12} | "
            f"{boat_pos:<6} | {action}"
        )

    print("-" * 65)
    print(f"Total crossings required (optimal): {len(path) - 1}")


if __name__ == "__main__":
    initial_state = (3, 3, 1)  # (3M, 3C, boat on Left bank)
    goal_state = (0, 0, 0)     # (0M, 0C on Left bank, boat on Right bank)

    solution_path = bfs_solve(initial_state, goal_state)
    print_solution(solution_path)
