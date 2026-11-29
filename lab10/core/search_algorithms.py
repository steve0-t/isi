# Systematic search on N-Queens - ALREADY IMPLEMENTED (the same code as in cv_07 / cv_08),
# used as a baseline to compare with local search (core/algorithms.py).
# Only the problem changed:  puzzle: state.move_tile(tile)  ->  N-Queens: state.apply_move((col, row))
#
# Problem (core/search_state.py):
#   start = the board shown in the GUI (all queens placed)
#   move  = move ONE queen to another row within its column (cost 1)
#   goal  = no two queens attack each other
#
# BFS - blind (uninformed): explores level by level, ignores how good a state is.
# A*  - informed: ordered by f(n) = g(n) + h(n); h chosen in the GUI:
#         h1 = conflicts (not admissible), h2 = lower bound (admissible).
# Both find the SHORTEST sequence of moves (A* only with an admissible h) - but compare
# how many states they need, and how many steps local search needs for the same board.
#
# All functions return (goal_state or None, discovered, expanded).
# `limit` stops the search after that many expanded states (the state space has N^N
# boards - 16.7 million for N = 8 - BFS would otherwise run out of memory).

import heapq
from collections import deque


# =====================================================================
# BFS
# GUI button: [BFS] (already implemented)
# Blind. FIFO queue - explores level by level -> the SHORTEST path, but huge number of states.
# =====================================================================
def bfs(start_state, limit=200_000):
    frontier = deque([start_state])
    visited = {start_state}
    discovered = 1
    expanded = 0

    while frontier and expanded < limit:
        state = frontier.popleft()
        expanded += 1
        if state.is_goal():
            return state, discovered, expanded

        for move in state.get_possible_moves():
            next_state = state.apply_move(move)
            if next_state not in visited:
                visited.add(next_state)
                frontier.append(next_state)
                discovered += 1

    return None, discovered, expanded


# =====================================================================
# A*
# GUI button: [A*]
# Informed. Expands the state with the lowest f(n) = g(n) + h(n) -> the SHORTEST path
# if h is admissible (h2). h = dropdown under the buttons (h1 / h2).
# =====================================================================
def astar(start_state, heuristic_func, limit=200_000):
    # priority = f(n) = g(n) + h(n),  g(n) = number of moves from the start (each move costs 1)
    state_id = 0
    frontier = [(heuristic_func(start_state), state_id, start_state)]
    state_id += 1
    g = {start_state: 0}
    discovered = 1
    expanded = 0

    while frontier and expanded < limit:
        _, _id, state = heapq.heappop(frontier)
        expanded += 1
        if state.is_goal():
            return state, discovered, expanded

        for move in state.get_possible_moves():
            next_state = state.apply_move(move)
            new_g = g[state] + 1
            if next_state not in g or new_g < g[next_state]:
                g[next_state] = new_g
                heapq.heappush(frontier, (new_g + heuristic_func(next_state), state_id, next_state))
                state_id += 1
                discovered += 1

    return None, discovered, expanded
