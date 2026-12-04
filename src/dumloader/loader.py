import tomllib
import json

class ConfigError(Exception):
    pass

class DumLoader:
    def config_keys(self) -> list[str]:
        return []

    def custom_initializers(self) -> dict:
        return {}

    def __init__(self, **kwargs):
        initializers = self.custom_initializers()

        for expected in self.config_keys():
            if expected in kwargs:
                val = kwargs[expected]
                if expected in initializers:
                    if isinstance(val, dict):
                        val = initializers[expected](**val)
                    else:
                        val = initializers[expected](val)
                setattr(self, expected, val)
            else:
                raise ConfigError(f"Config key '{expected}' not found in config file.")

    @classmethod
    def from_json(cls, file_name):
        with open(file_name, "r", encoding='utf-8') as f:
            config = json.load(f)
            return cls(**config)

    @classmethod
    def from_toml(cls, file_name):
        with open(file_name, "rb") as f:
            config = tomllib.load(f)
            return cls(**config)