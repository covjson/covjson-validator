import jsonschema
import pytest

from tools.validator import validate_parameter


def test_parameter_with_categories_and_unit_is_rejected():
    param = {
        "type": "Parameter",
        "unit": {"symbol": "K"},
        "observedProperty": {
            "label": {"en": "Land cover"},
            "categories": [{"id": "forest", "label": {"en": "Forest"}}],
        },
    }
    with pytest.raises(jsonschema.ValidationError, match="MUST NOT have a 'unit' member"):
        validate_parameter(param)


def test_parameter_with_categories_without_unit_is_accepted():
    param = {
        "type": "Parameter",
        "observedProperty": {
            "label": {"en": "Land cover"},
            "categories": [{"id": "forest", "label": {"en": "Forest"}}],
        },
        "categoryEncoding": {"forest": 1},
    }
    assert validate_parameter(param) == [1]
