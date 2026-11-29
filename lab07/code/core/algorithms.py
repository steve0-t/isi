# Implement a BFS algorithm to find the shortest path to the goal state.

from collections import deque
from typing import Callable, Tuple

# You will likely need:
# from collections import deque
from .state import PuzzleState
import heapq


def bfs(start_state):
    """
    Implements Breadth-First Search.

    Returns:
        (PuzzleState, int, int): (goal_state, discovered, expanded)
        (None, int, int): (None, discovered, expanded) if no solution
    """

    # 1. Initialize data structures
    #    - A "frontier" for states to visit. A deque is recommended.
    #    - A "visited" set for states already seen.

    # 2. Initialize counters
    #    discovered = 1 (start_state is discovered)
    #    expanded = 0

    # 3. Loop while the frontier is not empty
    #    while frontier:

    # 4. Get the next state from the *front* of the queue
    #    expanded += 1

    # 5. Check if it's the goal, if true return tuple (current_state, discovered, expanded)

    # 6. Get all possible moves from the current state

    # 7. Generate the next state by moving the tile

    # 8. If this new state has not been visited:

    # 9. Add it to the visited and the *end* of the frontier
    #    ...and discovered += 1

    # 10. If the loop finishes, no solution was found, return tuple (None, discovered, expanded)

    raise NotImplementedError("BFS is not implemented yet.")  # Remove this line


# Implement a DFS algorithm. This will find *a* solution, but not necessarily the shortest one. Note the 'limit' parameter to prevent searching too deep.


def dfs(start_state, limit=50_000):
    """
    Implements Depth-First Search with an expansion limit.

    Returns:
        (PuzzleState, int, int): (goal_state, discovered, expanded)
        (None, int, int): (None, discovered, expanded) if no solution or the limit hit
    """

    # 1. Initialize data structures
    #    - A "frontier" (stack) for states to visit. A list is fine.
    #    - A "visited" set for states already seen.

    # 2. Initialize counters
    #    discovered = 1
    #    expanded = 0

    # 3. Loop while the stack is not empty
    #    while stack:

    # 4. Check the expansion limit
    #    if expanded >= limit, then return (None, discovered, expanded)

    # 5. Get the next state from the *end* (top) of the stack
    #    ... and expanded += 1

    # 6. Check if it's the goal, if true, return tuple (current_state, discovered, expanded)

    # 7. Get all possible moves from the current state

    # 8. Generate the next state

    # 9. If this new state has not been visited:

    # 10. Add it to visited and the *end* (top) of the stack
    #     ... and discovered += 1

    # 11. If the loop finishes, no solution was found, then return tuple (None, discovered, expanded)

    raise NotImplementedError("DFS is not implemented yet.")  # Remove this line


def greedy(
    start_state: PuzzleState, heuristic_fn: Callable
) -> Tuple[PuzzleState | None, int, int]:
    """Search for a solution to the sliding puzzle.

    Greedy best-first search uses a min-heap to expand the board with the
    lowest heuristic score first. The visualizer uses Manhattan distance,
    the sum of each numbered tile's horizontal and vertical distance from
    its goal position. The score ignores the moves already made, so greedy
    search can return a longer path than necessary.

    This loop uses insertion IDs as heap priorities and leaves heuristic_fn
    unused, so it pops boards in the order they were added. When generating
    successors, it skips boards in the closed list. A board can still be
    queued more than once because the frontier check compares a tile number
    with (ID, board) entries.

    Returns (goal_state, discovered, expanded). The goal state is None if
    the heap empties. Discovered counts heap insertions, including the
    start, and expanded counts heap removals, including the goal.
    """
    # open_list = [(heuristic_fn(start_state), 0, start_state)]
    open_list = [(0, start_state)]
    state_id = 1
    closed_list: list[PuzzleState] = []
    discovered = 1
    expanded = 0

    while open_list:
        id, current = heapq.heappop(open_list)
        expanded += 1
        if current.is_goal():
            return current, discovered, expanded
        closed_list.append(current)

        for neigh in current.get_possible_moves():
            neigh_tile: PuzzleState = current.move_tile(tile=neigh)
            if neigh_tile in closed_list:
                continue

            if neigh not in open_list:
                closed_list.append(current)
                heapq.heappush(open_list, (state_id, neigh_tile))
                state_id += 1
                discovered += 1

    return None, discovered, expanded


def astar(start_state: PuzzleState, heuristic_fn):
    open_list = [(0, 0, start_state)]
    closed_list: dict[PuzzleState, int] = {start_state: 0}

    state_id = 1
    discovered = 1
    expanded = 0

    while open_list:
        id, cost, current = heapq.heappop(open_list)
        expanded += 1
        if current.is_goal():
            return current, discovered, expanded

        closed_list[current] = cost

        for neigh in current.get_possible_moves():
            neigh_tile: PuzzleState = current.move_tile(tile=neigh)
            if neigh_tile in closed_list:
                continue

            tentative_cost = cost + 1

            neigh_cost = closed_list.get(neigh_tile)
            if neigh_cost and tentative_cost < neigh_cost:
                closed_list[neigh_tile] = tentative_cost
                # heapq.heappush(open_list, (state_id, tentative_cost, neigh_tile))

                state_id += 1
                discovered += 1

    return None, discovered, expanded
