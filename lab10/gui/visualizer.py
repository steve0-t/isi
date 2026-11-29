import random
import threading
import tkinter as tk
from tkinter import messagebox

from core.state import NQueensState
from core.search_state import QueensSearchState
from core import algorithms, search_algorithms


BOARD_PX = 480          # board canvas size in pixels
CHART_W, CHART_H = 480, 160
MAX_FRAMES = 300        # long histories are replayed with skipped frames

LIGHT, DARK = "#f0d9b5", "#b58863"
SAFE_QUEEN, ATTACKED_QUEEN = "#1b5e20", "#c62828"
H_COLOR, T_COLOR = "#1565c0", "#ef6c00"

SEARCH_LIMIT = 50_000  # max expanded states for BFS / A*
HEURISTICS = {
    "h1 = conflicts (not admissible)": lambda s: s.conflicts(),
    "h2 = lower bound (admissible)": lambda s: s.min_moves_lower_bound(),
}


class NQueensGUI:
    def __init__(self, root, n=8):
        self.root = root
        self.root.title("N-Queens: Systematic Search vs Local Search")

        self.n_var = tk.IntVar(value=n)
        self.seed_var = tk.StringVar(value="")
        self.show_values_var = tk.BooleanVar(value=False)
        self.t_start_var = tk.DoubleVar(value=2.0)
        self.cooling_var = tk.DoubleVar(value=0.995)
        self.max_steps_var = tk.IntVar(value=20_000)
        self.population_var = tk.IntVar(value=100)
        self.generations_var = tk.IntVar(value=1000)
        self.mutation_var = tk.DoubleVar(value=0.5)
        self.delay_var = tk.IntVar(value=30)
        self.step_name = "Step"            # "Generation" for GA, "Queen" for systematic search
        self.heuristic_var = tk.StringVar(value=list(HEURISTICS)[1])
        self.search_stats = None           # (discovered, expanded) after BFS / A*

        self.state = NQueensState.random(n)
        self.start_state = self.state      # board made by the user (new / click) - "Restore start"
        self.run_start = self.state        # board the last run started from
        self.run_token = 0                 # changes when the board is replaced -> stale searches are ignored
        self.history = []                  # result of the last run
        self.temperatures = None           # T for every history step (simulated annealing only)
        self.anim_job = None

        self.algorithm_buttons = {}
        self.stats_labels = {}

        self._build_ui()
        self.draw_board()
        self.draw_chart()
        self.update_stats()

    # ---------------------------------------------------------------
    # GUI CONSTRUCTION
    # ---------------------------------------------------------------
    def _build_ui(self):
        left = tk.Frame(self.root)
        left.pack(side=tk.LEFT, padx=10, pady=10)
        right = tk.Frame(self.root)
        right.pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)
        params = tk.Frame(self.root)
        params.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10), pady=10)

        # --- board + chart --------------------------------------------
        self.board_canvas = tk.Canvas(left, width=BOARD_PX, height=BOARD_PX, highlightthickness=1)
        self.board_canvas.pack()
        self.board_canvas.bind("<Button-1>", self.board_clicked)

        tk.Label(left, text="Click a square to move the queen of that column there.",
                 fg="gray").pack(pady=(2, 8))

        self.chart_canvas = tk.Canvas(left, width=CHART_W, height=CHART_H, bg="white",
                                      highlightthickness=1)
        self.chart_canvas.pack()

        # --- board settings -------------------------------------------
        board_box = tk.LabelFrame(right, text="Board", padx=8, pady=6)
        board_box.pack(fill=tk.X, pady=4)

        row = tk.Frame(board_box)
        row.pack(fill=tk.X)
        tk.Label(row, text="N =").pack(side=tk.LEFT)
        tk.Spinbox(row, from_=4, to=40, width=4, textvariable=self.n_var,
                   command=self.new_board).pack(side=tk.LEFT, padx=(2, 12))
        tk.Label(row, text="Seed:").pack(side=tk.LEFT)
        tk.Entry(row, width=8, textvariable=self.seed_var).pack(side=tk.LEFT, padx=2)

        row = tk.Frame(board_box)
        row.pack(fill=tk.X, pady=4)
        self._control_button(row, "New random board", self.new_board)
        tk.Button(row, text="Restore start", command=self.restore_start).pack(side=tk.LEFT, padx=2)

        tk.Checkbutton(board_box, text="Show h of neighbours (N <= 12)",
                       variable=self.show_values_var, command=self.draw_board).pack(anchor=tk.W)

        # --- methods --------------------------------------------------
        methods_box = tk.LabelFrame(right, text="Local search (repair the board)", padx=8, pady=6)
        methods_box.pack(fill=tk.X, pady=4)

        for algo_name, func in [
            ("Hill Climbing", self.run_hill_climbing),
            ("Random-restart HC", self.run_random_restart),
            ("Simulated Annealing", self.run_simulated_annealing),
            ("Genetic Algorithm", self.run_genetic_algorithm),
        ]:
            btn = tk.Button(methods_box, text=algo_name, width=22, command=func)
            btn.pack(pady=2)
            self.algorithm_buttons[algo_name] = btn

        search_box = tk.LabelFrame(right, text="Systematic search (path of moves)", padx=8, pady=6)
        search_box.pack(fill=tk.X, pady=4)

        grid = tk.Frame(search_box)
        grid.pack()
        for i, (algo_name, func) in enumerate([
            ("BFS", self.run_bfs),
            ("A*", self.run_astar),
        ]):
            btn = tk.Button(grid, text=algo_name, width=10, command=func)
            btn.grid(row=0, column=i, padx=2, pady=2)
            self.algorithm_buttons[algo_name] = btn

        tk.Label(search_box, text="Heuristic for A*:").pack(anchor=tk.W, pady=(4, 0))
        menu = tk.OptionMenu(search_box, self.heuristic_var, *HEURISTICS)
        menu.config(width=26)
        menu.pack()

        tk.Button(right, text="Skip animation", width=22,
                  command=self.skip_animation).pack(pady=(6, 2))

        # --- parameters -----------------------------------------------
        params_box = tk.LabelFrame(params, text="Simulated annealing", padx=8, pady=6)
        params_box.pack(fill=tk.X, pady=4)

        self._slider(params_box, "Initial temperature T0", self.t_start_var, 0.1, 20.0, 0.1)
        self._slider(params_box, "Cooling rate  T <- T * alpha", self.cooling_var, 0.90, 0.9999, 0.0001)
        self._slider(params_box, "Max steps", self.max_steps_var, 100, 50_000, 100)

        ga_box = tk.LabelFrame(params, text="Genetic algorithm", padx=8, pady=6)
        ga_box.pack(fill=tk.X, pady=4)

        self._slider(ga_box, "Population size", self.population_var, 10, 500, 10)
        self._slider(ga_box, "Max generations", self.generations_var, 10, 3000, 10)
        self._slider(ga_box, "Mutation rate", self.mutation_var, 0.0, 1.0, 0.05)

        anim_box = tk.LabelFrame(params, text="Animation", padx=8, pady=6)
        anim_box.pack(fill=tk.X, pady=4)
        self._slider(anim_box, "Delay between frames [ms]", self.delay_var, 0, 500, 10)

        # --- statistics -----------------------------------------------
        stats_box = tk.LabelFrame(right, text="Statistics", padx=8, pady=6)
        stats_box.pack(fill=tk.X, pady=4)

        for key in ["conflicts", "step", "temperature", "worse", "discovered", "expanded", "status"]:
            lbl = tk.Label(stats_box, anchor=tk.W, font=("Arial", 10))
            lbl.pack(fill=tk.X)
            self.stats_labels[key] = lbl

    def _control_button(self, parent, text, command):
        btn = tk.Button(parent, text=text, command=command)
        btn.pack(side=tk.LEFT, padx=2)
        self.algorithm_buttons[text] = btn

    @staticmethod
    def _slider(parent, label, variable, lo, hi, step):
        tk.Label(parent, text=label, anchor=tk.W).pack(fill=tk.X)
        tk.Scale(parent, variable=variable, from_=lo, to=hi, resolution=step,
                 orient=tk.HORIZONTAL, length=230).pack(fill=tk.X)

    # ---------------------------------------------------------------
    # DRAWING
    # ---------------------------------------------------------------
    def draw_board(self):
        cv = self.board_canvas
        cv.delete("all")
        n = self.state.n
        cell = BOARD_PX / n
        attacked = self.state.attacked_columns()

        for r in range(n):
            for c in range(n):
                color = LIGHT if (r + c) % 2 == 0 else DARK
                cv.create_rectangle(c * cell, r * cell, (c + 1) * cell, (r + 1) * cell,
                                    fill=color, outline="")

        if (self.show_values_var.get() and n <= 12 and self.anim_job is None
                and isinstance(self.state, NQueensState)):
            self._draw_neighbor_values(cell)

        for c, r in enumerate(self.state.queens):
            cv.create_text((c + 0.5) * cell, (r + 0.5) * cell, text="♛",
                           font=("Segoe UI Symbol", max(8, int(cell * 0.6))),
                           fill=ATTACKED_QUEEN if c in attacked else SAFE_QUEEN)

    def _draw_neighbor_values(self, cell):
        """Write h(neighbour) into every empty square; the best moves are highlighted."""
        values = {(c, r): self.state.move_queen(c, r).conflicts()
                  for c in range(self.state.n) for r in range(self.state.n)
                  if r != self.state.queens[c]}
        best = min(values.values())
        for (c, r), h in values.items():
            is_best = h == best
            self.board_canvas.create_text(
                (c + 0.5) * cell, (r + 0.5) * cell, text=str(h),
                font=("Arial", max(7, int(cell * 0.25)), "bold" if is_best else "normal"),
                fill="#0d47a1" if is_best else "#555555")

    def draw_chart(self, current_step=None):
        """Plot h (blue) and temperature T (orange, own scale) over the whole history."""
        cv = self.chart_canvas
        cv.delete("all")

        pad_l, pad_r, pad_t, pad_b = 34, 34, 18, 22
        w, h = CHART_W - pad_l - pad_r, CHART_H - pad_t - pad_b

        cv.create_rectangle(pad_l, pad_t, pad_l + w, pad_t + h, outline="#999999")
        cv.create_text(pad_l, 9, text="h (conflicts)", fill=H_COLOR, anchor=tk.W, font=("Arial", 8))

        if not self.history:
            cv.create_text(CHART_W / 2, CHART_H / 2, text="Run a method to see h over time",
                           fill="gray")
            return

        steps = len(self.history) - 1
        values = [s.conflicts() for s in self.history]
        h_max = max(max(values), 1)

        def x_of(i):
            return pad_l + (i / max(steps, 1)) * w

        # temperature (secondary axis)
        if self.temperatures:
            t_max = max(self.temperatures) or 1
            pts = []
            for i in self._sample_indices(len(self.temperatures), w):
                pts += [x_of(i), pad_t + h - self.temperatures[i] / t_max * h]
            if len(pts) >= 4:
                cv.create_line(*pts, fill=T_COLOR, width=1)
            cv.create_text(pad_l + w, 9, text="T (temperature)", fill=T_COLOR,
                           anchor=tk.E, font=("Arial", 8))
            cv.create_text(pad_l + w + 3, pad_t, text=f"{t_max:.3g}", fill=T_COLOR,
                           anchor=tk.W, font=("Arial", 8))

        # conflicts - use min/max per pixel column so that spikes are visible
        pts = []
        for i in self._sample_indices(len(values), w):
            pts += [x_of(i), pad_t + h - values[i] / h_max * h]
        if len(pts) >= 4:
            cv.create_line(*pts, fill=H_COLOR, width=1)
        else:
            cv.create_oval(pts[0] - 2, pts[1] - 2, pts[0] + 2, pts[1] + 2, fill=H_COLOR)

        cv.create_text(pad_l - 3, pad_t, text=str(h_max), anchor=tk.E, font=("Arial", 8))
        cv.create_text(pad_l - 3, pad_t + h, text="0", anchor=tk.E, font=("Arial", 8))
        cv.create_text(pad_l, pad_t + h + 10, text="0", anchor=tk.W, font=("Arial", 8))
        cv.create_text(pad_l + w, pad_t + h + 10, text=f"{steps} {self.step_name.lower()}s", anchor=tk.E,
                       font=("Arial", 8))

        if current_step is not None:
            x = x_of(current_step)
            cv.create_line(x, pad_t, x, pad_t + h, fill="#d32f2f", dash=(3, 2))

    @staticmethod
    def _sample_indices(length, width):
        """Indices for plotting: all points for short series, otherwise ~4 per pixel."""
        stride = max(1, length // int(width * 4))
        idx = list(range(0, length, stride))
        if idx[-1] != length - 1:
            idx.append(length - 1)
        return idx

    def update_stats(self, step=None):
        h = self.state.conflicts()
        self.stats_labels["conflicts"].config(text=f"Conflicts h: {h}")

        total = len(self.history) - 1 if self.history else 0
        shown = total if step is None else step
        self.stats_labels["step"].config(text=f"{self.step_name}: {shown} / {total}")

        if self.temperatures and self.history:
            t = self.temperatures[min(shown, len(self.temperatures) - 1)]
            self.stats_labels["temperature"].config(text=f"Temperature T: {t:.4f}")
        else:
            self.stats_labels["temperature"].config(text="Temperature T: -")

        worse = sum(1 for a, b in zip(self.history, self.history[1:])
                    if b.conflicts() > a.conflicts())
        self.stats_labels["worse"].config(text=f"Accepted worse moves: {worse}")

        discovered, expanded = self.search_stats if self.search_stats else ("-", "-")
        self.stats_labels["discovered"].config(text=f"Discovered: {discovered}")
        self.stats_labels["expanded"].config(text=f"Expanded: {expanded}")

        if not self.history:
            status, color = ("Solved" if h == 0 else "-"), "black"
        elif step is not None and step < total:
            status, color = "Running...", "black"
        elif h == 0:
            status, color = "SOLVED (h = 0)", SAFE_QUEEN
        elif self.step_name == "Generation":
            status, color = "Not solved - generation limit (h > 0)", ATTACKED_QUEEN
        else:
            status, color = "Stuck - local minimum (h > 0)", ATTACKED_QUEEN
        self.stats_labels["status"].config(text=f"Status: {status}", fg=color)

    # ---------------------------------------------------------------
    # BOARD INTERACTION
    # ---------------------------------------------------------------
    def _apply_seed(self):
        seed = self.seed_var.get().strip()
        if seed:
            random.seed(seed)

    def _set_board(self, state, remember_as_start=True):
        self.stop_animation()
        self.run_token += 1  # a search still running in the background is discarded
        self.root.config(cursor="")
        self.enable_buttons()
        self.state = state
        if remember_as_start:
            self.start_state = state
        self.history, self.temperatures = [], None
        self.step_name = "Step"
        self.search_stats = None
        self.draw_board()
        self.draw_chart()
        self.update_stats()

    def new_board(self):
        try:
            n = max(4, min(40, int(self.n_var.get())))
        except (tk.TclError, ValueError):
            n = 8
        self.n_var.set(n)
        self._apply_seed()
        self._set_board(NQueensState.random(n))

    def restore_start(self):
        self._set_board(self.start_state, remember_as_start=False)

    def board_clicked(self, event):
        if self.anim_job is not None or not isinstance(self.state, NQueensState):
            return
        cell = BOARD_PX / self.state.n
        c, r = int(event.x // cell), int(event.y // cell)
        if 0 <= c < self.state.n and 0 <= r < self.state.n:
            self._set_board(self.state.move_queen(c, r))

    # ---------------------------------------------------------------
    # RUNNING ALGORITHMS
    # ---------------------------------------------------------------
    def _prepare_run(self):
        """
        Stop a running animation. An interrupted run did not finish, so the next run
        starts from the board where the interrupted one started.
        """
        if self.anim_job is not None or not isinstance(self.state, NQueensState):
            self.stop_animation()
            self.state = self.run_start
        self.run_start = self.state

    def run_algorithm(self, func, temperature_schedule=None, step_name="Step"):
        self._prepare_run()
        self.disable_buttons()
        self.root.config(cursor="watch")
        self.root.update()

        self._apply_seed()

        try:
            result = func(self.run_start)
        except NotImplementedError as e:
            messagebox.showwarning("Not implemented", str(e))
            return
        finally:
            self.root.config(cursor="")
            self.enable_buttons()

        if not (isinstance(result, tuple) and len(result) == 2):
            messagebox.showerror("Wrong return value", "The algorithm must return (final_state, history).")
            return
        final_state, history = result
        if not history:
            history = [self.run_start, final_state]

        self.history = list(history)
        self.step_name = step_name
        self.search_stats = None
        self.temperatures = temperature_schedule(len(self.history)) if temperature_schedule else None

        print(f"{func.__name__ if hasattr(func, '__name__') else 'algorithm'}: "
              f"{len(self.history) - 1} steps, final h = {final_state.conflicts()}")
        print(final_state, "\n")

        self.animate()

    def run_hill_climbing(self):
        self.run_algorithm(lambda s: algorithms.hill_climbing(s, max_steps=self.max_steps_var.get()))

    def run_random_restart(self):
        self.run_algorithm(algorithms.random_restart_hill_climbing)

    def run_simulated_annealing(self):
        t0 = self.t_start_var.get()
        alpha = self.cooling_var.get()
        self.run_algorithm(
            lambda s: algorithms.simulated_annealing(s, t_start=t0, cooling=alpha,
                                                     max_steps=self.max_steps_var.get()),
            temperature_schedule=lambda length: [t0 * alpha ** k for k in range(length)],
        )

    def run_genetic_algorithm(self):
        self.run_algorithm(
            lambda s: algorithms.genetic_algorithm(s, population_size=self.population_var.get(),
                                                   generations=self.generations_var.get(),
                                                   mutation_rate=self.mutation_var.get()),
            step_name="Generation",
        )

    # ---------------------------------------------------------------
    # SYSTEMATIC SEARCH (cv_07 / cv_08 algorithms, start = the current board)
    # ---------------------------------------------------------------
    def run_search(self, func, use_heuristic=False):
        self._prepare_run()
        self.disable_buttons()
        self.root.config(cursor="watch")
        self.stats_labels["status"].config(text=f"Status: searching ({func.__name__})...", fg="black")

        start = QueensSearchState(self.run_start.queens)  # the board shown in the GUI
        token = self.run_token
        heuristic = HEURISTICS[self.heuristic_var.get()] if use_heuristic else None
        result = {}

        def worker():  # the search runs in a thread so that the window does not freeze
            try:
                if heuristic:
                    result["value"] = func(start, heuristic, limit=SEARCH_LIMIT)
                else:
                    result["value"] = func(start, limit=SEARCH_LIMIT)
            except Exception as e:  # e.g. NotImplementedError
                result["error"] = e

        thread = threading.Thread(target=worker, daemon=True)
        thread.start()

        def wait():
            if token != self.run_token:  # board was replaced meanwhile (e.g. "Restore start")
                return
            if thread.is_alive():
                self.root.after(100, wait)
            else:
                self.root.config(cursor="")
                self.enable_buttons()
                self._search_finished(func.__name__, result)

        wait()

    def _search_finished(self, name, result):
        if "error" in result:
            error = result["error"]
            if isinstance(error, NotImplementedError):
                messagebox.showwarning("Not implemented", str(error))
            else:
                messagebox.showerror("Error", f"{type(error).__name__}: {error}")
            self.update_stats()
            return

        goal_state, discovered, expanded = result["value"]
        print(f"{name}: discovered {discovered}, expanded {expanded}")
        if goal_state is None:
            self.search_stats = (discovered, expanded)
            self.update_stats()
            self.stats_labels["status"].config(text="Status: not found - limit reached", fg=ATTACKED_QUEEN)
            messagebox.showinfo("No solution", f"No goal state found within {SEARCH_LIMIT} expanded states.\n"
                                               f"Discovered: {discovered}, expanded: {expanded}")
            return
        print(f"path length: {len(goal_state.reconstruct_path())}")
        print(goal_state, "\n")

        path = []
        state = goal_state
        while state is not None:
            path.append(state)
            state = state.parent
        self.history = list(reversed(path))  # start board -> ... -> solution
        self.temperatures = None
        self.step_name = "Move"
        self.search_stats = (discovered, expanded)
        self.animate()

    def run_bfs(self):
        self.run_search(search_algorithms.bfs)

    def run_astar(self):
        self.run_search(search_algorithms.astar, use_heuristic=True)

    # ---------------------------------------------------------------
    # ANIMATION
    # ---------------------------------------------------------------
    def _finish_run(self):
        """A finished systematic search becomes a normal board (local search can continue on it)."""
        if isinstance(self.state, QueensSearchState):
            self.state = NQueensState(self.state.queens)

    def animate(self):
        last = len(self.history) - 1
        stride = max(1, last // MAX_FRAMES)
        frames = list(range(0, last + 1, stride))
        if frames[-1] != last:
            frames.append(last)

        def step(i=0):
            k = frames[i]
            self.state = self.history[k]
            self.draw_board()
            self.draw_chart(current_step=k)
            self.update_stats(step=k)
            if i + 1 < len(frames):
                delay = self.delay_var.get()
                if len(frames) <= 30:  # short path (BFS, A*) - slow down to see the moves
                    delay = max(delay, 300)
                self.anim_job = self.root.after(delay, step, i + 1)
            else:
                self.anim_job = None
                self._finish_run()
                self.draw_board()  # redraw neighbour values if enabled
                self.update_stats()

        step()

    def stop_animation(self):
        if self.anim_job is not None:
            self.root.after_cancel(self.anim_job)
            self.anim_job = None

    def skip_animation(self):
        if self.anim_job is None or not self.history:
            return
        self.stop_animation()
        self.state = self.history[-1]
        self._finish_run()
        self.draw_board()
        self.draw_chart()
        self.update_stats()

    def disable_buttons(self):
        for b in self.algorithm_buttons.values():
            b.config(state=tk.DISABLED)

    def enable_buttons(self):
        for b in self.algorithm_buttons.values():
            b.config(state=tk.NORMAL)


if __name__ == "__main__":
    root = tk.Tk()
    app = NQueensGUI(root, n=8)
    root.mainloop()
