class SudokuBoard:
    """
    Represents the 9×9 Sudoku puzzle grid.

    This class contains helper methods used by all Sudoku solvers
    (DFS backtracking, forward checking, MRV, LCV, etc.).

    Every solver operates on a SudokuBoard instance, never directly on raw lists.

    The grid follows this representation:
    - 0 means an empty cell (unassigned variable)
    - 1–9 are fixed or assigned values

    Example of creating a board:
        board = SudokuBoard([
            [5, 3, 0, 0, 7, 0, 0, 0, 0],
            ...
        ])
    """

    def __init__(self, grid):
        """
        Initialize a new SudokuBoard.

        Parameters
        ----------
        grid : list[list[int]]
            A 9×9 list of integers. 0 means empty cell.

        Notes
        -----
        We copy the grid so that modifications to this instance do not
        affect the original list passed in.
        """
        # Deep copy rows (enough for 2D list of ints)
        self.grid = [row[:] for row in grid]

    # ----------------------------------------------------------------------

    def is_valid(self, r, c, val):
        """
        Check whether placing `val` at position (r, c) violates Sudoku rules.

        Sudoku constraints:
          1) Row must not contain the same number
          2) Column must not contain the same number
          3) 3×3 subgrid must not contain the same number

        Parameters
        ----------
        r : int
            Row index (0–8)
        c : int
            Column index (0–8)
        val : int
            Value 1–9

        Returns
        -------
        bool
            True if the placement is allowed, False otherwise.

        This is the core constraint-checking function used by:
           - DFS backtracking
           - Forward checking (before checking domains)
           - MRV/LCV (to compute legal domains)
        """

        # ------- Row Check -------
        if val in self.grid[r]:
            return False

        # ------- Column Check -------
        for i in range(9):
            if self.grid[i][c] == val:
                return False

        # ------- 3×3 Block Check -------
        # Row and column index of top-left corner of the block
        block_row = (r // 3) * 3
        block_col = (c // 3) * 3

        for i in range(block_row, block_row + 3):
            for j in range(block_col, block_col + 3):
                if self.grid[i][j] == val:
                    return False

        return True

    # ----------------------------------------------------------------------

    def find_empty(self):
        """
        Find the next empty cell in the puzzle.

        Returns
        -------
        (r, c) : tuple[int, int]
            Coordinates of the first empty cell (scanned row-major order)
        None
            If there are no empty cells (the puzzle is solved)

        Used directly by simple DFS/backtracking solvers.
        """
        for r in range(9):
            for c in range(9):
                if self.grid[r][c] == 0:
                    return r, c  # first unassigned variable

        return None  # puzzle is complete

    # ----------------------------------------------------------------------

    def get_domain(self, r, c):
        """
        Compute the domain of allowed values for cell (r, c).

        The domain is the set of values 1–9 that do NOT violate constraints.

        Parameters
        ----------
        r, c : int
            Cell coordinates.

        Returns
        -------
        list[int]
            A list of legally assignable values for this cell.

        Notes
        -----
        - Used heavily in MRV (Minimum Remaining Values).
        - Used in forward checking to eliminate impossible values.
        - If the cell is already filled, domain is empty list.
        """
        if self.grid[r][c] != 0:
            return []

        domain = []
        for v in range(1, 10):
            if self.is_valid(r, c, v):
                domain.append(v)

        return domain

    # ----------------------------------------------------------------------

    def copy(self):
        """
        Return a deep copy of this board.

        Returns
        -------
        SudokuBoard
            A new board instance with duplicated grid contents.

        Notes
        -----
        Useful if a student wants to implement solvers that branch
        on different board copies instead of mutating one board.
        """
        return SudokuBoard(self.grid)

    # ----------------------------------------------------------------------

    def __str__(self):
        """
        Convert board to a readable multi-line string.

        Returns
        -------
        str
            Text representation of the Sudoku grid.

        Example output:
            5 3 0 0 7 0 0 0 0
            6 0 0 1 ...
            ...
        """
        return "\n".join(" ".join(str(n) for n in row) for row in self.grid)
