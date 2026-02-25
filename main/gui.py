import tkinter as tk
from controller import ClipboardController
from menu import RightClickMenu

class ClipboardGUI:
  def __init__(self, root, controller):
    self.root, self.controller = root, controller
    self.text = tk.Text(self.root, height=5, width=40)
    self.text.pack()

    button_frame = tk.Frame(self.root)
    button_frame.pack()

    RightClickMenu(self.text)

    self.button = tk.Button(button_frame, text="変換してコピー",
      command=self.on_convert)
    self.button.pack(side="left", padx=60, pady=10)

    self.clear_button = tk.Button(button_frame, text="入力をクリア",
      command=self.on_clear)
    self.clear_button.pack(side="right", padx=50, pady=10)

    self.result_label = tk.Label(self.root, text="")
    self.result_label.pack()
  
  def on_convert(self):
    raw = self.text.get("1.0", tk.END).strip()
    message = self.controller.convert(raw)
    self.result_label.config(text=message)

  def on_clear(self):
    self.text.delete("1.0", tk.END)
    self.result_label.config(text="")
    
if __name__ == "__main__":
  from loader import ConfigLoader
  root = tk.Tk()
  root.title("区切り変換ツール（フェイク）")
  loader = ConfigLoader("config.ini")
  controller = ClipboardController(loader)
  ClipboardGUI(root,controller)
  root.mainloop()