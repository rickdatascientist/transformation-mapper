import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]


def test_cli_generates_json_html_and_validation(tmp_path):
    source = ROOT / "benchmarks" / "opportunities_v1.jsonl"
    portfolio = tmp_path / "portfolio.json"
    page = tmp_path / "index.html"
    validation = tmp_path / "validation.json"
    score = subprocess.run([sys.executable, "-m", "transformation_mapper.cli", "score", "--input", source, "--output", portfolio, "--html", page], cwd=ROOT, check=False)
    validate = subprocess.run([sys.executable, "-m", "transformation_mapper.cli", "validate-suite", "--input", source, "--output", validation], cwd=ROOT, check=False)
    assert score.returncode == validate.returncode == 0
    assert portfolio.exists() and validation.exists()
    html = page.read_text(encoding="utf-8")
    assert "SYNTHETIC" in html and "viewport" in html and "NO_BUILD" in html
