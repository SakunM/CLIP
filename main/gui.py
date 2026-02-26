import tkinter as tk
from main.controller import ClipboardController
"""
  建て並びの表計算データをコピーして、カンマ区切りに変換
  そのまま、トレーディングビューに渡すためのツールだよ
"""

class ClipboardGUI:
  def __init__(self, root, controller:ClipboardController):
    self.root, self.controller = root, controller
    self.root.title("Clip")
    self.root.geometry("400x150")
    self.root.resizable(False,False)

    button_frame = tk.Frame(self.root)
    button_frame.pack()
    m_14 = "Meiryo,14"

    self.label = tk.Label(
      self.root,
      text="クリックボードから変換できます",
      bg = "#f0f0f0", anchor="w",
      font=m_14, width=50, relief="solid", bd = 1
    )
    self.label.pack(padx=50, pady=10)

    btn_frame = tk.Frame(self.root)
    btn_frame.pack(pady=5)

    self.btn_convert = tk.Button(
      btn_frame, text="Convert", command=self.on_convert, font=m_14)
    self.btn_convert.grid(row=0, column=0, padx=20, pady=20)

    self.btn_clear = tk.Button(
      btn_frame, text="Clear", command=self.on_clear, font=m_14)
    self.btn_clear.grid(row=0, column=1, padx=20, pady=20)

  def on_convert(self):
    res, error = self.controller.convert()
    if error:
      self.label.config(text=error, highlightbackground="red", highlightthickness=2)
    else:
      self.label.config(text=res, highlightthickness=0)

  def on_clear(self):
    self.label.config(text="", highlightthickness=0)

if __name__ == "__main__":
  from main.loader import ConfigLoader
  root = tk.Tk()
  loader = ConfigLoader("data/ini/config.ini")
  controller = ClipboardController(loader)
  ClipboardGUI(root,controller)
  root.mainloop()