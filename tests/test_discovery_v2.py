"""RSS lưu tạm, chấm bằng dữ liệu giả. Không gọi mạng hay tài khoản AI."""
from datetime import date
import json
import subprocess

import pytest

from tools import discovery as d, ranking as r, thu_thap as collect


def article(title, i=0, feed="VnExpress Khoa học"):
    return dict(tieu_de=title, link=f"https://example.org/news/{i}", nguon=feed,
                ngay="2026-12-17", tom_tat="")


@pytest.mark.parametrize("title,keep", [
    ("7 tuyến cao tốc kết nối sân bay Gia Bình", False),
    ("Nghiên cứu điều chỉnh trợ cấp người có công", False),
    ("Đà Nẵng sẽ mở rộng đường ven biển nối Hội An lên 6 làn xe", False),
    ("Sức mua ôtô sụt giảm cận Tết", False),
    ("Cơ chế 'cải lão hoàn đồng' của sứa bất tử", True),
    ("SpaceX sẽ thử lại việc thu hồi cả hai tầng tên lửa Starship", True),
    ("Bí mật dưới lớp băng vĩnh cửu", True)])
def test_filter(title, keep):
    assert bool(d.shortlist([article(title)])) is keep


def test_category_event_and_tracking():
    first = article("NASA’s Hubble catches an exploding star")
    other = article("NASA's Hubble catches an exploding star!", 4, "Phys.org")
    tracked = article("An entirely different headline")
    tracked["link"] += "?utm_source=rss#test"
    noise = article("AI nghiên cứu xe điện công nghệ mới", 2, "VnExpress Xe")
    assert len(d.shortlist([first, tracked, other, noise])) == 1
    assert not d.shortlist([article("Sóng biển", 1, "Google Trends VN")])
    assert d.canonical("javascript:alert(0)") == ""


def test_fallback(tmp_path):
    old = dict(article("Kiến thức nền"), ngay="2026-12-04")
    (tmp_path / "tin_2026-12-04.jsonl").write_text(json.dumps(old))
    assert d.candidates("2026-12-17", tmp_path)[1]
    assert not d.candidates("2026-12-18", tmp_path)[1]


def idea(i=0, scores=None):
    result = dict.fromkeys(r.TEXT, "Phản xạ ánh sáng")
    result.update(dict.fromkeys(r.GATES, True))
    result.update(id=i, title=f"Tiêu đề {i}", phenomenon=f"Hiện tượng {i}", mechanism=f"Góc {i}",
                  basis=["cơ chế", "câu hỏi", "nguồn", "cảnh", "mạch kể", "góc mới"],
                  scenes=["Trái Đất", "Tia sáng"], scores=scores or [24, 16, 15, 10, 7, 3],
                  source=f"https://science.nasa.gov/research/{i}")
    return result


def rank(ideas, past=None):
    reviews = [dict(id=i, scores=x["scores"], reason="đã đối chiếu") for i, x in enumerate(ideas)]
    return r.select(dict(ideas=ideas, reviews=reviews), [article("Tin gốc", i) for i in range(len(ideas))], past or {})


@pytest.mark.parametrize("gate", r.GATES)
def test_gates_override_scores(gate):
    x = idea(scores=list(r.WEIGHTS))
    x[gate] = False
    assert not rank([x])


def test_score_bounds_and_limit():
    assert rank([idea()])[0]["total"] == 75
    assert not rank([idea(scores=[24, 16, 15, 10, 7, 2])])
    assert not rank([idea(scores=[23, 20, 20, 15, 10, 5])])
    with pytest.raises(ValueError):
        rank([idea(scores=[31, 20, 20, 15, 10, 5])])
    chosen = rank([idea(i, [24+i, 16, 15, 10, 7, 3]) for i in range(5)])
    assert [x["total"] for x in chosen] == [79, 78, 77]


def test_cleaned_topic_and_missing_source():
    past = {"video_old": dict(status="cleaned", title="Sạc qua đêm", angle="Pin và thoát nhiệt dây chuyền")}
    assert not rank([dict(idea(), mechanism="Thermal runaway in a lithium battery")], past)
    assert not rank([dict(idea(), source="https://phys.org/news/only")])
    assert not rank([dict(idea(), source="")])
    assert not rank([dict(idea(), title="Tin gốc")])
    assert len(rank([idea(), dict(idea(1), phenomenon="Hiện tượng 0")])) == 1


def test_rss_does_not_invent_date(monkeypatch):
    feed = b"<rss><channel><item><title>Clouds</title><link>https://example.org/x</link></item></channel></rss>"
    monkeypatch.setattr(collect, "tai", lambda *a, **k: feed)
    source = dict(ten="Phys.org", vung="world", nhom="Khoa học", url="https://example.org")
    batch, errors, n = collect.collect(date.today(), [source, source], {})
    assert len(batch) == 1 and not errors and n == 2 and not batch[0]["ngay"]


def test_no_web_no_ranking(monkeypatch):
    monkeypatch.setattr(r, "executable", lambda: "codex")
    def run(cmd, **kwargs):
        assert "OPENAI_API_KEY" not in kwargs["env"]
        if "login" in cmd:
            return subprocess.CompletedProcess(cmd, 0, "", "Logged in using ChatGPT")
        assert "--ephemeral" in cmd and "read-only" in cmd
        return subprocess.CompletedProcess(cmd, 0, "{}", "")
    monkeypatch.setattr(subprocess, "run", run)
    with pytest.raises(RuntimeError, match="web"):
        r.codex("prompt")


