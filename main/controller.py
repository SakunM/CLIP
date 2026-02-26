import pyperclip
from main.loader import ConfigLoader

class ClipboardController:
  def __init__(self, loader):
    self.loader = loader
  
  def convert(self, raw=None):
    if raw is None:
      raw = pyperclip.paste()
    input_delm = self.loader.get_config("input", "delimiter")
    output_delm = self.loader.get_config("output", "delimiter")
    input_delm = self.loader._decode_escape(input_delm)
    fields = [f.strip() for f in raw.split(input_delm) if f.strip()]
    try:
      for f in fields:
        float(f)
    except Exception as e:
      return None, "実数に変換できないよ！"
    converted = output_delm.join(fields)
    pyperclip.copy(converted)
    return converted, None


if __name__ == "__main__": 
  loader = ConfigLoader("data/ini/config.ini")
  controller = ClipboardController(loader)
  res = controller.convert("155.736\n157.550\n\n154.543\n  152.234\n  151.533")
  print(res)