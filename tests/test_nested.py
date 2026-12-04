import json
import tomllib
import unittest

from dumloader import DumLoader, ConfigError

class InnerConfig(DumLoader):
    inner_key_one: str
    inner_key_two: int

    def config_keys(self) -> list[str]:
        return ["inner_key_one", "inner_key_two"]


class OuterConfig(DumLoader):
    outer_key_1: str
    outer_key_2: int
    nested_config: InnerConfig

    def config_keys(self) -> list[str]:
        return ["outer_key_1", "outer_key_2", "nested_config"]

    def custom_initializers(self) -> dict:
        return {
            "nested_config": InnerConfig,
        }


json_str = """
{
  "outer_key_1": "Outer string",
  "outer_key_2": 111,
  "nested_config": {
    "inner_key_one": "Inner string",
    "inner_key_two": 74
  }
}
"""


class NestedTests(unittest.TestCase):

    def test_loads_json_properly(self):
        d = json.loads(json_str)
        tc = OuterConfig(**d)

        assert isinstance(tc, OuterConfig)
        assert isinstance(tc.nested_config, InnerConfig)
        assert tc.nested_config.inner_key_one == "Inner string"
        assert tc.nested_config.inner_key_two == 74

    def test_custom_initializers_work_as_functions(self):
        class ValidatingOuterConfig(OuterConfig):
            def custom_initializers(self) -> dict:
                return {
                    "nested_config": InnerConfig,
                    "outer_key_2": lambda value: value + 1,
                }

        d = json.loads(json_str)

        tc = ValidatingOuterConfig(**d)

        assert tc.outer_key_2 == 112