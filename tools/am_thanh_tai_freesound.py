"""Tải SFX CC0 từ Freesound (APIv2, OAuth2) vào audio/library/_nhap/freesound/<nhóm>/.

Khoá lấy từ biến môi trường hoặc file .env ở gốc project (đã nằm trong .gitignore), KHÔNG ghi trong code:
    FREESOUND_CLIENT_ID=...        FREESOUND_API_KEY=...   (API key = client secret)
Lần đầu (người dùng tự chạy, tự dán mã):
    python tools/am_thanh_tai_freesound.py --dang-nhap
Tải (40 ứng viên mỗi nhóm, giữ 15; 12 nhóm ≈ 180 âm):
    python tools/am_thanh_tai_freesound.py [--ung-vien 40] [--moi-nhom 15] [--nhom chuyen_canh,nhan_manh] [--thu]
Rồi nhập vào thư viện: python tools/am_thanh_nhap.py

Chỉ lọc license:"Creative Commons 0", >= 8 lượt chấm, độ dài theo nhóm (tv.DO_DAI_MAX); xếp hạng
log(1 + lượt tải) x điểm trung bình; loại giọng nói, meme/thương hiệu, súng thật, âm khó chịu (tv.ly_do_loai);
một âm chỉ thuộc một nhóm. Giới hạn API Freesound
(60 lần/phút, 2000 lần/ngày): script nghỉ >= 1,1 s giữa hai lần gọi và lùi lại khi gặp HTTP 429.
"""
import argparse
import base64
import datetime as dt
import hashlib
import json
import math
import os
import re
import secrets
import sys
import time
from pathlib import Path
from urllib.parse import parse_qs, urlencode, urlparse

import requests

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC))
from audio import thu_vien_am as tv  # noqa: E402

API = "https://freesound.org/apiv2"
ENV = GOC / ".env"
SOAT = tv.GOC / "freesound_chon.json"      # danh sách người dùng soát: bỏ / chuyển nhóm
RA = tv.GOC / "_nhap" / "freesound"
CC0 = "publicdomain/zero"
_lan_cuoi = [0.0]


def doc_env():
    d = {}
    if ENV.exists():
        for dong in ENV.read_text(encoding="utf-8").splitlines():
            if "=" in dong and not dong.lstrip().startswith("#"):
                k, v = dong.split("=", 1)
                d[k.strip()] = v.strip().strip('"')
    d.update({k: v for k, v in os.environ.items() if k.startswith("FREESOUND_")})
    return d


def ghi_env(cap_nhat):
    """Ghi/thay khoá trong .env (giữ nguyên các dòng khác). Không in giá trị ra màn hình."""
    dong = ENV.read_text(encoding="utf-8").splitlines() if ENV.exists() else []
    con = dict(cap_nhat)
    ra = []
    for d in dong:
        k = d.split("=", 1)[0].strip()
        ra.append("{}={}".format(k, con.pop(k)) if k in con else d)
    ra += ["{}={}".format(k, v) for k, v in con.items()]
    ENV.write_text("\n".join(ra) + "\n", encoding="utf-8")


def goi(method, url, env, oauth=False, **kw):
    """Gọi API, tôn trọng giới hạn tần suất; tự làm mới access token khi hết hạn."""
    for lan in range(6):
        cho = 1.1 - (time.time() - _lan_cuoi[0])
        if cho > 0:
            time.sleep(cho)
        _lan_cuoi[0] = time.time()
        if oauth and float(env.get("FREESOUND_TOKEN_HET_HAN") or 0) - time.time() < 120:
            lam_moi(env)                                  # access token sắp hết hạn: làm mới trước
        h = {"Authorization": "Bearer " + env["FREESOUND_ACCESS_TOKEN"]} if oauth else {"Authorization": "Token " + env["FREESOUND_API_KEY"]}
        r = requests.request(method, url, headers=h, timeout=60, **kw)
        if r.status_code == 429:
            time.sleep(min(60, 5 * 2 ** lan)); continue
        if r.status_code == 401 and oauth and env.get("FREESOUND_REFRESH_TOKEN"):
            lam_moi(env); continue
        r.raise_for_status()
        return r
    raise RuntimeError("Freesound từ chối liên tục (HTTP 429): thử lại sau.")


