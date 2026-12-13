from ibalab.experiments import expand


def test_expand_variants_and_seeds():
    spec = {
        "name": "E",
        "base": {"iba": {"search": "none"}},
        "datasets": [{"id": "occ", "data": {"source": "occupancy"}, "task": {"kind": "binary"}}],
        "variants": {"corr": {"iba.init": "correlation"}, "rand": {"iba.init": "random"}},
        "seeds": {"rand": [0, 1, 2]},
    }
    out = dict(expand(spec))
    assert set(out) == {"occ/corr", "occ/rand_s0", "occ/rand_s1", "occ/rand_s2"}
    assert out["occ/rand_s2"].iba.seed == 2 and out["occ/corr"].iba.search == "none"


def test_grid_variant_names_with_dots_get_their_own_files(tmp_path, toy_frame, monkeypatch):
    import json

    import ibalab.experiments as ex

    spec = {
        "name": "G",
        "datasets": [{"id": "toy", "data": {"source": "toy"}, "task": {"kind": "regression"}}],
        "grid": {
            "a": {"x1": {"iba.max_literals": 1}, "x2": {"iba.max_literals": 2}},
            "b": {"raw": {"transforms.default": ["raw"]}},
        },
    }
    ids = [sid for sid, _ in ex.expand(spec)]
    assert ids == ["toy/x1.raw", "toy/x2.raw"]
    monkeypatch.setattr("ibalab.pipeline.load", lambda *a, **k: toy_frame)
    p = tmp_path / "spec.yaml"
    import yaml

    p.write_text(yaml.safe_dump(spec))
    assert ex.run(p, jobs=1, root=tmp_path / "res") == 0
    files = sorted(x.name for x in (tmp_path / "res" / "G" / "development" / "toy").glob("*.json"))
    assert files == ["x1.raw.json", "x2.raw.json"]
    assert (
        json.loads((tmp_path / "res" / "G" / "development" / "toy" / "x2.raw.json").read_text())["id"] == "toy/x2.raw"
    )
