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
