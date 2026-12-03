# Dumloader

Dumloader is a naive tool for loading configuration objects from files. It works on a simple principle that files loaded
will return lists of key-value pairs and that those keys map directly to fields within the target object.

It performs no verification of any kind on the loaded data (hence the moniker "naive"). As such, it is not intended to 
be used in any environment where untrusted data may be loaded.

This project was born out of a need for a fast, simple, and reusable configuration loader tool. I needed to load only
config files that I could manually verify, and as such, strong security is a non-goal.

It really has only two quality of life features:

* Helper methods to quickly load configuration objects from path strings
* Simple initializer settings that allow for nested configurations.

## Usage

To use dumloader, you create a configuration object that derives from the `DumLoader` class:
```py
from dumloader import DumLoader

class MyConfig(DumLoader):
    config_one: str
    num_option: int
    
    def config_two(self) -> str:
        return ['config_one', 'num_option']
```

Once you have a derived class, you can load a config like so:
```py
my_config = MyConfig.load_json('path/to/config.json')

# Or

my_config = MyConfig.load_toml('path/to/config.toml')
```

At the moment, only `json` and `toml` formats are natively supported, but you can always initialize a config object
from any dictionary variable:
```py
config_options = {
    'config_one': 'Hello, DumLoader',
    'num_options': 42
}

my_config = MyConfig(**config_options)
```

## Installation

DumLoader can be downloaded from [PyPI](https://pypi.org/project/dumloader/) using your package manager of choice.