import json
import csv
import importlib
import random
from datetime import datetime, timedelta

def load_json(path):
  try:
    with open(path, "r", encoding="utf-8") as f:
      return json.load(f)
  except Exception as e:
    print("JSON 読み込みエラー", e)
    return None

  
def load_class(path):
  module_name, class_name = path.rsplit(".", 1)
  module = importlib.import_module(module_name)
  return getattr(module, class_name)

def load_csv(path):
  with open(path, encoding="utf-8") as f:
    return list(csv.reader(f))

def seq_dates(days=5):
  today = datetime(2026, 1, 20).date()
  return [today - timedelta(days = (days-1 -i)) for i in range(days)]



if __name__ == "__main__":
  days = seq_dates()
  print(days)