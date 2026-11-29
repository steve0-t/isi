import random
from typing import List, Optional, Sequence, Set


class NQueensState:
    """
    One complete N-Queens board.

    Representation: exactly one queen per column.
        queens[col] = row of the queen in that column

    Example (N = 4):  queens = (1, 3, 0, 2)

        . . Q .
        Q . . .
        . . . Q
        . Q . .

    Because each column holds one queen, column conflicts never happen. Only
    row and diagonal conflicts are counted.
    """

    def __init__(self, queens: Sequence[int]):
        self.queens = tuple(queens)
        self.n = len(self.queens)
        self._conflicts: Optional[int] = None  # cached heuristic value

    # ---------------------------------------------------------------
    # CONSTRUCTION
    # ---------------------------------------------------------------
    @classmethod
    def random(cls, n: int) -> "NQueensState":
        """Return a random board with one queen in every column."""
        return cls([random.randrange(n) for _ in range(n)])

    def move_queen(self, col: int, row: int) -> "NQueensState":
        """Return a NEW state in which the queen of column `col` is moved to `row`."""
        new_queens = list(self.queens)
        new_queens[col] = row
        return NQueensState(new_queens)

    # ---------------------------------------------------------------
    # HEURISTIC  (objective function to MINIMISE)
    # ---------------------------------------------------------------
    def conflicts(self) -> int:
        """
        Heuristic h(state): number of PAIRS of queens that attack each other
        (same row or same diagonal). h = 0 means a solution.
        """
        if self._conflicts is None:
            rows, diag, anti = self._line_counts()
            self._conflicts = sum(k * (k - 1) // 2
                                  for counts in (rows, diag, anti)
                                  for k in counts)
        return self._conflicts

    def _line_counts(self):
        """How many queens are in every row, diagonal (r - c) and anti-diagonal (r + c)."""
        n = self.n
        rows, diag, anti = [0] * n, [0] * (2 * n - 1), [0] * (2 * n - 1)
        for c, r in enumerate(self.queens):
            rows[r] += 1
            diag[r - c + n - 1] += 1
            anti[r + c] += 1
        return rows, diag, anti

    def is_goal(self) -> bool:
        """True if no two queens attack each other."""
        return self.conflicts() == 0

    def attacked_columns(self) -> Set[int]:
        """Columns whose queen is attacked by at least one other queen (for the GUI)."""
        attacked = set()
        for c1 in range(self.n):
            for c2 in range(c1 + 1, self.n):
                r1, r2 = self.queens[c1], self.queens[c2]
                if r1 == r2 or abs(r1 - r2) == abs(c1 - c2):
                    attacked.update((c1, c2))
        return attacked

    # ---------------------------------------------------------------
    # NEIGHBOURHOOD
    # A neighbour = move ONE queen to another row inside its column.
    # Every state has N * (N - 1) neighbours.
    # ---------------------------------------------------------------
    def neighbors(self) -> List["NQueensState"]:
        """Return all neighbouring states."""
        return [self.move_queen(col, row)
                for col in range(self.n)
                for row in range(self.n)
                if row != self.queens[col]]

    def random_neighbor(self) -> "NQueensState":
        """Return one neighbour chosen uniformly at random."""
        col = random.randrange(self.n)
        row = random.randrange(self.n - 1)
        if row >= self.queens[col]:  # skip the current row
            row += 1
        return self.move_queen(col, row)

    def best_neighbor(self) -> "NQueensState":
        """
        Return the neighbour with the LOWEST number of conflicts.
        Ties are broken at random.
        """
        # Same result as  min(self.neighbors(), key=conflicts)  but computed
        # incrementally in O(N^2) instead of building all N*(N-1) boards:
        #   h(neighbour) = h - attacks on the old square + attacks on the new square
        n, h = self.n, self.conflicts()
        rows, diag, anti = self._line_counts()
        best_value, best_moves = None, []
        for c, old_r in enumerate(self.queens):
            base = h - (rows[old_r] - 1) - (diag[old_r - c + n - 1] - 1) - (anti[old_r + c] - 1)
            for r in range(n):
                if r == old_r:
                    continue
                value = base + rows[r] + diag[r - c + n - 1] + anti[r + c]
                if best_value is None or value < best_value:
                    best_value, best_moves = value, [(c, r)]
                elif value == best_value:
                    best_moves.append((c, r))
        c, r = random.choice(best_moves)
        return self.move_queen(c, r)

    # ---------------------------------------------------------------
    # GENETIC OPERATORS  (the board is a chromosome, one gene per column)
    # ---------------------------------------------------------------
    def crossover(self, other: "NQueensState") -> "NQueensState":
        """
        One-point crossover: columns [0, cut) come from self, the rest from other.

            self   = (3, 1, 4 | 1, 5, 2)
            other  = (0, 6, 2 | 7, 3, 4)
            child  = (3, 1, 4 | 7, 3, 4)
        """
        cut = random.randint(1, self.n - 1)
        return NQueensState(self.queens[:cut] + other.queens[cut:])

    def mutate(self) -> "NQueensState":
        """Mutation: move one random queen to a random other row (= random neighbour)."""
        return self.random_neighbor()

    # ---------------------------------------------------------------
    # PYTHON PROTOCOLS
    # ---------------------------------------------------------------
    def __eq__(self, other):
        return isinstance(other, NQueensState) and self.queens == other.queens

    def __hash__(self):
        return hash(self.queens)

    def __str__(self):
        return "\n".join(
            " ".join("Q" if self.queens[c] == r else "." for c in range(self.n))
            for r in range(self.n)
        )

    def __repr__(self):
        return f"NQueensState({list(self.queens)}, h={self.conflicts()})"


def tournament_selection(population: List[NQueensState], k: int = 3) -> NQueensState:
    """Pick k random individuals and return the best of them (lowest conflicts)."""
    return min(random.sample(population, k), key=lambda s: s.conflicts())
