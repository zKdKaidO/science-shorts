"""Bộ trộn âm thanh v2 cho cả video: giọng + nhạc + ambience + SFX trên MỘT timeline liền, ducking theo giọng,
khép cuối video, master loudness / true peak, rồi cắt đúng mẫu thành build/am_khung_XX.wav cho join() cũ.

Bật trong video.py (không có AM_THANH -> pipeline dùng luồng âm thanh cũ, không đổi gì):

    AM_THANH = {
        "phien_ban": 2,
        "giong": "ban_B",                      # None = giữ nguyên giọng (chỉ đặt mức)
        "nhac": {"nguon": "tu_tao", "mood": {1: "kham_pha", 4: "bi_an"}},   # None = không nhạc
        "ambience": "khong_gian",              # None = không
        "sfx": {"cue": [...], "chuyen_khung": True},
        "master": {"lufs": -14.0, "tran_db": -2.0},                         # None = không master
        "khep_cuoi_s": 0.6,
        "xuat_stem": False,
    }
Xem docs/api/AUDIO_CONTRACT.md (bàn giao Audio Integration) cho đầy đủ trường.
"""
import json
import hashlib
from pathlib import Path

import numpy as np

from .. import am_thanh as AT
from .. import thu_vien_am as TV
from . import dsp, giong, nen_khong_gian, nhac, sfx
from .moc import BoMoc

SR = dsp.SR
MASTER_MAC_DINH = {"lufs": -14.0, "tran_db": -2.0}
KHOA_HOP_LE = {"phien_ban", "giong", "nhac", "ambience", "sfx", "master", "khep_cuoi_s", "xuat_stem"}


def bat(cfg):
    """video.py có bật hệ âm thanh v2 không."""
    return isinstance(cfg, dict) and cfg.get("phien_ban") == 2


def _silence_take(samples, path, edit):
    """Mute one auditioned interval, in seconds, only on that exact take."""
    start, end, digest = edit
    if hashlib.sha256(Path(path).read_bytes()).hexdigest() != digest:
        raise ValueError("Giọng đã thay đổi, cần nghe lại đoạn sửa")
    a, b = round(start * SR), round(end * SR)
    fade = round(.006 * SR)
    if not 0 <= a < a + 2*fade < b <= len(samples):
        raise ValueError("Khoảng sửa giọng nằm ngoài bản thu hoặc quá ngắn")
    out = samples.copy()
    gain = np.sin(np.linspace(0., np.pi/2, fade)) ** 2
    if samples.ndim == 2:
        gain = gain[:, None]
    out[a:a+fade] *= gain[::-1]
    out[a+fade:b-fade] = 0
    out[b-fade:b] *= gain
    return out


