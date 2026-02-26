import tkinter as tk
from main.loader import ConfigLoader
from main.controller import ClipboardController
from main.gui import ClipboardGUI

def main():
  root = tk.Tk()
  loader = ConfigLoader("data/ini/config.ini")
  controller = ClipboardController(loader)
  ClipboardGUI(root,controller)
  root.mainloop()

if __name__ == "__main__": 
  main()

