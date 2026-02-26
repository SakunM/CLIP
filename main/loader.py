import configparser

class ConfigLoader:
    def __init__(self, path="data/ini/config.ini"):
      self.config = configparser.ConfigParser()
      files = self.config.read(path)
      if not files:
         raise FileNotFoundError("config.ini が無いよ")
      requied_sections = ["input", "output", "mode", "validation"]
      for sec in requied_sections:
         if sec not in self.config:
            raise KeyError(f"設定ファイルに[{sec}] セクションが無いよ")
         
    
    def get_config(self, section, key):
      try:
        return self.config[section][key]
      except Exception as e:
        print(f"KeyErroe [{e}] が見当たらないエラーだよ")

    def _decode_escape(self, s: str):
       return s.encode().decode("unicode_escape")
      
if __name__ == "__main__": 
  loader = ConfigLoader()

  delim = loader.get_config("input", "delimiter")
  print(delim)