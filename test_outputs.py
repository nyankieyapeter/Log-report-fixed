import json
from pathlib import Path

REPORT = Path("/app/report.json")


def _load():
    """Load the report as JSON; fails loudly if it is missing or malformed."""
    assert REPORT.exists(), "no /app/report.json found"
    return json.loads(REPORT.read_text())


def test_report_is_valid_json_object():
    """Criterion 1: /app/report.json exists and holds a single JSON object."""
    assert REPORT.exists(), "no /app/report.json found"
    data = json.loads(REPORT.read_text())
    assert isinstance(data, dict), "report.json must contain a JSON object"


def test_total_requests():
    """Criterion 2: total_requests equals the number of request lines (6)."""
    data = _load()
    assert data.get("total_requests") == 6


def test_unique_ips():
    """Criterion 3: unique_ips equals the number of distinct client IPs (3)."""
    data = _load()
    assert data.get("unique_ips") == 3


def test_top_path():
    """Criterion 4: top_path is the most-requested path ('/index.html')."""
    data = _load()
    assert data.get("top_path") == "/index.html"
