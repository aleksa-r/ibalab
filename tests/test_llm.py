from ibalab.llm import build_prompt, to_formula, validate


def test_prompt_has_no_data(toy_frame):
    system, user = build_prompt(toy_frame, "regression", "y", toy_frame.groups)
    assert "0." not in user  # no values are sent
    assert "first" in user and "a2" in user


def test_validate_and_convert(toy_frame):
    answer = {
        "first": {
            "literals": [{"variable": "a", "state": "high"}, {"variable": "b", "state": "not_high"}],
            "rationale": "x",
        },
        "second": {"literals": [], "rationale": "y"},
    }
    assert validate(answer, toy_frame.groups, 2) == []
    assert to_formula(answer) == {"first": {"asserted": ["a"], "negated": ["b"]}}
    bad = {
        "first": {"literals": [{"variable": "c", "state": "high"}], "rationale": ""},
        "second": {"literals": [], "rationale": ""},
    }
    assert validate(bad, toy_frame.groups, 2)
