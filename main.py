from config import Config
from humidity_checker import Captor

config = Config()
captor = Captor(config.low_hum_config, config.high_hum_config)
captor.run()