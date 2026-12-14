import importlib.util
from pathlib import Path


def _i18n():
    path = Path(__file__).resolve().parents[1] / "app" / "i18n.py"
    spec = importlib.util.spec_from_file_location("i18n", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_every_text_exists_in_both_languages():
    m = _i18n()
    for table in (m.UI, m.GUIDE, m.TASK_KIND, m.TASK_TEXT):
        for key, texts in table.items():
            assert set(texts) == {"en", "sr"}, key
            assert all(v.strip() for v in texts.values()), key
    for key, (names, _tasks) in m.DATASETS.items():
        assert set(names) == {"en", "sr"}, key


def test_every_dataset_task_has_a_description():
    m = _i18n()
    for source, (_names, tasks) in m.DATASETS.items():
        for kind in tasks:
            assert (source, kind) in m.TASK_TEXT
