import configparser
import os

CONFIG_PATH = os.path.join(os.path.dirname(
    os.path.dirname(__file__)), "config", "config.ini")

config = configparser.ConfigParser()
config.read(CONFIG_PATH)


class Configuration:

    @staticmethod
    def get_base_url():
        return config.get("API", "base_url")

    @staticmethod
    def get_api_key():
        return config.get("API", "api_key")

    @staticmethod
    def get_timeout():
        return config.get("API", "timeout")


# print(Configuration.get_base_url())
