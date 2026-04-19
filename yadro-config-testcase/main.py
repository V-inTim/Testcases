import copy

from src.parsers.scheme_parser import SchemaParser
from src.parsers.config_parser import ConfigParser
from src.parsers.delta_parser import DeltaParser
from src.generators.config_generator import ConfigGenerator
from src.generators.meta_generator import MetaGenerator
from src.generators.delta_generator import DeltaGenerator
from src.generators.patсhed_config_generator import PatchedConfigGenerator


def main():
    scheme = SchemaParser.parse("input/impulse_test_input.xml")
    ConfigGenerator.generate("out/config.xml", scheme)
    MetaGenerator.generate("out/meta.json", scheme)

    config = ConfigParser.parse("input/config.json")
    patched_config = ConfigParser.parse("input/patched_config.json")
    DeltaGenerator.generate("out/delta.json", config, patched_config)

    delta = DeltaParser.parse("out/delta.json")
    PatchedConfigGenerator.generate(
        "out/res_patched_config.json",
        copy.copy(config),
        delta,
    )


if __name__ == "__main__":
    main()
