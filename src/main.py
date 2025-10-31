import tkinter as tk
from gui.aplicacion import AplicacionCripto

def main():
    root = tk.Tk()
    app = AplicacionCripto(root)
    root.mainloop()

if __name__ == "__main__":
    main()
    