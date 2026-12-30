import tkinter as tk
from tkinter import ttk, filedialog, messagebox

from puzzle import load_puzzle
from solver import solve_csp
from search import solve_search


class PuzzleVisualizer(tk.Tk):
    def __init__(self, default_file="data/easy4.txt"):
        super().__init__()
        self.title("Intelligent Puzzle Solver - Visualization")
        self.geometry("820x650")
        self.resizable(True, True)

        self.grid_data = load_puzzle(default_file)
        self.original = [row[:] for row in self.grid_data]
        self.steps = []
        self.step_index = 0
        self.animation_id = None

        toolbar = ttk.Frame(self, padding=10)
        toolbar.pack(fill="x")
        ttk.Label(toolbar, text="Puzzle:").pack(side="left")
        self.file_label = ttk.Label(toolbar, text=default_file)
        self.file_label.pack(side="left", padx=(5, 15))
        ttk.Button(toolbar, text="Open", command=self.open_puzzle).pack(side="left")

        ttk.Label(toolbar, text="Algorithm:").pack(side="left", padx=(15, 5))
        self.algorithm = ttk.Combobox(toolbar, values=["csp", "dfs", "bfs", "astar"], state="readonly", width=8)
        self.algorithm.set("csp")
        self.algorithm.pack(side="left")
        ttk.Button(toolbar, text="Solve & Animate", command=self.solve).pack(side="left", padx=10)

        ttk.Label(toolbar, text="Board:").pack(side="left")
        self.board_size = ttk.Combobox(toolbar, values=["4×4", "9×9"], state="readonly", width=7)
        self.board_size.set("4×4" if len(self.grid_data) == 4 else "9×9")
        self.board_size.bind("<<ComboboxSelected>>", self.change_board_size)
        self.board_size.pack(side="left", padx=(5, 10))

        main = ttk.Frame(self, padding=10)
        main.pack(fill="both", expand=True)
        self.canvas = tk.Canvas(main, bg="#f4f6f8", highlightthickness=0)
        self.canvas.pack(side="left", fill="both", expand=True)

        side = ttk.Frame(main, width=220, padding=(10, 0, 0, 0))
        side.pack(side="right", fill="y")
        ttk.Label(side, text="Search activity", font=("Segoe UI", 11, "bold")).pack(anchor="w")
        self.log = tk.Text(side, width=28, height=28, state="disabled", wrap="word")
        self.log.pack(fill="both", expand=True)

        self.status = ttk.Label(self, text="Ready", anchor="w", padding=8)
        self.status.pack(fill="x")
        self.bind("<Configure>", lambda _event: self.draw_grid())
        self.draw_grid()

    def open_puzzle(self):
        path = filedialog.askopenfilename(filetypes=[("Text puzzles", "*.txt"), ("All files", "*")])
        if not path:
            return
        try:
            self.grid_data = load_puzzle(path)
            self.original = [row[:] for row in self.grid_data]
            self.file_label.configure(text=path)
            self.board_size.set("4×4" if len(self.original) == 4 else "9×9")
            self.algorithm.configure(values=["csp", "dfs", "bfs", "astar"])
            self.algorithm.set("csp")
            self.steps = []
            self.log_clear()
            self.status.configure(text="Puzzle loaded")
            self.draw_grid()
        except Exception as exc:
            messagebox.showerror("Could not load puzzle", str(exc))

    def draw_grid(self, highlight=None, action=""):
        self.canvas.delete("all")
        n = len(self.grid_data)
        box = 2 if n == 4 else 3
        width = self.canvas.winfo_width()
        height = self.canvas.winfo_height()
        if width < 300 or height < 300:
            width = max(width, 500)
            height = max(height, 500)
        margin = 25
        size = min(width - 2 * margin, height - 2 * margin)
        cell = size / n
        x0 = (width - size) / 2
        y0 = (height - size) / 2

        for r in range(n):
            for c in range(n):
                x1 = x0 + c * cell
                y1 = y0 + r * cell
                x2 = x1 + cell
                y2 = y1 + cell
                fill = "white"
                if highlight == (r, c):
                    fill = "#b8e6ff" if action != "remove" else "#ffb8b8"
                elif self.original[r][c] != 0:
                    fill = "#e8edf3"
                self.canvas.create_rectangle(x1, y1, x2, y2, fill=fill, outline="#9aa4ae")
                value = self.grid_data[r][c]
                if value:
                    color = "#1f2937" if self.original[r][c] else "#0b66c3"
                    self.canvas.create_text((x1+x2)/2, (y1+y2)/2, text=str(value),
                                            font=("Segoe UI", max(18, int(cell*0.38)), "bold"), fill=color)
        for i in range(box, n, box):
            pos = x0 + i * cell
            self.canvas.create_line(pos, y0, pos, y0 + size, width=3, fill="#1f2937")
            pos = y0 + i * cell
            self.canvas.create_line(x0, pos, x0 + size, pos, width=3, fill="#1f2937")
        self.canvas.create_rectangle(x0, y0, x0+size, y0+size, outline="#1f2937", width=3)

    def log_clear(self):
        self.log.configure(state="normal")
        self.log.delete("1.0", "end")
        self.log.configure(state="disabled")

    def log_add(self, text):
        self.log.configure(state="normal")
        self.log.insert("end", text + "\n")
        self.log.see("end")
        self.log.configure(state="disabled")

    def solve(self):
        if self.animation_id:
            self.after_cancel(self.animation_id)
            self.animation_id = None
        algorithm = self.algorithm.get()

        self.steps = []
        self.log_clear()
        self.status.configure(text="Searching...")
        self.update_idletasks()

        if algorithm == "csp":
            def trace(grid, r, c, value, action):
                if len(self.steps) < 5000:
                    self.steps.append((grid, r, c, value, action))
            result = solve_csp(self.original, callback=trace)
        else:
            def trace(grid):
                if len(self.steps) < 3000:
                    self.steps.append((grid, None, None, None, "explore"))
            result = solve_search(self.original, algorithm, callback=trace)

        if result.solved:
            self.steps.append(([row[:] for row in result.grid], None, None, None, "solved"))
        self.step_index = 0
        self.grid_data = [row[:] for row in self.original]
        self.status.configure(text=f"Solved: {result.solved} | Nodes: {result.nodes} | Time: {result.elapsed:.6f}s")
        self.animate()

    def animate(self):
        if self.step_index >= len(self.steps):
            if hasattr(self, "final_result"):
                pass
            self.grid_data = [row[:] for row in self.steps[-1][0]] if self.steps else [row[:] for row in self.original]
            self.draw_grid()
            self.animation_id = None
            return

        grid, r, c, value, action = self.steps[self.step_index]
        self.grid_data = [row[:] for row in grid]
        self.draw_grid((r, c) if r is not None else None, action)
        if r is not None:
            text = f"{action.title()} R{r+1}C{c+1} = {value}" if action == "assign" else f"Backtrack R{r+1}C{c+1}"
            self.log_add(text)
        else:
            if self.step_index % 10 == 0:
                empties = sum(v == 0 for row in grid for v in row)
                self.log_add(f"Explore state ({empties} empty)")
        self.step_index += 1
        self.animation_id = self.after(25, self.animate)

    def change_board_size(self, _event=None):
        preset = "data/easy4.txt" if self.board_size.get() == "4×4" else "data/easy9.txt"
        try:
            self.grid_data = load_puzzle(preset)
            self.original = [row[:] for row in self.grid_data]
            self.file_label.configure(text=preset)
            self.steps = []
            self.step_index = 0
            self.log_clear()
            self.status.configure(text=f"Loaded {self.board_size.get()} puzzle")
            if len(self.original) == 9:
                self.algorithm.configure(values=["csp", "dfs", "bfs", "astar"])
            else:
                self.algorithm.configure(values=["csp", "dfs", "bfs", "astar"])
            self.algorithm.set("csp")
            self.draw_grid()
        except Exception as exc:
            messagebox.showerror("Could not load preset", str(exc))
