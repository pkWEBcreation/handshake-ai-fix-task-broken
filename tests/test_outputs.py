import json
from pathlib import Path

REPORT = Path("/app/report.json")


# Criterion 1: "/app/report.json exists."
def test_report_exists():
    """Verifies success criterion 1: /app/report.json exists."""
    assert REPORT.exists(), "no /app/report.json found"


# Criterion 2: "/app/report.json contains valid JSON."
def test_report_is_valid_json():
    """Verifies success criterion 2: /app/report.json contains valid JSON."""
    assert REPORT.exists(), "no /app/report.json found"
    try:
        json.loads(REPORT.read_text())
    except json.JSONDecodeError as e:
        raise AssertionError(f"report.json is not valid JSON: {e}")


# Criterion 3: "JSON contains key total_requests == 6."
def test_total_requests_is_six():
    """Verifies success criterion 3: total_requests == 6."""
    data = json.loads(REPORT.read_text())
    assert data.get("total_requests") == 6, (
        f"expected total_requests=6, got {data.get('total_requests')!r}"
    )


# Criterion 4: "JSON contains key unique_ips == 3."
def test_unique_ips_is_three():
    """Verifies success criterion 4: unique_ips == 3."""
    data = json.loads(REPORT.read_text())
    assert data.get("unique_ips") == 3, (
        f"expected unique_ips=3, got {data.get('unique_ips')!r}"
    )


# Criterion 5: 'JSON contains key top_path == "/index.html".'
def test_top_path_is_index_html():
    """Verifies success criterion 5: top_path == /index.html."""
    data = json.loads(REPORT.read_text())
    assert data.get("top_path") == "/index.html", (
        f'expected top_path="/index.html", got {data.get("top_path")!r}'
    )
