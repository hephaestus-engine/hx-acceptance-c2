"""Reading a duration a person wrote."""

import re

# Hours, minutes and seconds, each optional but in that order, after an
# optional sign: `2h`, `45m`, `1h30m`, `90s`, `1h5m30s`, `-15m`.
_UNIT_FORM = re.compile(r"(?P<sign>-)?(?:(?P<h>\d+)h)?(?:(?P<m>\d+)m)?(?:(?P<s>\d+)s)?")

# An optional sign, hours, a colon, then minutes from 00 to 59: `1:30`,
# `0:45`, `12:05`, `-1:30`.
_CLOCK_FORM = re.compile(r"(?P<sign>-)?(?P<h>\d+):(?P<m>[0-5]\d)")


def parse_duration(text: str) -> int:
    """The number of seconds in a duration written in the unit or clock form.

    The unit form is hours, minutes and seconds, each optional but in that
    order: `2h`, `45m`, `1h30m`, `90s`, `1h5m30s`. Case and surrounding
    spaces do not matter. A leading `-` makes the duration negative: the log
    records a correction as a negative entry, such as `-15m`.

    The clock form is hours, a colon, then exactly two digits of minutes from
    `00` to `59`: `1:30` is 5400 seconds, `0:45` is 2700, `12:05` is 43500.
    A leading `-` makes it negative, as in the unit form: `-1:30` is -5400.

    Raises ValueError, naming the input, for anything else, including a clock
    form whose minutes are not two digits or are 60 or more (`1:5`, `1:75`)
    and one with seconds (`1:30:00`).
    """
    cleaned = text.strip().lower()
    clock = _CLOCK_FORM.fullmatch(cleaned)
    if clock is not None:
        seconds = int(clock["h"]) * 3600 + int(clock["m"]) * 60
        return -seconds if clock["sign"] else seconds
    match = _UNIT_FORM.fullmatch(cleaned)
    if match is None or not any(match.group(unit) for unit in ("h", "m", "s")):
        raise ValueError(f"not a duration: {text!r}")
    seconds = int(match["h"] or 0) * 3600 + int(match["m"] or 0) * 60 + int(match["s"] or 0)
    return -seconds if match["sign"] else seconds
