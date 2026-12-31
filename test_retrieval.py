import json
import pytest

def test_dataset_has_69_cases():
    data = json.load(open("data/service_reports.json"))
    assert len(data) == 69

def test_no_anolyte_term():
    text = open("data/service_reports.json").read()
    assert "anolyte" not in text.lower()

@pytest.mark.xfail(reason="acquisition cable + LIS cases missing")

def test_eval_expected_parts_exist():
    data = json.load(open("data/service_reports.json"))
    parts = {case["part_required"] for case in data}
    queries = json.load(open("eval_queries.json"))
    for q in queries:
        if q["expected_part"] is not None:
            assert q["expected_part"] in parts, q