def lay_token(env, **du_lieu):
    """Đổi mã / refresh token lấy token mới; lưu access, refresh token và hạn dùng vào .env (ngoài git)."""
    r = requests.post(API + "/oauth2/access_token/", timeout=60, data=dict(
        client_id=env["FREESOUND_CLIENT_ID"], client_secret=env["FREESOUND_API_KEY"], **du_lieu))
    if r.status_code != 200:
        try:                                              # chỉ in mã lỗi của máy chủ, không in khoá hay token
            loi = r.json()
            loi = "{} {}".format(loi.get("error", ""), loi.get("error_description", "")).strip()
        except ValueError:
            loi = ""
        goi_y = ("refresh token hết hạn hoặc bị thu hồi: chạy lại --dang-nhap" if du_lieu.get("grant_type") == "refresh_token"
                 else "mã đã hết hạn / đã dùng, hoặc CLIENT_ID / API_KEY sai: chạy lại --dang-nhap và dán mã ngay")
        raise SystemExit("Không lấy được token (HTTP {}{}). {}.".format(r.status_code, ": " + loi if loi else "", goi_y))
    t = r.json()
    het_han = str(int(time.time() + int(t.get("expires_in", 86400))))
    env.update(FREESOUND_ACCESS_TOKEN=t["access_token"], FREESOUND_REFRESH_TOKEN=t.get("refresh_token", env.get("FREESOUND_REFRESH_TOKEN", "")),
               FREESOUND_TOKEN_HET_HAN=het_han)
    ghi_env({k: env[k] for k in ("FREESOUND_ACCESS_TOKEN", "FREESOUND_REFRESH_TOKEN", "FREESOUND_TOKEN_HET_HAN")})


def lam_moi(env):
    if not env.get("FREESOUND_REFRESH_TOKEN"):
        raise SystemExit("Chưa có refresh token: chạy --dang-nhap.")
    lay_token(env, grant_type="refresh_token", refresh_token=env["FREESOUND_REFRESH_TOKEN"])


def pkce():
    """(code_verifier, code_challenge) theo RFC 7636, phương thức S256."""
    verifier = secrets.token_urlsafe(64)[:96]                       # 96 ký tự trong [A-Za-z0-9-_], đúng khoảng 43-128
    challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode("ascii")).digest()).decode("ascii").rstrip("=")
    return verifier, challenge


def lay_ma(dan, state):
    """Nhận mã trần hoặc nguyên địa chỉ có ?code=...; kiểm state nếu địa chỉ có kèm."""
    dan = dan.strip().strip('"')
    if "code=" in dan or dan.startswith("http"):
        q = parse_qs(urlparse(dan).query or dan.split("?", 1)[-1])
        if q.get("error"):
            raise SystemExit("Freesound báo lỗi: {} {}".format(q["error"][0], q.get("error_description", [""])[0]))
        if q.get("state") and q["state"][0] != state:
            raise SystemExit("Tham số state không khớp: địa chỉ này không thuộc lượt đăng nhập vừa tạo. Chạy lại --dang-nhap.")
        dan = q.get("code", [""])[0]
    return dan


def dang_nhap(env):
    verifier, challenge = pkce()
    state = secrets.token_urlsafe(16)
    url = API + "/oauth2/authorize/?" + urlencode(dict(client_id=env["FREESOUND_CLIENT_ID"], response_type="code", state=state,
                                                       code_challenge=challenge, code_challenge_method="S256"))
    print("1) Mở đường dẫn sau trong trình duyệt (đăng nhập Freesound nếu được hỏi):\n\n   {}\n".format(url))
    print("2) Bấm nút Authorize.")
    print("3) Trang hiện ra một ô chứa mã: chép mã đó. Nếu không thấy ô, chép phần sau 'code=' trên thanh địa chỉ")
    print("   (hoặc dán nguyên cả địa chỉ, script tự tách mã).")
    print("4) Dán NGAY vào dưới đây rồi Enter: mã chỉ dùng được một lần và hết hạn sau vài phút.")
    print("   Cửa sổ này phải để mở trong lúc làm, vì mỗi lần chạy --dang-nhap sinh một khoá PKCE mới.\n")
    ma = lay_ma(input("Mã: "), state)
    if not ma:
        raise SystemExit("Không thấy mã. Chạy lại --dang-nhap.")
    lay_token(env, grant_type="authorization_code", code=ma, code_verifier=verifier)
    print("\nXong: đã lưu access token, refresh token và hạn dùng vào .env (không in ra màn hình).")
    print("Token tự làm mới khi sắp hết hạn. Bước tiếp: python tools/am_thanh_tai_freesound.py --thu")


