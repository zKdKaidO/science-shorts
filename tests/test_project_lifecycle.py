"""Chỉ dùng repo tạm của pytest, không thao tác với dữ liệu production."""
from datetime import date, timedelta
import os

import pytest

import create_project
from tools import project_lifecycle as life

TODAY = date(2026, 12, 17)
NAME = "video_sample"
START = TODAY - timedelta(days=90)


def sample(root, name=NAME):
    path = root / "projects" / name
    path.mkdir(parents=True)
    (path / "video.py").write_bytes(b"# sample")
    life.update(root, name, status="in_progress", topic="Pin xe", new=True, today=START)
    return path


def finish(root, name=NAME, days=7, **kwargs):
    return life.update(root, name, status="completed", confirm=True,
                       today=TODAY - timedelta(days=days), **kwargs)


def check(root, activity=()):
    [(key, reason, size)] = life.report(root, TODAY, activity)
    return reason, size


@pytest.mark.parametrize("days,ready", [(6, False), (7, True), (35, True)])
def test_seven_days(tmp_path, days, ready):
    folder = sample(tmp_path)
    finish(tmp_path, days=days)
    path = tmp_path / "data/history.csv"
    before = path.read_bytes()
    os.utime(folder / "video.py", (1, 1))
    reason, size = check(tmp_path)
    assert (not reason) == ready
    assert size == (8 if ready else 0)
    assert before == path.read_bytes() and (folder / "video.py").exists()


@pytest.mark.parametrize("state", ["in_progress", "pending_review", "unknown", "unexpected"])
def test_old_or_unknown(tmp_path, state):
    sample(tmp_path)
    row = finish(tmp_path)
    row["status"] = state
    assert life.blocked(row, TODAY)


def test_no_implicit_approval(tmp_path):
    sample(tmp_path)
    row = life.update(tmp_path, NAME, status="published", today=START,
                      youtube_url="https://youtu.be/example")
    assert check(tmp_path)[0]
    row = life.update(tmp_path, NAME, confirm=True, today=TODAY)
    assert check(tmp_path)[0]
    assert not life.blocked(row, TODAY + timedelta(days=7))
    for key in ("created_on", "confirmed_on", "completed_on", "protected"):
        assert life.blocked(dict(row, **{key: ""}), TODAY + timedelta(days=7))
    life.update(tmp_path, NAME, status="pending_review", today=TODAY)
    assert not life.history(tmp_path)[NAME]["confirmed_on"]


def test_protect(tmp_path):
    sample(tmp_path)
    finish(tmp_path, protect=True)
    assert check(tmp_path)[0]
    life.update(tmp_path, NAME, protect=False, today=TODAY)
    assert not check(tmp_path)[0]


@pytest.mark.parametrize("name", ["video_kinh_roman_v2", "video_demo", "video_template"])
def test_permanent(tmp_path, name):
    sample(tmp_path, name)
    finish(tmp_path, name)
    with pytest.raises(ValueError):
        life.update(tmp_path, name, protect=False, today=TODAY)
    assert check(tmp_path)[0]
    for technical in ("template", "demo", "doodle_demo"):
        (tmp_path / "projects" / technical).mkdir()
    assert len(list(life.report(tmp_path, TODAY, ()))) == 1


def test_history_survives_without_source(tmp_path, monkeypatch):
    folder = sample(tmp_path)
    finish(tmp_path)
    with pytest.raises(ValueError):
        life.update(tmp_path, NAME, status="cleaned", today=TODAY)
    folder.rename(tmp_path / "outside")
    assert check(tmp_path)[0]
    life.update(tmp_path, NAME, status="cleaned", today=TODAY)
    row = life.history(tmp_path)[NAME]
    assert row["angle"] == "Pin xe" and row["status"] == "cleaned" and row["completed_on"]
    monkeypatch.setattr(create_project, "ROOT", tmp_path)
    with pytest.raises(FileExistsError):
        create_project.create("sample")


def test_process_and_queue(tmp_path):
    folder = sample(tmp_path)
    finish(tmp_path)
    assert check(tmp_path, ["python render.py " + NAME])[0]
    assert check(tmp_path, [str(folder / "video.py")])[0]
    assert not check(tmp_path, [NAME + "_v2"])[0]
    queue = tmp_path / "data/requests/cho"
    queue.mkdir(parents=True)
    (queue / "job.json").write_text('{"ten":"video_sample"}')
    assert "job.json" in check(tmp_path)[0]


def test_dependency_and_failed_inspection(tmp_path, monkeypatch):
    sample(tmp_path)
    finish(tmp_path)
    src = tmp_path / "core.py"
    src.write_text("from projects.video_sample import video")
    assert "core.py" in check(tmp_path)[0]
    src.write_text("from projects.video_sample_v2 import video")
    def locked(path):
        raise PermissionError("busy")
    monkeypatch.setattr(life, "inspect_file", locked)
    assert check(tmp_path)[0] and check(tmp_path)[1] == 0


def test_create_and_preserve_csv(tmp_path, monkeypatch):
    monkeypatch.setattr(create_project, "ROOT", tmp_path)
    template = tmp_path / "projects/template"
    template.mkdir(parents=True)
    (template / "video.py").write_bytes(b"# example")
    sample(tmp_path)
    path = tmp_path / "data/history.csv"
    path.write_text("project_id,status,angle,custom\nvideo_sample,unknown,Topic,extra\n")
    create_project.create("next")
    rows = life.history(tmp_path)
    assert rows[NAME]["custom"] == "extra"
    assert rows["video_next"]["status"] == "in_progress"
    assert rows["video_next"]["created_on"] == date.today().isoformat()
    assert rows["video_next"]["angle"] == "next"


def test_missing_metadata_and_invalid_id(tmp_path):
    (tmp_path / "projects" / NAME).mkdir(parents=True)
    assert check(tmp_path)[0]
    assert not (tmp_path / "data").exists()
    with pytest.raises(ValueError):
        life.update(tmp_path, "../video_test", status="completed", confirm=True)


def test_script_waiting_even_if_ledger_says_done(tmp_path):
    folder = sample(tmp_path)
    finish(tmp_path)
    (folder / "script.txt").write_text("# Chủ đề (chờ duyệt)", encoding="utf-8")
    assert "chờ duyệt" in check(tmp_path)[0]


def test_closed_on_inspection_error(tmp_path, monkeypatch):
    sample(tmp_path)
    finish(tmp_path)
    def failed():
        raise OSError("no access")
    monkeypatch.setattr(life, "processes", failed)
    [(name, reason, size)] = life.report(tmp_path, TODAY)
    assert reason and not size


def test_linked_source(tmp_path):
    folder = sample(tmp_path)
    finish(tmp_path)
    os.link(folder / "video.py", tmp_path / "shared.py")
    assert "liên kết" in check(tmp_path)[0]


def test_unconfirmed_completion_and_bad_dates(tmp_path):
    sample(tmp_path)
    old = life.update(tmp_path, NAME, status="completed", today=START)
    assert not old["confirmed_on"] and check(tmp_path)[0]
    with pytest.raises(ValueError):
        life.update(tmp_path, NAME, completed_on="2099-01-01", today=TODAY, confirm=True)
    assert life.history(tmp_path)[NAME] == old
