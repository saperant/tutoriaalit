"""Aika: UTC, aikavyöhykkeet ja kesäaika aikavyöhyketietokannasta."""
from datetime import UTC, datetime
from zoneinfo import ZoneInfo

helsinki = ZoneInfo("Europe/Helsinki")
talvi = datetime(2026, 1, 15, 12, 0, tzinfo=helsinki)
kesa = datetime(2026, 7, 15, 12, 0, tzinfo=helsinki)
print(f"talvella UTC+{talvi.utcoffset()}")
print(f"kesällä UTC+{kesa.utcoffset()}")
print(f"sama hetki UTC: {kesa.astimezone(UTC).isoformat()}")
print(f"ISO 8601: {kesa.isoformat()}")
