import pytest
from main.loader import ConfigLoader
from main.controller import ClipboardController

@pytest.fixture
def sample_ini(tmp_path):
  ini = tmp_path/"confit.ini"
  ini.write_text(
    r"""
    [input]
    delimiter = \n
    [output]
    delimiter = ,
    [mode]
    type = real
    [validation]
    expected_fields = 5
    """
  )
  return ini

def test_loader_reads_ini(sample_ini):
  loder = ConfigLoader(sample_ini)

  assert loder.get_config("input","delimiter") == r"\n"
  assert loder.get_config("output", "delimiter") == ","
  assert loder.get_config("mode", "type") == "real"
  assert loder.get_config("validation", "expected_fields") == "5"

def test_contorller_convert(sample_ini):
  cc = ClipboardController(ConfigLoader(sample_ini))
  res,_ = cc.convert("155.736\n157.550\n\n154.418\n  159.228\n  151.533")
  assert res == "155.736,157.550,154.418,159.228,151.533"

def test_convert_validation(sample_ini):
  loader = ConfigLoader(sample_ini)
  cc = ClipboardController(loader)
  raw = "1.23\nabc\n7.78"
  _, msg = cc.convert(raw)
  assert "実数" in msg