def diem(s):
    """Âm phổ biến trước: log(1 + lượt tải) x điểm chấm trung bình."""
    return math.log1p(s.get("num_downloads") or 0) * (s.get("avg_rating") or 0)


def tim(env, nhom, can, da_co):
    """Tối đa `can` ứng viên CC0 cho một nhóm: lượt tải cao, >= 8 lượt chấm, đúng độ dài nhóm, qua bộ lọc loại."""
    ung, loai = {}, []
    tu_khoa = tv.NHOM_SFX[nhom]
    moi_tu = max(15, math.ceil(2 * can / len(tu_khoa)))
    for tu in tu_khoa:
        r = goi("GET", API + "/search/text/", env, params=dict(
            query=tu, sort="downloads_desc", page_size=min(150, moi_tu),
            filter='license:"Creative Commons 0" duration:[0.1 TO {}] num_ratings:[8 TO *]'.format(tv.DO_DAI_MAX[nhom]),
            fields="id,name,license,username,url,duration,tags,avg_rating,num_ratings,num_downloads,type,description"))
        for s in r.json().get("results", []):
            if s["id"] in da_co or s["id"] in ung or CC0 not in s["license"]:
                continue
            ly_do = tv.ly_do_loai(" ".join([s["name"]] + s.get("tags", [])), nhom)
            if ly_do:
                loai.append((s, ly_do)); continue
            if not lien_quan(s, nhom):
                loai.append((s, "không chứa từ khoá nào của nhóm trong tên/nhãn")); continue
            ung[s["id"]] = dict(s, _tu=tu, _diem=diem(s))
    return xen_ke(list(ung.values()), can), loai


def xen_ke(ds, n):
    """Lấy n âm điểm cao nhất nhưng lần lượt qua từng từ khoá, để một từ khoá nhiều lượt tải không chiếm cả nhóm."""
    theo_tu = {}
    for s in sorted(ds, key=lambda s: -s["_diem"]):
        theo_tu.setdefault(s["_tu"], []).append(s)
    ra, vong = [], 0
    while len(ra) < n and any(len(v) > vong for v in theo_tu.values()):
        lop = sorted((v[vong] for v in theo_tu.values() if len(v) > vong), key=lambda s: -s["_diem"])
        ra += lop[: n - len(ra)]
        vong += 1
    return ra


def lien_quan(s, nhom):
    """Tên hoặc nhãn chứa ít nhất một chữ (>= 3 ký tự) của từ khoá nhóm: chặn kết quả lạc đề."""
    chu = " ".join([s["name"]] + s.get("tags", [])).lower().replace("-", " ").replace("_", " ")
    tu = {w for k in tv.NHOM_SFX[nhom] for w in k.replace("-", " ").split() if len(w) >= 3} - {"fast", "dark", "news"}
    return any(re.search(r"(?<![a-z])" + re.escape(w), chu) for w in tu)


def khop(s, nhom):
    """Số từ khoá của nhóm có trong tên / nhãn: dùng để giao âm trùng cho đúng một nhóm."""
    chu = " ".join([s["name"]] + s.get("tags", [])).lower().replace("-", " ")
    return sum(tu in chu for tu in tv.NHOM_SFX[nhom])


def chia_nhom(ung):
    """Một âm chỉ thuộc một nhóm: nhóm có nhiều từ khoá khớp nhất, hoà thì nhóm xếp nó hạng cao hơn."""
    hang = {}
    for nhom, ds in ung.items():
        for i, s in enumerate(ds):
            hang.setdefault(s["id"], []).append((khop(s, nhom), -i, nhom))
    chu = {sid: max(v)[2] for sid, v in hang.items()}
    return {nhom: [s for s in ds if chu[s["id"]] == nhom] for nhom, ds in ung.items()}


