import logging
import tkinter as tk
from loader import ConfigLoader
from controller import ClipboardController
from gui import ClipboardGUI

logging.basicConfig(
  level=logging.DEBUG,
  format="%(asctime)s [%(levelname)s] %(message)s"
)

def main():
  root = tk.Tk()
  root.title("区切り変換ツール")
  loader = ConfigLoader("config.ini")
  controller = ClipboardController(loader)
  ClipboardGUI(root,controller)
  root.mainloop()

if __name__ == "__main__": 
  main()

