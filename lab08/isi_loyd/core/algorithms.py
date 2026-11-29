from collections import deque
import heapq
from typing import Callable, Tuple

from .state import PuzzleState


def bfs(start_state):
    frontier = deque([start_state])
    visited = {start_state}
    discovered = 1
    expanded = 0

    while frontier:
        state = frontier.popleft()
        expanded += 1
        if state.is_goal():
            return state, discovered, expanded

        for tile in state.get_possible_moves():
            next_state = state.move_tile(tile)
            if next_state not in visited:
                visited.add(next_state)
                frontier.append(next_state)
                discovered += 1
    return None, discovered, expanded


def dfs(start_state, limit=50_000):
    stack = [start_state]
    visited = {start_state}
    discovered = 1
    expanded = 0

    while stack:
        state = stack.pop()
        expanded += 1
        if state.is_goal():
            return state, discovered, expanded
        for tile in state.get_possible_moves():
            next_state = state.move_tile(tile)
            if next_state not in visited:
                visited.add(next_state)
                stack.append(next_state)
                discovered += 1
    return None, discovered, expanded


"""
def greedy(start_state, heuristic_func):
    state_id = 0
    frontier = [(heuristic_func(start_state), state_id, start_state)]
    state_id += 1
    visited = {start_state}
    discovered = 1
    expanded = 0

    while frontier:
        _, id, state = heapq.heappop(frontier)
        expanded += 1
        if state.is_goal():
            return state, discovered, expanded
        for tile in state.get_possible_moves():
            next_state = state.move_tile(tile)
            if next_state not in visited:
                visited.add(next_state)
                heapq.heappush(
                    frontier, (heuristic_func(next_state), state_id, next_state)
                )
                state_id += 1
                discovered += 1
    return None, discovered, expanded
"""


def greedy(
    start_state: PuzzleState, heuristic_fn: Callable
) -> Tuple[PuzzleState | None, int, int]:
    open_list = [(heuristic_fn(start_state), 0, start_state)]
    state_id = 1
    closed_list: list[PuzzleState] = []
    discovered = 1
    expanded = 0

    while open_list:
        _, id, current = heapq.heappop(open_list)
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
                heapq.heappush(
                    open_list, (heuristic_fn(neigh_tile), state_id, neigh_tile)
                )
                state_id += 1
                discovered += 1

    return None, discovered, expanded


"""
def astar(start_state, heuristic_func):
    state_id = 0
    frontier = [(heuristic_func(start_state), state_id, 0, start_state)]
    state_id += 1
    visited = {start_state: 0}
    discovered = 1
    expanded = 0

    while frontier:
        _, id, cost, state = heapq.heappop(frontier)
        expanded += 1
        if state.is_goal():
            return state, discovered, expanded

        for tile in state.get_possible_moves():
            next_state = state.move_tile(tile)
            new_cost = cost + 1

            if next_state not in visited or new_cost < visited[next_state]:
                visited[next_state] = new_cost
                heapq.heappush(
                    frontier,
                    (
                        new_cost + heuristic_func(next_state),
                        state_id,
                        new_cost,
                        next_state,
                    ),
                )
                state_id += 1
                discovered += 1
    return None, discovered, expanded
"""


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
                heapq.heappush(open_list, (state_id, tentative_cost, neigh_tile))

                state_id += 1
                discovered += 1

    return None, discovered, expanded
