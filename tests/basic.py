import unittest
from unittest.mock import patch, mock_open

from dumloader import DumLoader
from dumloader.loader import ConfigError


class TestConfig(DumLoader):
    def config_keys(self) -> list[str]:
        return ["sample_key", "a_number"]


toml_str = """
sample_key = "hello, world"
a_number = 42
"""

json_str = """
{
  "sample_key": "hello, JSON",
  "a_number": 42
}
"""


class BasicTests(unittest.TestCase):


    def test_loads_json(self):
        import json
        d = json.loads(json_str)

        tc = TestConfig(**d)

        self.assertIsInstance(tc, TestConfig)
        self.assertEqual(tc.sample_key, "hello, JSON")
        self.assertEqual(tc.a_number, 42)

    def test_loads_toml(self):
        import tomllib
        toml = tomllib.loads(toml_str)

        tc = TestConfig(**toml)
        self.assertIsInstance(tc, TestConfig)
        self.assertEqual(tc.sample_key, "hello, world")
        self.assertEqual(tc.a_number, 42)

    def test_loads_json_config(self):
        m = mock_open(read_data=json_str)

        with patch("builtins.open", m):
            tc = TestConfig.from_json("dummy_non_existent_file.json")

            self.assertIsInstance(tc, TestConfig)
            self.assertEqual(tc.sample_key, "hello, JSON")
            self.assertEqual(tc.a_number, 42)

    def test_loads_toml_config(self):
        m = mock_open(read_data=bytes(toml_str, 'utf-8'))

        with patch("builtins.open", m):
            tc = TestConfig.from_toml("dummy_non_existent_file.toml")

            assert isinstance(tc, TestConfig)
            assert tc.sample_key == "hello, world"
            assert tc.a_number == 42

    def test_missing_key_throws(self):
        class ExtraKeyConfig(DumLoader):
            def config_keys(self) -> list[str]:
                return ['sample_key', 'a_number', 'missing_key']

        import json

        data = json.loads(json_str)

        with self.assertRaises(ConfigError) as cm:
            ExtraKeyConfig(**data)

        assert cm.exception.args[0] == "Config key 'missing_key' not found in config file."

    def test_extra_key_ignored(self):
        extra_key = """
sample_key = "hello, extra key"
a_number = 23
extra_key = "This key shouldn't be parsed"
        """

        import tomllib

        data = tomllib.loads(extra_key)

        tc = TestConfig(**data)

        assert isinstance(tc, TestConfig)
        assert tc.sample_key == "hello, extra key"
        assert tc.a_number == 23
        assert not hasattr(tc, 'extra_key')
