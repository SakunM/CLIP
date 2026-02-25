import logging

logging.basicConfig(
  level=logging.INFO,
  format="%(asctime)s [%(levelname)s] %(message)s"
)

if __name__ == "__main__": 
  logging.info("アプリ起動")
  logging.debug("デバッグ情報")
  logging.error("エラー発生")
  logging.info("ロギングを使用するよ")