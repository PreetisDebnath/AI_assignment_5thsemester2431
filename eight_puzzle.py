# How this works:
# We solve the 8-puzzle using A* search, where each board is scored by f = g + h.
# g is the number of moves taken so far, and h is the Manhattan distance (how far
# each tile is from its goal spot). Using a priority queue (heapq), we always explore
# the board with the lowest f score first until we reach the fixed goal state.

import heapq

start_state = (2, 8, 3,
               1, 6, 4,
               7, 0, 5)

goal_state = (1, 2, 3,
              8, 0, 4,
              7, 6, 5)


def manhattan(state):
    dist = 0
    for i in range(9):
        tile = state[i]
        if tile != 0:
            goal_pos = goal_state.index(tile)
            r1, c1 = i // 3, i % 3
            r2, c2 = goal_pos // 3, goal_pos % 3
            dist += abs(r1 - r2) + abs(c1 - c2)
    return dist


def get_next_states(state):
    next_states = []
    zero = state.index(0)
    r, c = zero // 3, zero % 3

    moves = [
        ("Up", -1, 0),
        ("Down", 1, 0),
        ("Left", 0, -1),
        ("Right", 0, 1)
    ]

    for direction, dr, dc in moves:
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            new_zero = nr * 3 + nc
            board = list(state)
            board[zero], board[new_zero] = board[new_zero], board[zero]
            next_states.append((direction, tuple(board)))

    return next_states


def show_diagram(state):
    print("+---+---+---+")
    for i in range(0, 9, 3):
        a = " " if state[i] == 0 else str(state[i])
        b = " " if state[i + 1] == 0 else str(state[i + 1])
        c = " " if state[i + 2] == 0 else str(state[i + 2])
        print(f"| {a} | {b} | {c} |")
        print("+---+---+---+")


def solve_puzzle(start):
    pq = []
    heapq.heappush(pq, (manhattan(start), 0, start, []))
    visited = set()

    while pq:
        f, g, current, path = heapq.heappop(pq)

        if current == goal_state:
            return path

        if current in visited:
            continue
        visited.add(current)

        for move, nxt in get_next_states(current):
            if nxt not in visited:
                new_g = g + 1
                new_f = new_g + manhattan(nxt)
                heapq.heappush(pq, (new_f, new_g, nxt, path + [(move, nxt)]))

    return None


print("Initial State:")
show_diagram(start_state)

print("\nGoal State:")
show_diagram(goal_state)

steps = solve_puzzle(start_state)

if steps:
    print(f"\nSolved in {len(steps)} moves:")
    for step_num, (move, state) in enumerate(steps, 1):
        print(f"\n   |  Step {step_num}: Move Blank {move}")
        print("   v")
        show_diagram(state)
else:
    print("\nNo solution found.")