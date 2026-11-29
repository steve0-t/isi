import time
from .board import SudokuBoard


class SudokuSolver:
    """
    A complete Sudoku solving framework using constraint-based search.

    This class supports:
        • DFS Backtracking
        • DFS + MRV (Minimum Remaining Values)
        • DFS + LCV (Least Constraining Value)
        • DFS + MRV + LCV
        • Forward Checking
        • Forward Checking + MRV/LCV combinations

    The solver optionally accepts a gui_callback() function that lets the GUI
    refresh after each variable assignment

    Attributes
    ----------
    board : SudokuBoard
        The Sudoku puzzle to solve.
    expanded : int
        Counts how many assignments were attempted (expanded nodes).
    gui_callback : callable or None
        Optional function for GUI refresh.
    """

    def __init__(self, board, gui_callback=None):
        self.board = board
        self.expanded = 0
        self.gui_callback = gui_callback

    # ======================================================================
    # Variable-Selection Heuristics
    # ======================================================================
    def select_unassigned_mrv(self):
        """
        Select the unassigned cell that has the smallest valid domain.

        MRV = Minimum Remaining Values
        --------------------------------
        This heuristic improves DFS by choosing the variable that is most
        constrained first (fewest legal values). This reduces branching
        by failing early.

        Returns
        -------
        (r, c), domain : (tuple, list)
            Coordinates of the selected cell and its domain list.
        """
        best_cell: None | tuple[int, int] = None
        best_domain: None | list[int] = None

        for r in range(9):
            for c in range(9):
                if self.board.grid[r][c] == 0:  # unassigned
                    domain = self.board.get_domain(r, c)
                    if best_cell is None or len(domain) < len(best_domain):
                        best_cell = (r, c)
                        best_domain = domain

        return best_cell, best_domain

    def sort_values_lcv(self, r, c, domain):
        """
        Least Constraining Value (LCV)
        --------------------------------
        For each value in the domain of (r,c), count how many future options
        it removes from *peer cells* (same row, same column, same 3×3 block).

        A value is better (placed earlier) if it constrains fewer peers.

        Parameters
        ----------
        r, c : int
            Coordinates of the selected cell.
        domain : list[int]
            Valid values for this cell.

        Returns
        -------
        list[int]
            The domain sorted from least → most constraining.
        """

        # ---------------------------------------------------------
        # STEP 1: Collect peer cells (row, column, and 3×3 block)
        # ---------------------------------------------------------
        peers = set()

        # Row + column peers
        for i in range(9):
            if i != c:
                peers.add((r, i))
            if i != r:
                peers.add((i, c))

        # Block peers
        block_r = (r // 3) * 3
        block_c = (c // 3) * 3

        for rr in range(block_r, block_r + 3):
            for cc in range(block_c, block_c + 3):
                if (rr, cc) != (r, c):
                    peers.add((rr, cc))

        # ---------------------------------------------------------
        # STEP 2: Compute constraint score for each value
        # ---------------------------------------------------------
        value_scores = {}

        for val in domain:
            score = 0
            for rr, cc in peers:
                if self.board.grid[rr][cc] != 0:
                    continue  # assigned → ignore

                # If peer cell cannot accept this value, val is constraining
                if not self.board.is_valid(rr, cc, val):
                    score += 1

            value_scores[val] = score

        # ---------------------------------------------------------
        # STEP 3: Sort domain by score (ascending)
        # ---------------------------------------------------------
        return sorted(domain, key=lambda v: value_scores[v])

    # ======================================================================
    # BRUTE FORCE DFS (no heuristics, no domain filtering)
    # ======================================================================
    def solve_bruteforce_dfs(self):
        """
        Fully blind DFS that fills every cell with values 1..9.

        It ignores domains, heuristics, MRV, LCV and even validity checks
        until a complete board assignment is created.

        After the entire grid is filled, it checks if the final assignment
        is a valid Sudoku solution.

        """
        self.expanded = 0
        start_time = time.time()

        result = self._bruteforce_dfs(0, 0)

        return result, self.expanded, time.time() - start_time

    def _bruteforce_dfs(self, r, c):
        """
        Recursive blind DFS.
        Fills each cell from left→right, row→row with values 1..9.
        """

        # ------------------------------------------------------------------
        # If we reached beyond last row → full assignment created
        # ------------------------------------------------------------------
        if r == 9:
            return self._check_full_board()

        # Compute coordinates of next cell
        next_r = r + 1 if c == 8 else r
        next_c = 0 if c == 8 else c + 1

        # ------------------------------------------------------------------
        # If cell already filled → skip to next
        # ------------------------------------------------------------------
        if self.board.grid[r][c] != 0:
            return self._bruteforce_dfs(next_r, next_c)

        # ------------------------------------------------------------------
        # Try values 1..9
        # ------------------------------------------------------------------
        for val in range(1, 10):
            self.board.grid[r][c] = val
            self.expanded += 1

            if self.gui_callback:
                self.gui_callback()

            # Continue DFS even without validity check
            if self._bruteforce_dfs(next_r, next_c):
                return True

        # Backtrack
        self.board.grid[r][c] = 0
        return False

    # ======================================================================
    # Full-board validity check
    # ======================================================================
    def _check_full_board(self):
        """
        Checks if the board is a valid completed Sudoku.

        This is only called once a full assignment exists.
        """

        # Check rows and cols
        for i in range(9):
            row = self.board.grid[i]
            col = [self.board.grid[r][i] for r in range(9)]
            if len(set(row)) != 9:
                return False
            if len(set(col)) != 9:
                return False

        # Check blocks
        for br in range(0, 9, 3):
            for bc in range(0, 9, 3):
                block = []
                for r in range(br, br + 3):
                    for c in range(bc, bc + 3):
                        block.append(self.board.grid[r][c])
                if len(set(block)) != 9:
                    return False

        return True

    # ======================================================================
    # Plain DFS Backtracking
    # ======================================================================
    def solve_dfs(self, use_mrv=False, use_lcv=False):
        """
        Solve the puzzle via DFS backtracking.

        Parameters
        ----------
        use_mrv : bool
            Whether to use MRV variable ordering.
        use_lcv : bool
            Whether to use LCV value ordering.

        Returns
        -------
        (result, expanded, time)
            result  : True/False for solved
            expanded: number of expanded nodes
            time    : runtime in seconds
        """
        self.expanded = 0
        start = time.time()

        result = self._dfs(use_mrv, use_lcv)

        return result, self.expanded, time.time() - start

    def _dfs(self, use_mrv, use_lcv):
        """
        Recursive backtracking DFS.
        """
        if use_mrv:
            cell, domain = self.select_unassigned_mrv()
            if cell is None:
                return True
            row, col = cell
        else:
            empty_pos: None | tuple[int, int] = self.board.find_empty()
            if empty_pos is None:
                return True
            row, col = empty_pos
            domain = self.board.get_domain(row, col)
        dom: list[int] = domain

        if use_lcv:
            self.sort_values_lcv(r=row, c=col, domain=domain)

        for val in dom:
            if self.board.is_valid(row, col, val):
                self.board.grid[row][col] = val
                self.expanded += 1

            # Update GUI
            if self.gui_callback:
                self.gui_callback()

            if self._dfs(use_mrv=use_mrv, use_lcv=use_lcv):
                return True

            self.board.grid[row][col] = 0
        return False

    # ======================================================================
    # Forward Checking
    # ======================================================================
    def solve_forward_checking(self, use_mrv=False, use_lcv=False):
        """
        Solve the puzzle using Forward Checking.

        Forward Checking tries to detect failure earlier by checking that every
        unassigned cell still has at least one legal value after assignment.

        Parameters
        ----------
        use_mrv : bool
            Use MRV for variable selection.
        use_lcv : bool
            Use LCV for value ordering.

        Returns
        -------
        (result, expanded, time)
        """
        self.expanded = 0
        start = time.time()

        result = self._fc(use_mrv, use_lcv)

        return result, self.expanded, time.time() - start

    def _fc(self, use_mrv, use_lcv):
        """
        Recursive Forward Checking search.
        """
        if use_mrv:
            cell, domain = self.select_unassigned_mrv()
            if cell is None:
                return True
            row, col = cell
        else:
            empty_pos: None | tuple[int, int] = self.board.find_empty()
            if empty_pos is None:
                return True
            row, col = empty_pos
            domain = self.board.get_domain(row, col)
        dom: list[int] = domain
