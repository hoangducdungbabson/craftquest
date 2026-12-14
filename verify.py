"""Run with uv run python verify.py. Add --live to test the class key."""
import os
import sys
from unittest.mock import patch
from app import app

outputs, data = app.run()
print("Default:", data["status"], data["counts"])
assert data["counts"] == data["sql_counts"] == (200, 100)
assert data["pdf_bytes"].startswith(b"%PDF")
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
    assert data["interpret"](example)[:3] == expected
    for reply in ['{}','bad JSON','{"theme":"Ceramics","audience":"Teens (12–17)","minutes":500}']:
        response.json.return_value = {"choices":[{"message":{"content":reply}}]}
        try:
            data["interpret"](example)
        except ValueError:
            continue
        raise AssertionError("Invalid model response accepted")
print("Parameter, age and mocked AI checks passed")

from decimal import Decimal
import studio
rates = data["prices"].copy()
tests = 0
for size in [1,3,4,5,6,7,30,35,500]:
    cost_data = data["cost_rows"](size, rates)
    assert len(cost_data)==21
    seen = set()
    for name, item, unit, units, share, price, qty, subtotal in cost_data:
        seen.add(name)
        assert subtotal == studio.total_for(data["recipes"][name],size,0)
        assert qty == ((size+share-1)//share)*units
    assert len(seen)==9
    tests += len(seen)
woven = data["recipes"]["Weave a paper sample"]
assert studio.total_for(woven,35,0)==Decimal("56.00")
assert studio.capacity(woven,56,0)==35
assert studio.capacity(woven,0,0)==0
assert studio.capacity(woven,10000,0)==500
rates[7]=Decimal("2.50")
for row in data["cost_rows"](35,rates):
    if row[0]=="Weave a paper sample":
        assert row[-1]==Decimal("60.50")
assert studio.rank_choices({"A":(40,0,20),"B":(20,2,45)}, "Beginner", 25)==["B","A"]
print(tests,"activity costs passed, including shared units. Price edit and affordability passed.")
with patch.dict(os.environ, {"OPENROUTER_API_KEY":"mock"}), patch("requests.post") as post:
    post.return_value.json.return_value={"choices":[{"message":{"content":'{"theme":"Textiles","audience":"Children (6–11)","minutes":60,"participants":35,"budget":200,"level":"Beginner","age_min":8,"age_max":10,"location":"Asia"}'}}]}
    check=data["interpret"]("Weaving")
    assert check[3]["budget"]==200 and check[3]["participants"]==35
if "--live" in sys.argv:
    print("Testing the class model")
    assert data["interpret"](example)[:3] == expected
    live = data["interpret"]("60 minutes of weaving for 35 children ages 8 to 10, beginner level, USD 200 budget, focus Asia")
    print("Live menu choices",live[:3])
    assert live[:3]==("Textiles","Children (6–11)",60)
    for field, expected_value in [("participants",35),("budget",200),("level","Beginner"),("location","Asia"),("age_min",8),("age_max",10)]:
        if live[3].get(field)!=expected_value:
            raise ValueError("Check the extracted "+field)
    print("Live extraction passed")