def rut_gon(the, n=4):
    return ",".join(the[:n])[:38]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dang-nhap", action="store_true")
    ap.add_argument("--ung-vien", type=int, default=40, help="số ứng viên tìm mỗi nhóm")
    ap.add_argument("--moi-nhom", type=int, default=15, help="số âm giữ mỗi nhóm")
    ap.add_argument("--nhom", default="")
    ap.add_argument("--thu", action="store_true", help="chỉ tìm và liệt kê, không tải")
    a = ap.parse_args()
    env = doc_env()
    thieu = [k for k in ("FREESOUND_CLIENT_ID", "FREESOUND_API_KEY") if not env.get(k)]
    if thieu:
        raise SystemExit("Thiếu {} trong .env hoặc biến môi trường (xem đầu file này).".format(", ".join(thieu)))
    if a.dang_nhap:
        return dang_nhap(env)
    if not a.thu and not env.get("FREESOUND_ACCESS_TOKEN"):
        raise SystemExit("Chưa có OAuth2 token: chạy --dang-nhap trước (tải file gốc cần OAuth2).")
    da_co = {int(m.group(1)) for p in RA.rglob("*") if (m := re.match(r"(\d+)_", p.name))}
    nhom_chon = [tv.nhom_moi(n.strip()) for n in a.nhom.split(",") if n.strip()] or list(tv.NHOM_SFX)
    ung, bi_loai = {}, []
    for nhom in nhom_chon:
        ung[nhom], l = tim(env, nhom, a.ung_vien, da_co)
        bi_loai += [(nhom, s, ly) for s, ly in l if "từ khoá" not in ly]
        print("  tìm {:<22} {} ứng viên, loại {}".format(nhom, len(ung[nhom]), len(l)), flush=True)
    chon = {n: xen_ke(ds, a.moi_nhom) for n, ds in chia_nhom(ung).items()}
    soat = json.loads(SOAT.read_text(encoding="utf-8")) if SOAT.exists() else {}
    bo, chuyen = soat.get("bo", {}), soat.get("chuyen", {})
    for nhom in list(chon):                          # áp danh sách soát tay SAU khi chọn: bỏ thì để trống, không bù
        giu = []
        for s in chon[nhom]:
            dich = chuyen.get(str(s["id"]))
            if str(s["id"]) in bo:
                print("  bỏ  {:>7} {:<34} ({})".format(s["id"], s["name"][:34], bo[str(s["id"])]))
            elif dich and dich != nhom and dich in tv.NHOM_SFX:
                chon.setdefault(dich, []).append(s)
                print("  chuyển {:>7} {:<31} {} -> {}".format(s["id"], s["name"][:31], nhom, dich))
            else:
                giu.append(s)
        chon[nhom] = giu
    tong = 0
    for nhom, ds in chon.items():
        print("\n{:<22} {} âm (giữ tối đa {}, tối đa {:g} s)".format(nhom, len(ds), a.moi_nhom, tv.DO_DAI_MAX[nhom]))
        for s in ds:
            print("   {:>7}  {:<34} {:4.1f}s ★{:.1f}({:>3}) ↓{:>6}  {:<38}  {}".format(
                s["id"], s["name"][:34], s["duration"], s["avg_rating"] or 0, s["num_ratings"], s.get("num_downloads", 0),
                rut_gon(s.get("tags", [])), s["url"]))
            if a.thu:
                continue
            r = goi("GET", "{}/sounds/{}/download/".format(API, s["id"]), env, oauth=True)
            ten = re.sub(r"[^\w.-]+", "_", s["name"])[:60]
            duoi = "." + s["type"] if not ten.lower().endswith("." + s["type"]) else ""
            f = RA / nhom / "{}_{}{}".format(s["id"], ten, duoi)
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_bytes(r.content)
            f.with_suffix(f.suffix + ".json").write_text(json.dumps(dict(
                url=s["url"], tac_gia=s["username"], giay_phep=s["license"], ngay_tai=dt.date.today().isoformat(),
                ten_goc=s["name"], the=s.get("tags", []), mo_ta=(s.get("description") or "")[:300], nhom=nhom,
                tu_khoa_tim=s["_tu"], diem=s["avg_rating"], so_luot_cham=s["num_ratings"],
                so_luot_tai=s.get("num_downloads")), ensure_ascii=False, indent=1), encoding="utf-8")
            da_co.add(s["id"])
            tong += 1
    if bi_loai:
        print("\nBị loại theo tên/nhãn ({}), vài ví dụ:".format(len(bi_loai)))
        for nhom, s, ly in sorted(bi_loai, key=lambda x: -diem(x[1]))[:12]:
            print("   {:>7}  {:<34} [{}] {}".format(s["id"], s["name"][:34], nhom, ly))
    print("\nTổng: {} âm{}".format(sum(map(len, chon.values())), "" if a.thu else "; đã tải {} file vào {}".format(tong, RA)))


if __name__ == "__main__":
    main()
