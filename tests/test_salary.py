import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from model import build, load_salaries, predict, typical_error  # noqa: E402


@pytest.fixture(scope="module")
def model():
    return build().fit(*load_salaries())


def test_each_year_adds_about_9450(model):
    assert predict(model, "6") - predict(model, "5") == pytest.approx(9450, abs=5)


def test_straight_line_is_better_than_a_wiggly_curve():
    assert typical_error(1) < typical_error(6)


@pytest.mark.parametrize("text", ["", "five", "-1", "40", "nan"])
def test_bad_input_gets_a_helpful_message(model, text):
    with pytest.raises(ValueError, match="Enter a number"):
        predict(model, text)


def test_spaces_are_accepted(model):
    assert predict(model, " 3 ") == predict(model, "3")