def _splice_repeat(samples, path, edit):
    """Crossfade an auditioned repeated syllable, restoring time in the next pause."""
    if hashlib.sha256(Path(path).read_bytes()).hexdigest() != edit["wav"]:
        raise ValueError("Sai bản thu đã nghe khi nối từ lặp")
    a, b, stop = edit["samples"]
    fade = SR // 50
    if (any(type(t) is not int for t in (a, b, stop))
            or not (0 <= a < a + fade < b < b + 2*fade < stop <= len(samples))
            or b-a > SR//2 or stop-a > 4*SR):
        raise ValueError("Khoảng nối từ lặp không hợp lệ")
    if np.max(np.abs(samples[stop-fade:stop])) > .01:
        raise ValueError("Điểm bù thời gian phải nằm trong khoảng nghỉ")
    out = samples.copy()
    ramp = np.sin(np.linspace(0, np.pi/2, fade)) ** 2
    if samples.ndim == 2:
        ramp = ramp[:, None]
    end = stop - (b-a)
    out[a:end] = samples[b:stop]
    out[a:a+fade] *= ramp
    out[a:a+fade] += samples[a:a+fade] * ramp[::-1]
    out[end-fade:end] *= ramp[::-1]
    out[end:stop] = 0.
    return out


def kiem_cau_hinh(cfg):
    if not bat(cfg):
        raise ValueError("Cần AM_THANH.phien_ban = 2")
    mc = cfg.get("master")
    if mc and not -30 <= mc.get("tran_db", -2) <= 0:
        raise ValueError("Trần master cần nằm trong khoảng -30..0 dBTP")
    la = set(cfg) - KHOA_HOP_LE
    if la:
        raise ValueError("AM_THANH có khoá lạ: {} (hợp lệ: {})".format(sorted(la), sorted(KHOA_HOP_LE)))


def dung_timeline(rows, voices_dir, cfg, video_name, sfx_cu_dict=None, auto_events=None, real_time=None,
                  dung_sfx=True, level=None, lead=0.04, sfx_gain=0.55, fps=60):
    """Toàn bộ âm thanh v2 của video. Trả (mix đã master (n, 2), các lớp, báo cáo)."""
    kiem_cau_hinh(cfg)
    bo = BoMoc(rows, voices_dir, real_time)
    sizes = [r["frames"] * SR // fps for r in rows]            # đúng công thức của pipeline.prepare_audio cũ
    n = int(sum(sizes))
    # 1. giọng đặt ở đầu mỗi khung, đúng như luồng cũ
    voice = np.zeros((n, 2), np.float32)
    off = 0
    edits = []
    cue_path = Path(voices_dir) / "noi_loi.json" if voices_dir is not None else None
    splices = {}
    if cue_path is not None and cue_path.is_file():
        if cue_path.is_symlink() or cue_path.stat().st_size > 16384:
            raise ValueError("Tệp nối lời không hợp lệ")
        splices = json.loads(cue_path.read_text("utf-8"))
        if not isinstance(splices, dict) or set(splices) - {
                str(r["k"]) for r in rows if r.get("voice")}:
            raise ValueError("Tệp nối lời không khớp với các khung có giọng")
    settings = cfg.get("giong")
    declick = isinstance(settings, dict) and settings.get("loc_click", False)
    for r, m in zip(rows, sizes):
        if r.get("voice"):
            v = AT.read_audio(r["voice"])[:m]
            if str(r["k"]) in splices:
                v = _splice_repeat(v, r["voice"], splices[str(r["k"])])
            take = settings.get("khoang_lang", {}).get(r["k"]) if isinstance(settings, dict) else None
            if take is not None:
                v = _silence_take(v, r["voice"], take)
            if declick:
                from tools.khu_click import clean
                v, cuts = clean(v)
                edits.extend(dict(khung=r["k"], tu=a, den=b) for a,b in cuts)
            voice[off:off + len(v)] = v
        off += m
    voice, info_giong = giong.xu_ly(voice, cfg.get("giong", "ban_B"))
    bao_cao = {"phien_ban": 2, "tong_s": round(n / SR, 3), "giong": info_giong, "nguon_moc_loi": bo.nguon_tu,
               "canh_bao": []}
    lop = {"voice": voice}
    if splices:
        bao_cao["noi_loi"] = splices
    if declick:
        bao_cao["loc_click"] = edits
    if isinstance(settings, dict) and settings.get("khoang_lang"):
        bao_cao["khoang_lang"] = {k: edit[:2] for k, edit in settings["khoang_lang"].items()}
    nhac_c = nhac.cau_hinh(cfg.get("nhac")) if dung_sfx else None
    if nhac_c:
        mus, info = nhac.lam_nhac(nhac_c, bo, n, video_name)
        bao_cao["nhac"] = info
        if mus is not None:
            g = dsp.duck_gain(voice, nhac_c["duck_db"], n=n, **nhac_c["duck"]) * nhac.duong_lang(nhac_c, bo, n)
            lop["music"] = mus * g
    amb_c = nen_khong_gian.cau_hinh(cfg.get("ambience")) if dung_sfx else None
    if amb_c:
        amb, info = nen_khong_gian.lam_ambience(amb_c, n)
        bao_cao["ambience"] = info
        lop["amb"] = amb * dsp.duck_gain(voice, amb_c["duck_db"], n=n)
    sfx_c = sfx.cau_hinh(cfg.get("sfx")) if dung_sfx else None
    if sfx_c:
        directory = Path(voices_dir).parent if voices_dir is not None else None
        fx, bang, cb = sfx.dung_track(sfx_c, bo, n, directory=directory)
        if sfx_c["giu_sfx_cu"] or sfx_c["tu_dong"]:
            fx = fx + sfx.sfx_cu(rows, sfx_cu_dict if sfx_c["giu_sfx_cu"] else {},
                                 auto_events if sfx_c["tu_dong"] else {}, n, real_time, level or {}, lead, sfx_gain,
                                 bo.bat_dau)
        fx = fx * dsp.duck_gain(voice, sfx_c["duck_db"], n=n, **sfx_c["duck"])
        lop["sfx"] = fx
        cb += sfx.kiem_lan_loi(bang, fx, voice)
        bao_cao["cue"] = bang
        bao_cao["canh_bao"] += cb
    khep = float(cfg.get("khep_cuoi_s", 0.6))
    cuoi = dsp.fade(n, 0.0, khep) if khep > 0 else 1.0
    mix = sum(lop.values()) * cuoi
    mc = cfg.get("master", MASTER_MAC_DINH)
    if mc:
        mc = dict(MASTER_MAC_DINH, **mc)
        mix, giam = dsp.master(mix, mc["lufs"], mc["tran_db"])
        bao_cao["master"] = dict(mc, limiter_giam_db=round(giam, 2))
    else:
        pk = float(np.abs(mix).max()) if n else 0.0
        if pk > 0.98:                      # như luồng cũ: chỉ chống clip
            mix = mix * (0.98 / pk)
        bao_cao["master"] = None
    lv = dsp.lufs(lop["voice"])
    bao_cao["lop_so_voi_giong_lu"] = {k: (round(dsp.lufs(x) - lv, 1) if np.any(x) else None) for k, x in lop.items()}
    bao_cao["lufs"] = round(dsp.lufs(mix), 2)
    bao_cao["true_peak_dbtp"] = round(dsp.true_peak_db(mix), 2)
    bao_cao["ranh_gioi_mau"] = [int(x) for x in np.cumsum([0] + sizes)]
    return mix.astype(np.float32), lop, bao_cao


def prepare_audio_v2(rows, out, cfg, video_name, voices_dir, sfx_cu_dict, auto_events, real_time,
                     use_sfx=True, level=None, lead=0.04, sfx_gain=0.55, tieu_de=None, fps=60):
    """Thay prepare_audio cũ khi video.py có AM_THANH. Ghi build/am_khung_XX.wav (cắt đúng mẫu từ timeline liền)."""
    out.mkdir(parents=True, exist_ok=True)
    TV.DA_DUNG.clear()
    mix, lop, bc = dung_timeline(rows, voices_dir, cfg, video_name, sfx_cu_dict, auto_events, real_time,
                                 use_sfx, level, lead, sfx_gain, fps)
    if not np.isfinite(mix).all() or np.max(np.abs(mix)) > 1:
        raise ValueError("Bản trộn có mẫu ngoài miền PCM, kiểm tra master và mức từng lớp")
    rg = bc["ranh_gioi_mau"]
    for r, a, b in zip(rows, rg, rg[1:]):
        path = out / "am_khung_{:02d}.wav".format(r["k"])
        AT.write_wav(path, mix[a:b])
        r["audio"] = path
    if cfg.get("xuat_stem"):
        for k, x in lop.items():
            AT.write_wav(out / "stem_{}.wav".format(k), np.clip(x, -1, 1))
    (out / "am_thanh_v2.json").write_text(json.dumps(bc, ensure_ascii=False, indent=1), encoding="utf-8")
    print("Âm thanh v2: {} LUFS, đỉnh thật {} dBTP, {} cue SFX{}".format(
        bc["lufs"], bc["true_peak_dbtp"], len(bc.get("cue", [])),
        "" if not bc["canh_bao"] else " — {} cảnh báo (xem build/am_thanh_v2.json)".format(len(bc["canh_bao"]))),
        flush=True)
    for c in bc["canh_bao"]:
        print("  ! " + c, flush=True)
    if TV.DA_DUNG and tieu_de is not None:
        them = TV.them_ghi_nguon(tieu_de)
        if them:
            print("Đã thêm {} dòng ghi nguồn âm thanh vào title.txt".format(len(them)), flush=True)
        yt = TV.chi_youtube()
        if yt:
            print("CHÚ Ý: {} file chỉ được dùng trên YouTube: {}. Không đăng bản này lên TikTok/Reels."
                  .format(len(yt), ", ".join(yt)), flush=True)
    return bc
