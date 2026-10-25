from ..dumloader import DumLoader

class SampleConfig(DumLoader):
    def config_keys(self) -> list[str]:
        return ['sample_1', 'sample_2', 'test']
