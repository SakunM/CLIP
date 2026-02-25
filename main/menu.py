import tkinter as tk

class RightClickMenu:
  def __init__(self, widget):
    self.widget = widget

    # メニュー本体
    self.menu = tk.Menu(widget, tearoff=0)
    self.menu.add_command(label="切り取り", command=self.cut)
    self.menu.add_command(label="コピー", command=self.copy)
    self.menu.add_command(label="貼り付け", command=self.paste)

    # 右クリック（Button-3）にメニューをバインド
    widget.bind("<Button-3>", self.show_menu)

  def show_menu(self, event):
      self.menu.tk_popup(event.x_root, event.y_root)

  def cut(self):
      self.widget.event_generate("<<Cut>>")

  def copy(self):
      self.widget.event_generate("<<Copy>>")

  def paste(self):
      self.widget.event_generate("<<Paste>>")


# --- 使用例 ---
if __name__ == "__main__":
  root = tk.Tk()
  text = tk.Text(root, width=40, height=10)
  text.pack()

  # Text に右クリックメニューを装着
  RightClickMenu(text)

  root.mainloop()