import tkinter as tk
from tkinter import messagebox
from core.state import PuzzleState
from core import algorithms


class PuzzleGUI:
    def __init__(self, root, size=3):
        self.root = root
        self.root.title("Loyd Puzzle Solver")

        self.size = size

        # Create the initial board with blank before PuzzleState constructor
        numbers = [[self._num(r, c) for c in range(size)] for r in range(size)]
        numbers[-1][-1] = 0
        self.state = PuzzleState(numbers)

        self.buttons = []
        self.algorithm_buttons = {}
        self.stats_labels = {}

        self._build_ui()

    # ---------------------------------------------------------------
    # GUI CONSTRUCTION
    # ---------------------------------------------------------------
    def _build_ui(self):
        top_frame = tk.Frame(self.root)
        top_frame.pack(pady=10)

        self.grid_frame = tk.Frame(top_frame)
        self.grid_frame.pack()

        self._create_grid_buttons()

        control_frame = tk.Frame(self.root)
        control_frame.pack(pady=10)

        for algo_name, func in [
            ("BFS", self.run_bfs),
            ("DFS", self.run_dfs),
            ("Greedy", self.run_greedy),
            ("A*", self.run_astar),
        ]:
            btn = tk.Button(control_frame, text=algo_name, width=10, command=func)
            btn.pack(side=tk.LEFT, padx=5)
            self.algorithm_buttons[algo_name] = btn

        stats_frame = tk.Frame(self.root)
        stats_frame.pack(pady=10)

        self.stats_labels["discovered"] = tk.Label(stats_frame, text="Discovered: 0")
        self.stats_labels["expanded"] = tk.Label(stats_frame, text="Expanded: 0")
        self.stats_labels["path"] = tk.Label(stats_frame, text="Path length: 0")

        for lbl in self.stats_labels.values():
            lbl.pack(side=tk.LEFT, padx=10)

        reset_btn = tk.Button(self.root, text="Reset Puzzle", command=self.reset_puzzle)
        reset_btn.pack(pady=10)

    def _create_grid_buttons(self):
        for r in range(self.size):
            row_buttons = []
            for c in range(self.size):
                val = self.state.board[r][c]
                text = str(val) if val != 0 else ""
                btn = tk.Button(
                    self.grid_frame,
                    text=text,
                    width=5,
                    height=2,
                    font=("Arial", 18, "bold"),
                    command=lambda r=r, c=c: self.tile_clicked(r, c),
                )
                btn.grid(row=r, column=c, padx=2, pady=2)
                row_buttons.append(btn)
            self.buttons.append(row_buttons)

    def _num(self, r, c):
        return r * self.size + c + 1

    # ---------------------------------------------------------------
    # LOGIC
    # ---------------------------------------------------------------
    def tile_clicked(self, r, c):
        """When the user clicks the tile, try to move it."""
        tile = self.state.board[r][c]
        if tile == 0:
            return
        possible = self.state.get_possible_moves()
        if tile in possible:
            self.state = self.state.move_tile(tile)
            self.update_board()
        else:
            messagebox.showinfo("Invalid move", f"Tile {tile} cannot move.")

    def update_board(self):
        for r in range(self.size):
            for c in range(self.size):
                val = self.state.board[r][c]
                text = str(val) if val != 0 else ""
                self.buttons[r][c]["text"] = text

    def reset_puzzle(self):
        # Build solved board with blank already set
        board = [[self._num(r, c) for c in range(self.size)] for r in range(self.size)]
        board[-1][-1] = 0  # put blank before passing to PuzzleState
        self.state = PuzzleState(board)

        self.update_board()

        for lbl in self.stats_labels.values():
            lbl.config(text=lbl.cget("text").split(":")[0] + ": 0")

    # ---------------------------------------------------------------
    # RUNNING ALGORITHMS
    # ---------------------------------------------------------------
    def run_algorithm(self, func, heuristic=None):
        self.disable_buttons()
        self.root.update()

        self.state.parent = None

        try:
            if heuristic:
                goal_state, discovered, expanded = func(self.state, heuristic)
            else:
                goal_state, discovered, expanded = func(self.state)
        except NotImplementedError as e:
            messagebox.showwarning("Not implemented", str(e))
            self.enable_buttons()
            return

        if goal_state:
            path = goal_state.reconstruct_path()
            self.stats_labels["discovered"].config(text=f"Discovered: {discovered}")
            self.stats_labels["expanded"].config(text=f"Expanded: {expanded}")
            self.stats_labels["path"].config(text=f"Path length: {len(path)}")
            self.animate_solution(goal_state)
        else:
            messagebox.showinfo("No solution", "No goal state found within limits.")

        self.enable_buttons()

    def run_bfs(self):
        self.run_algorithm(algorithms.bfs)

    def run_dfs(self):
        self.run_algorithm(algorithms.dfs)

    def run_greedy(self):
        self.run_algorithm(
            algorithms.greedy, heuristic=lambda s: s.manhattan_distance()
        )

    def run_astar(self):
        self.run_algorithm(algorithms.astar, heuristic=lambda s: s.manhattan_distance())

    # ---------------------------------------------------------------
    # ANIMATION
    # ---------------------------------------------------------------
    def animate_solution(self, goal_state):
        path = goal_state.reconstruct_path()
        if not path:
            print("No moves — puzzle already solved.")
            return

        # Print the move sequence in the console
        print("Solution found! Sequence of moves:")
        print(" → ".join(str(tile) for tile in path))
        print(f"Total moves: {len(path)}\n")

        # Rebuild the initial state for animation
        initial_state = goal_state
        while initial_state.parent is not None:
            initial_state = initial_state.parent

        temp_state = initial_state

        def step(i=0):
            nonlocal temp_state
            if i >= len(path):
                print("Animation complete.\n")
                return
            temp_state = temp_state.move_tile(path[i])
            self.state = temp_state
            self.update_board()
            self.root.after(500, step, i + 1)

        self.state = temp_state
        self.update_board()
        self.root.after(500, step)

    def disable_buttons(self):
        for b in self.algorithm_buttons.values():
            b.config(state=tk.DISABLED)

    def enable_buttons(self):
        for b in self.algorithm_buttons.values():
            b.config(state=tk.NORMAL)


if __name__ == "__main__":
    root = tk.Tk()
    app = PuzzleGUI(root, size=3)
    root.mainloop()
