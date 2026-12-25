from datetime import date

from power.clock import half_hours_in_day


def test_normal_day_has_48_half_hours():
    assert half_hours_in_day(date(2026, 12, 1)) == 48

def test_change_day_has_48_half_hours():
    assert half_hours_in_day(date(2026, 3, 29)) == 46
    assert half_hours_in_day(date(2026, 10, 25)) == 50
