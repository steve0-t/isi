from gui.visualizer import PuzzleGUI
import tkinter as tk


def main():
    root = tk.Tk()
    app = PuzzleGUI(root, size=3)  # you can change size=4 for 15-puzzle, etc.
    root.mainloop()


if __name__ == "__main__":
    main()
