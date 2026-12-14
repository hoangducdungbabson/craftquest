"""Run with uv run python verify.py. Add --live to test the class key."""
import os
import sys
from unittest.mock import patch
from app import app

outputs, data = app.run()
print("Default:", data["status"], data["counts"])
assert data["counts"] == data["sql_counts"] == (200, 100)
assert "29 min" in data["guide"]
cases = 0
for theme in data["themes"]:
    for age in [6, 12, 18]:
        for minutes in [20, 34, 35, 39, 40, 45, 54, 55, 59, 60, 120]:
            rows = data["find_options"](theme, age, minutes)
            counts = data["recount"](theme, age, minutes)
            assert counts == rows[0][10:12] == (len(rows), 100)
            assert sum(data["timeline"](minutes).values()) == minutes
            cases += 1
print("SQL vs CSV and timeline:", cases, "cases passed")
assert not data["find_options"]("Ceramics' OR TRUE --", 18, 60)
assert len(data["find_options"]("Ceramics", 6, 60)) == 200
assert len(data["find_options"]("Ceramics", 12, 60)) == 300
example = "A 45-minute pottery workshop for teenagers"
expected = ("Ceramics", "Teens (12–17)", 45)
with patch.dict(os.environ, {"OPENROUTER_API_KEY":"mock"}), patch("requests.post") as post:
    response = post.return_value
    response.json.return_value = {"choices":[{"message":{"content":'{"theme":"Ceramics","audience":"Teens (12–17)","minutes":45}'}}]}
    assert data["interpret"](example) == expected
    for reply in ['{}','bad JSON','{"theme":"Ceramics","audience":"Teens (12–17)","minutes":500}']:
        response.json.return_value = {"choices":[{"message":{"content":reply}}]}
        try:
            data["interpret"](example)
        except ValueError:
            continue
        raise AssertionError("Invalid model response accepted")
print("Parameter, age and mocked AI checks passed")
if "--live" in sys.argv:
    assert data["interpret"](example) == expected
    print("Live extraction passed")
