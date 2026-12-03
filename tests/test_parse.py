import pytest

from durasum.parse import parse_duration


@pytest.mark.parametrize(
    ("text", "seconds"),
    [
        ("2h", 7200),
        ("45m", 2700),
        ("90s", 90),
        ("1h30m", 5400),
        ("1h5m30s", 3930),
        ("0m", 0),
        (" 1H30M ", 5400),
    ],
)
def test_the_unit_form_is_read(text, seconds):
    assert parse_duration(text) == seconds


@pytest.mark.parametrize(
    ("text", "seconds"),
    [
        ("-15m", -900),
        ("-1h30m", -5400),
        ("-90s", -90),
    ],
)
def test_a_leading_minus_is_a_correction(text, seconds):
    assert parse_duration(text) == seconds


@pytest.mark.parametrize(
    ("text", "seconds"),
    [
        ("1:30", 5400),
        ("0:45", 2700),
        ("12:05", 43500),
        ("0:00", 0),
        ("100:59", 363540),
        (" 1:30 ", 5400),
        ("-1:30", -5400),
        ("-0:45", -2700),
    ],
)
def test_the_clock_form_is_read(text, seconds):
    assert parse_duration(text) == seconds


@pytest.mark.parametrize(
    "text",
    ["", " ", "-", "h", "1x", "15", "1m1h", "--15m", "+15m", "1.5h", "1h 30m"],
)
def test_anything_else_is_refused_and_named(text):
    with pytest.raises(ValueError) as refused:
        parse_duration(text)
    assert repr(text) in str(refused.value)


@pytest.mark.parametrize("text", ["1:5", "1:75", "1:30:00", "1:60", ":30", "1:", "1:3a"])
def test_a_clock_form_that_is_not_hours_and_minutes_is_refused_and_named(text):
    with pytest.raises(ValueError) as refused:
        parse_duration(text)
    assert repr(text) in str(refused.value)
