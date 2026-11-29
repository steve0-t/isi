from gui.visualizer import NQueensGUI
import tkinter as tk


def main():
    root = tk.Tk()
    app = NQueensGUI(root, n=8)  # board size can also be changed in the GUI
    root.mainloop()


if __name__ == "__main__":
    main()
