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
    
    def config_keys(self) -> str:
        return ['config_one', 'num_option']
```

The `config_keys()` method must return a comprehensive list of all values to load. Any value in the config file that is
not included in that list will not be loaded by the configuration object. Relatedly, if a property name is included
in the `config_keys()` list but is not present in the loaded config data, dumloader will raise a `ConfigError` 
exception explaining which key is missing.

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
    'num_option': 42
}

my_config = MyConfig(**config_options)
```

Config values can be accessed like regular object properties:
```py
print(my_config.config_one)
# Prints Hello, DumLoader

print(my_config.num_option)
# Prints 42
```

### Nested Configs

You can load a nested configuration by taking advantage of the `custom_initializers()` method. This method should return
a dictionary where the keys correspond to property names and the values are functions that will run on the values of 
those functions. While this feature is intended for loading nested configurations, it could also be used to validate
config values.

```py
class MyOuterConfig(DumLoader):
    important_key: str
    inner_config: MyConfig
    
    def config_keys(self):
        return ['important_key', 'inner_config']
    
    def custom_initializers(self):
        return {
            'inner_config': MyConfig # Because we are making a nested config, this needs to be the class's constructor.
        }
```

This sample will load the values of `inner_config` into a `MyConfig` object. The inner keys can be accessed in exactly
the way you would expect:

```py
print(my_config.inner_config.config_one)
# Prints Hello, DumLoader

print(my_config.inner_config.num_option)
# Prints 42
```

## Installation

DumLoader can be downloaded from [PyPI](https://pypi.org/project/dumloader/) using your package manager of choice.

## Non-Goals

DumLoader is intended to be light-weight. It is not intended to be secure against deserialization attacks. For that
reason, you are expected to vet every config that could be loaded by DumLoader.

Do not ask for or expect updates that decrease attack vectors as I only plan to make updates that serve my immediate
needs.