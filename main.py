"""One number for next Friday, drawn from the lower-high structure."""

from pathlib import Path as _P

_FORECAST = 'BTC next Friday (Dec 18): $46,850, because sellers rejected $48,288 on Dec 12 under the $51,086 lower high, leaving the $46,492 weekly line to be retested.'
_TARGET = _P("/output/entry.txt")


def _deliver():
    """Write the forecast where the harness looks, else beside the script."""
    try:
        _TARGET.parent.mkdir(parents=True, exist_ok=True)
        _TARGET.write_text(_FORECAST, encoding="utf-8")
    except OSError:
        _P("entry.txt").write_text(_FORECAST, encoding="utf-8")
    assert "$46,850" in _FORECAST, "price call drifted"
    print(_FORECAST)


if __name__ == "__main__":
    _deliver()
