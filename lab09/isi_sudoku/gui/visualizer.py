import tkinter as tk
import json
from core.board import SudokuBoard
from core.solver import SudokuSolver


class SudokuGUI:
    """
    Graphical interface for interacting with the Sudoku solving framework.

    This GUI allows students to:
       • Load one of three predefined initial Sudoku states (easy/medium/hard)
       • Choose a solving strategy:
            - DFS (plain backtracking)
            - DFS + MRV (minimum remaining values heuristic)
            - DFS + LCV (least constraining value)
            - DFS + MRV + LCV
            - Forward Checking (+ heuristics)
            - **Bruteforce DFS (blind DFS that tries all assignments)**
       • Watch the solving process update the board in real time
       • View runtime statistics (expanded nodes + solving time)
       • Reset the board
    """

    def __init__(self, root):
        self.root = root
        self.root.title("Sudoku Solver Framework")
        self.loaded_level = "easy"

        with open("data/initial_states.json") as f:
            self.initials = json.load(f)

        self.board = SudokuBoard(self.initials["easy"])
        self.solver = None

        self.cells = []
        self._build_ui()
        self.update_ui()

    # ======================================================================
    # Build interface
    # ======================================================================
    def _build_ui(self):
        frame = tk.Frame(self.root)
        frame.pack()

        # --- Sudoku Grid ---
        for r in range(9):
            row_widgets = []
            for c in range(9):
                cell = tk.Entry(frame, width=2, font=("Arial", 20), justify="center")
                cell.grid(row=r, column=c, padx=2, pady=2)
                row_widgets.append(cell)
            self.cells.append(row_widgets)

        # --- Buttons ---
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=10)

        # Difficulty
        tk.Button(btn_frame, text="Load Easy",
                  command=lambda: self.load("easy")).grid(row=0, column=0)
        tk.Button(btn_frame, text="Load Medium",
                  command=lambda: self.load("medium")).grid(row=0, column=1)
        tk.Button(btn_frame, text="Load Hard",
                  command=lambda: self.load("hard")).grid(row=0, column=2)
        tk.Button(btn_frame, text="Reset", command=self.reset).grid(row=0, column=3)

        # DFS
        tk.Button(btn_frame, text="DFS",
                  command=self.run_dfs).grid(row=1, column=0)
        tk.Button(btn_frame, text="DFS + MRV",
                  command=lambda: self.run_dfs(mrv=True)).grid(row=1, column=1)
        tk.Button(btn_frame, text="DFS + LCV",
                  command=lambda: self.run_dfs(lcv=True)).grid(row=1, column=2)
        tk.Button(btn_frame, text="DFS+MRV+LCV",
                  command=lambda: self.run_dfs(mrv=True, lcv=True)).grid(row=1, column=3)

        # Forward Checking
        tk.Button(btn_frame, text="FC",
                  command=self.run_fc).grid(row=2, column=0)
        tk.Button(btn_frame, text="FC + MRV",
                  command=lambda: self.run_fc(mrv=True)).grid(row=2, column=1)
        tk.Button(btn_frame, text="FC + LCV",
                  command=lambda: self.run_fc(lcv=True)).grid(row=2, column=2)
        tk.Button(btn_frame, text="FC+MRV+LCV",
                  command=lambda: self.run_fc(mrv=True, lcv=True)).grid(row=2, column=3)

        # Blind brute force
        tk.Button(
            btn_frame,
            text="Bruteforce DFS",
            command=self.run_bruteforce
        ).grid(row=3, column=0, columnspan=4, sticky="nsew", pady=5)

        # Stats
        self.stats = tk.Label(
            self.root,
            text="Expanded: 0   Time: 0.00s",
            font=("Arial", 14)
        )
        self.stats.pack()

    # ======================================================================
    # Real-time UI update
    # ======================================================================
    def update_ui(self):
        for r in range(9):
            for c in range(9):
                val = self.board.grid[r][c]
                cell = self.cells[r][c]
                cell.delete(0, tk.END)
                if val != 0:
                    cell.insert(0, str(val))

    def gui_refresh(self):
        self.update_ui()
        self.root.update()

    # ======================================================================
    # Solver triggers
    # ======================================================================
    def new_solver(self):
        """Start each comparison from the selected puzzle's initial state."""
        self.board = SudokuBoard(self.initials[self.loaded_level])
        self.update_ui()
        return SudokuSolver(self.board, gui_callback=self.gui_refresh)

    def run_dfs(self, mrv=False, lcv=False):
        self.solver = self.new_solver()
        result, expanded, t = self.solver.solve_dfs(mrv, lcv)
        self.stats.config(text=f"Expanded: {expanded}   Time: {t:.2f}s")
        self.update_ui()

    def run_fc(self, mrv=False, lcv=False):
        self.solver = self.new_solver()
        result, expanded, t = self.solver.solve_forward_checking(mrv, lcv)
        self.stats.config(text=f"Expanded: {expanded}   Time: {t:.2f}s")
        self.update_ui()

    def run_bruteforce(self):
        """
        Run the blind bruteforce DFS (fills every cell from 1..9 blindly).

        This is extremely slow, but excellent for teaching raw DFS traversal.
        """
        self.solver = self.new_solver()
        result, expanded, t = self.solver.solve_bruteforce_dfs()
        self.stats.config(text=f"Expanded: {expanded}   Time: {t:.2f}s")
        self.update_ui()

    # ======================================================================
    # Load & reset
    # ======================================================================
    def load(self, name):
        self.board = SudokuBoard(self.initials[name])
        self.update_ui()
        self.stats.config(text="Expanded: 0   Time: 0.00s")
        self.loaded_level = name

    def reset(self):
        self.load(self.loaded_level)
