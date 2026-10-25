import unittest
from dumloader import DumLoader


class TestConfig(DumLoader):
    def config_keys(self) -> list[str]:
        return ["sample_key", "a_number"]


class BasicTests(unittest.TestCase):

    def setUp(self) -> None:
        self.toml_str = """
sample_key = "hello, world"
a_number = 42
        """
        self.json_str = """
{
  "sample_key": "hello, JSON",
  "a_number": 42
}
        """

    def test_loads_json(self):
        import json
        d = json.loads(self.json_str)

        tc = TestConfig(**d)

        self.assertIsInstance(tc, TestConfig)
        self.assertEqual(tc.sample_key, "hello, JSON")
        self.assertEqual(tc.a_number, 42)

    def test_loads_toml(self):
        import tomllib
        toml = tomllib.loads(self.toml_str)

        tc = TestConfig(**toml)
        self.assertIsInstance(tc, TestConfig)
        self.assertEqual(tc.sample_key, "hello, world")
        self.assertEqual(tc.a_number, 42)

    def test_loads_config(self):
        pass