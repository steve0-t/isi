from typing import List, Optional, Sequence, Set, Tuple

Move = Tuple[int, int]  # (column, new row)


class QueensSearchState:
    """
    N-Queens as a path-finding problem for systematic search (BFS, A*).
    - start state : the board with all queens placed (the one shown in the GUI)
    - move        : move ONE queen to another row within its column, cost = 1
    - goal        : no two queens attack each other (conflicts == 0)
    - solution    : the sequence of moves; BFS / A* find the SHORTEST one

    The same interface as PuzzleState from cv_07, so the cv_07 search code works unchanged:
        get_possible_moves(), apply_move(move), is_goal(), reconstruct_path()

    Compare with local search (NQueensState): the moves are the same, but local search
    keeps only ONE current state, while systematic search keeps a frontier of many
    states and remembers the visited ones.
    """

    __slots__ = ("queens", "n", "parent", "move", "_pairs")  # less memory: BFS keeps ~400k states

    def __init__(self, queens: Sequence[int],
                 parent: Optional["QueensSearchState"] = None, move: Optional[Move] = None):
        self.queens = tuple(queens)     # queens[col] = row
        self.n = len(self.queens)
        self.parent = parent
        self.move = move
        self._pairs: Optional[List[Tuple[int, int]]] = None

    # ---------------------------------------------------------------
    # SEARCH INTERFACE
    # ---------------------------------------------------------------
    def get_possible_moves(self) -> List[Move]:
        """All (column, row) moves: any queen to any other row of its column."""
        return [(col, row) for col in range(self.n) for row in range(self.n)
                if row != self.queens[col]]

    def apply_move(self, move: Move) -> "QueensSearchState":
        """Return a new state after moving the queen of column `col` to `row`."""
        col, row = move
        new_queens = list(self.queens)
        new_queens[col] = row
        return QueensSearchState(new_queens, parent=self, move=move)

    def is_goal(self) -> bool:
        return self.conflicts() == 0

    def reconstruct_path(self) -> List[Move]:
        """Sequence of moves from the start state to this state."""
        path = []
        state = self
        while state.parent is not None:
            path.append(state.move)
            state = state.parent
        return list(reversed(path))

    # ---------------------------------------------------------------
    # HEURISTICS  (estimate of the number of moves still needed)
    # ---------------------------------------------------------------
    def _attacking_pairs(self) -> List[Tuple[int, int]]:
        if self._pairs is None:
            q = self.queens
            self._pairs = [(c1, c2) for c1 in range(self.n) for c2 in range(c1 + 1, self.n)
                           if q[c1] == q[c2] or abs(q[c1] - q[c2]) == c2 - c1]
        return self._pairs

    def conflicts(self) -> int:
        """
        h1: number of attacking pairs.
        NOT admissible - one move can remove several pairs at once
        (a queen attacked by 3 others: h1 = 3, but 1 move may be enough).
        """
        return len(self._attacking_pairs())

    def min_moves_lower_bound(self) -> int:
        """
        h2: ADMISSIBLE - never more than the real number of moves needed.

        For every attacking pair at least one of its two queens must move.
        Pick attacking pairs that share no queen (e.g. A-B and C-D): each of them
        needs its own move, so the number of such pairs is a lower bound.
        """
        used: Set[int] = set()
        bound = 0
        for c1, c2 in self._attacking_pairs():
            if c1 not in used and c2 not in used:
                used.update((c1, c2))
                bound += 1
        return bound

    # ---------------------------------------------------------------
    # GUI COMPATIBILITY (the board view draws NQueensState and this class alike)
    # ---------------------------------------------------------------
    def attacked_columns(self) -> Set[int]:
        return {c for pair in self._attacking_pairs() for c in pair}

    def __eq__(self, other):
        return isinstance(other, QueensSearchState) and self.queens == other.queens

    def __hash__(self):
        return hash(self.queens)

    def __str__(self):
        return "\n".join(
            " ".join("Q" if self.queens[c] == r else "." for c in range(self.n))
            for r in range(self.n)
        )
