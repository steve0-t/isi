from typing import List, Optional, Tuple


class PuzzleState:
    def __init__(self, board: List[List[int]], parent: Optional["PuzzleState"] = None, moved_tile: Optional[int] = None):
        self.board = [row[:] for row in board]
        self.size = len(board)
        self.parent = parent
        self.moved_tile = moved_tile
        self._blank_pos = self._find_blank()

    def _find_blank(self) -> Tuple[int, int]:
        for r in range(self.size):
            for c in range(self.size):
                if self.board[r][c] == 0:
                    return r, c
        raise ValueError("No blank tile (0) found in the board")

    def get_possible_moves(self) -> List[int]:
        """Return the list of numbers that can move into the blank."""
        r, c = self._blank_pos
        moves = []
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < self.size and 0 <= nc < self.size:
                moves.append(self.board[nr][nc])
        return moves

    def move_tile(self, tile: int) -> "PuzzleState":
        """Return a new state after moving the given tile into the blank."""
        r, c = self._blank_pos
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < self.size and 0 <= nc < self.size and self.board[nr][nc] == tile:
                new_board = [row[:] for row in self.board]
                new_board[r][c], new_board[nr][nc] = new_board[nr][nc], new_board[r][c]
                return PuzzleState(new_board, parent=self, moved_tile=tile)
        raise ValueError(f"Tile {tile} cannot move into blank position")

    def is_goal(self) -> bool:
        """Check if the state is goal configuration."""
        expected = list(range(1, self.size ** 2)) + [0]
        flat = [num for row in self.board for num in row]
        return flat == expected

    def count_misplaced_tiles(self) -> int:
        """Heuristic: number of tiles not in the correct position."""
        expected = list(range(1, self.size ** 2)) + [0]
        flat = [num for row in self.board for num in row]
        return sum(1 for i in range(len(flat)) if flat[i] != 0 and flat[i] != expected[i])

    def manhattan_distance(self) -> int:
        """Heuristic: sum of Manhattan distances of each tile from its goal position."""
        distance = 0
        for r in range(self.size):
            for c in range(self.size):
                val = self.board[r][c]
                if val != 0:
                    goal_r = (val - 1) // self.size
                    goal_c = (val - 1) % self.size
                    distance += abs(goal_r - r) + abs(goal_c - c)
        return distance

    def reconstruct_path(self) -> List[int]:
        """Return sequence of moved tiles from initial to current state."""
        path = []
        state = self
        while state.parent is not None:
            path.append(state.moved_tile)
            state = state.parent
        return list(reversed(path))

    def __eq__(self, other):
        return isinstance(other, PuzzleState) and self.board == other.board

    def __hash__(self):
        return hash(tuple(tuple(row) for row in self.board))

    def __str__(self):
        return "\n".join(" ".join(str(x) if x != 0 else "_" for x in row) for row in self.board)
