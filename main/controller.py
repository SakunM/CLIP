import pyperclip
from loader import ConfigLoader

class ClipboardController:
  def __init__(self, loader):
    self.loader = loader
  
  def convert(self, raw_text):
    input_delm = self.loader.get_config("input", "delimiter")
    output_delm = self.loader.get_config("output", "delimiter")
    input_delm = self.loader._decode_escape(input_delm)

    fields = raw_text.split(input_delm)
    converted = output_delm.join(fields)
    pyperclip.copy(converted)
    return converted


if __name__ == "__main__": 
  loader = ConfigLoader("config.ini")
  controller = ClipboardController(loader)
  res = controller.convert("155.736\n157.550\n154.418\n159.228\n151.533")
  print(res)