def test_daily_failure_waits_and_preserves_data(tmp_path, monkeypatch):
    monkeypatch.setattr(collect, "OUT", tmp_path)
    monkeypatch.setattr(collect, "cho_mang", lambda *a: True)
    monkeypatch.setattr(collect, "collect", lambda *a: ([article("Kính")], [], 1))
    monkeypatch.setattr(collect, "sys", type("System", (), {"stdout": type("Out", (), {"reconfigure": lambda **k: None})}))
    calls = []
    def unavailable(day):
        calls.append(day)
        raise RuntimeError("chưa có phiên")
    monkeypatch.setattr(collect, "publish", unavailable)
    for _ in range(2):
        assert collect.main(["--neu-chua-chay"]) == 0
    assert len(calls) == 1
    assert (tmp_path / f"tin_{calls[0]}.jsonl").exists()
    assert "Chờ chấm" in (tmp_path / "nhat_ky.txt").read_text("utf-8")


def test_brief_uses_only_compact_editorial_data():
    row = dict(angle="Tĩnh điện", title="Ignored title", private="PRIVATE", status="cleaned")
    past = {"a": row, "b": dict(row), "c": dict(row, angle="", title="Thị sai")}
    prompt = r.brief("2026-12-17", [dict(article("Kính"), raw_html="PRIVATE")], past)
    data = json.loads(prompt.splitlines()[-1])
    assert data["history"] == ["Tĩnh điện", "Thị sai"]
    assert set(data["candidates"][0]) == {"id", "title", "summary", "date", "url"}
    assert "PRIVATE" not in prompt and "Ignored title" not in prompt
    assert "95–100" in prompt and "85–94" in prompt and "75–84" in prompt


def test_criterion_evidence_and_no_forced_curve():
    with pytest.raises(ValueError, match="căn cứ"):
        rank([dict(idea(), basis=[""] * 6)])
    best = rank([idea(i, list(r.WEIGHTS)) for i in range(3)])
    assert [x["total"] for x in best] == [100, 100, 100]
    page = r.render("2026-12-17", 10, 3, best)
    assert page.count("30/30 — cơ chế") == 3
    assert page.count("5/5 — góc mới") == 3


@pytest.mark.parametrize("issue", ["unavailable", "quota", "failed", "timeout", "invalid"])
def test_one_attempt_on_failure(issue, monkeypatch, tmp_path):
    calls = []
    def run(cmd, **kwargs):
        if "login" in cmd:
            return subprocess.CompletedProcess(cmd, 0, "", "Logged in using ChatGPT")
        calls.append(cmd)
        if issue == "timeout":
            raise subprocess.TimeoutExpired(cmd, 480)
        if issue == "invalid":
            return subprocess.CompletedProcess(cmd, 0, "{", "")
        return subprocess.CompletedProcess(cmd, 1, "", "usage_limit_reached" if issue == "quota" else "failed")

    monkeypatch.setattr(r, "executable", lambda: None if issue == "unavailable" else "codex")
    monkeypatch.setattr(subprocess, "run", run)
    monkeypatch.setattr(r, "ROOT", tmp_path)
    monkeypatch.setattr(r, "history", lambda root: {"id": {"angle": "Một góc", "title": ""}})
    monkeypatch.setattr(r, "candidates", lambda day: (1, [article("Kính")]))
    news = tmp_path / "data/news"
    news.mkdir(parents=True)
    raw = news / "tin_2026-12-17.jsonl"
    raw.write_text("{}")
    with pytest.raises((RuntimeError, subprocess.TimeoutExpired, ValueError)) as err:
        r.publish("2026-12-17")
    if issue == "quota":
        assert "giới hạn" in str(err.value)
    assert len(calls) == int(issue != "unavailable")
    assert raw.read_text() == "{}"
    assert not list((tmp_path / "data/proposals").iterdir())


@pytest.mark.parametrize("empty", [True, False])
def test_existing_result_and_concurrent_run(empty, monkeypatch, tmp_path):
    day = "2026-12-17"
    monkeypatch.setattr(r, "ROOT", tmp_path)
    monkeypatch.setattr(r, "history", lambda root: {"id": {"angle": "Thị sai", "title": ""}})
    monkeypatch.setattr(r, "candidates", lambda day: (1, [article("Kính")]))
    news = tmp_path / "data/news"
    news.mkdir(parents=True)
    (news / f"tin_{day}.jsonl").write_text("{}")
    calls = []
    def simulate(prompt):
        assert not calls
        calls.append(prompt)
        assert "Đang chấm" in r.publish(day)
        return {"reviews": [dict(id=0, scores=idea()["scores"], reason="ok")],
                "ideas": [] if empty else [idea()]}, {}
    monkeypatch.setattr(r, "codex", simulate)
    r.publish(day)
    result = tmp_path / f"data/proposals/de_xuat_chu_de_{day}.md"
    content = result.read_bytes()
    assert "Đã có" in r.publish(day)
    assert len(calls) == 1 and result.read_bytes() == content
