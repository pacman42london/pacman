import pytest
from preprocessors import Parser

"""
Run with
uv run pytest testing/preprocessors/test_config_parser.py -v -s -rf
to show individual tests (-v), output (-s) with a description (-rf)
"""
CONF_1_PATH = "testing/preprocessors/invalid_configs/test_config_1.json"
CONF_2_PATH = "testing/preprocessors/invalid_configs/test_config_2.json"
CONF_3_PATH = "testing/preprocessors/invalid_configs/test_config_3.json"
CONF_4_PATH = "testing/preprocessors/invalid_configs/test_config_4.json"
CONF_5_PATH = "testing/preprocessors/invalid_configs/test_config_5.json"
CONF_6_PATH = "testing/preprocessors/invalid_configs/test_config_6.json"
CONF_7_PATH = "testing/preprocessors/invalid_configs/test_config_7.json"
CONF_8_PATH = "testing/preprocessors/invalid_configs/test_config_8.json"
CONF_9_PATH = "testing/preprocessors/invalid_configs/test_config_9.json"
CONF_10_PATH = "testing/preprocessors/invalid_configs/test_config_10.json"

ALL_INVALID_CONFS = [CONF_1_PATH, CONF_2_PATH, CONF_3_PATH, CONF_4_PATH,
                     CONF_5_PATH, CONF_6_PATH, CONF_7_PATH, CONF_8_PATH,
                     CONF_9_PATH, CONF_10_PATH]
INVALID_IDS = ["empty_ghosts_list", "empty_levels_list", "empty_json",
               "no_levels_key", "ghost_misses_field", "ghost_invalid_field",
               "config_with_#", "empty_file", "ghosts_list_is_string",
               "levels_list_is_string"]


@pytest.fixture
def config_1():
    return Parser().parse_config(CONF_1_PATH)


@pytest.fixture
def config_2():
    return Parser().parse_config(CONF_2_PATH)


@pytest.fixture(params=ALL_INVALID_CONFS,
                ids=INVALID_IDS)
def config_path(request):
    return request.param


def test_evaluate_configs(config_path):
    config = Parser().parse_config(config_path)
    assert config


def test_evaluate_empty_levels(config_1):
    assert len(config_1.levels[0].ghosts) == 4


def test_evaluate_empty_ghosts(config_2):
    assert len(config_2.levels) > 0


"""
def test_show_config(config_path):
    config = Parser().parse_config(config_path)
    print("\n", config)
"""
