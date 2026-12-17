// Bảng điều khiển science-shorts. Mọi dữ liệu từ tin/kịch bản đều được escape trước khi chèn vào trang.
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const safeUrl = (u) => (/^https?:\/\//i.test(u) ? u : "#");

async function api(path, body) {
  const opt = body ? { method: "POST", headers: { "Content-Type": "application/json", "X-Shorts": "1" }, body: JSON.stringify(body) } : {};
  const r = await fetch(path, opt);
  const d = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(d.loi || r.status);
  return d;
}
function toast(msg, loi) {
  const t = $("#toast"); t.textContent = msg; t.className = "toast" + (loi ? " loi" : ""); t.hidden = false;
  clearTimeout(toast._t); toast._t = setTimeout(() => (t.hidden = true), 3200);
}
async function gui(body, msg) {
  try { await api("/api/yeu_cau", body); toast(msg || "Đã ghi yêu cầu. Nhắn Claude hoặc Codex: làm việc trên web"); refreshQueue(); }
  catch (e) { toast("Lỗi: " + e.message, true); }
}

// ---------------------------------------------------------------- markdown tối giản (đã escape)
function inline(s) {
  return esc(s)
    .replace(/`([^`]+)`/g, "<code>$1</code>")
    .replace(/\*\*([^*]+)\*\*/g, "<b>$1</b>")
    .replace(/\[([^\]]+)\]\((https?:\/\/[^)\s]+)\)/g, (m, t, u) => `<a href="${u}" target="_blank" rel="noopener">${t}</a>`)
    .replace(/(^|[\s(])(https?:\/\/[^\s<)]+)/g, (m, p, u) => `${p}<a href="${u}" target="_blank" rel="noopener">${u.length > 70 ? u.slice(0, 67) + "…" : u}</a>`);
}
function md(src) {
  const L = src.replace(/\r/g, "").split("\n"); let out = [], i = 0;
  while (i < L.length) {
    const l = L[i];
    if (/^\s*$/.test(l)) { i++; continue; }
    let m;
    if ((m = l.match(/^(#{1,4})\s+(.*)$/))) { out.push(`<h${m[1].length}>${inline(m[2])}</h${m[1].length}>`); i++; continue; }
    if (/^-{3,}\s*$/.test(l)) { out.push("<hr>"); i++; continue; }
    if (/^\|/.test(l)) {
      const rows = []; while (i < L.length && /^\|/.test(L[i])) rows.push(L[i++]);
      const cells = (r) => r.replace(/^\||\|$/g, "").split("|").map((c) => c.trim());
      let h = "<table>"; rows.forEach((r, k) => {
        if (/^\|\s*:?-{2,}/.test(r)) return;
        const tag = k === 0 ? "th" : "td"; h += "<tr>" + cells(r).map((c) => `<${tag}>${inline(c)}</${tag}>`).join("") + "</tr>";
      }); out.push(h + "</table>"); continue;
    }
    if (/^\s*([-*]|\d+\.)\s+/.test(l)) {
      const ordered = /^\s*\d+\./.test(l); const items = [];
      while (i < L.length && /^\s*([-*]|\d+\.)\s+/.test(L[i])) {
        const ind = L[i].match(/^\s*/)[0].length; items.push((ind >= 2 ? "&nbsp;&nbsp;&nbsp;&nbsp;" : "") + inline(L[i].replace(/^\s*([-*]|\d+\.)\s+/, ""))); i++;
      }
      out.push((ordered ? "<ol>" : "<ul>") + items.map((x) => `<li>${x}</li>`).join("") + (ordered ? "</ol>" : "</ul>")); continue;
    }
    const para = []; while (i < L.length && L[i].trim() && !/^(#{1,4}\s|\||-{3,}\s*$|\s*([-*]|\d+\.)\s)/.test(L[i])) para.push(L[i++]);
    out.push(`<p>${para.map(inline).join("<br>")}</p>`);
  }
  return out.join("\n");
}

// ---------------------------------------------------------------- dialog
function openDlg(title, html) { $("#dlg_title").textContent = title; $("#dlg_body").innerHTML = html; $("#dlg").showModal(); return $("#dlg_body"); }

// ---------------------------------------------------------------- tabs
$$("#tabs button").forEach((b) => b.onclick = () => {
  $$("#tabs button").forEach((x) => x.classList.toggle("on", x === b));
  $$(".tab").forEach((t) => t.classList.toggle("on", t.id === "tab_" + b.dataset.tab));
  ({ tin: loadTin, dexuat: loadDX, video: loadVideo, hangdoi: refreshQueue })[b.dataset.tab]();
});

// ---------------------------------------------------------------- TIN
let TIN = [];
async function loadTin() {
  const d = $("#ngay").value; if (!d) return;
  TIN = await api("/api/tin/" + d); renderTin();
}
function renderTin() {
  const q = $("#tim").value.trim().toLowerCase(), v = $("#vung").value;
  const ds = TIN.filter((t) => (!v || (v === "vn" ? t.vung === "vn" : t.vung !== "vn")) &&
    (!q || (t.tieu_de + " " + (t.tom_tat || "")).toLowerCase().includes(q)));
  $("#dem_tin").textContent = `${ds.length} / ${TIN.length} tin`;
  $("#ds_tin").innerHTML = ds.map((t, k) => `
    <div class="card tin">
      <div class="meta"><span class="vung-${esc(t.vung)}">${esc(t.nguon)}</span><span>${esc(t.ngay)}</span></div>
      <h4><a href="${esc(safeUrl(t.link))}" target="_blank" rel="noopener">${esc(t.tieu_de)}</a></h4>
      <p>${esc(t.tom_tat || "")}</p>
      <div class="tags">${(t.tu_khoa || []).map((x) => `<span class="tag">${esc(x)}</span>`).join("")}</div>
      <button class="nho" data-k="${TIN.indexOf(t)}">Chọn làm video</button>
    </div>`).join("") || `<p class="muted">Không có tin khớp bộ lọc.</p>`;
  $$("#ds_tin button[data-k]").forEach((b) => b.onclick = () => chonTin(TIN[+b.dataset.k]));
}
function chonTin(t) {
  const body = openDlg("Chọn tin làm video", `
    <p><b>${esc(t.tieu_de)}</b><br><span class="muted">${esc(t.nguon)} · ${esc(t.ngay)}</span></p>
    <p class="muted">Muốn video tập trung vào gì? Liên hệ kiến thức nào? (không bắt buộc)</p>
    <textarea id="gc" placeholder="Ví dụ: liên hệ El Niño, giải thích cách làm ra điện…"></textarea>
    <div class="row"><button class="primary" id="ok">Gửi vào hàng đợi</button></div>`);
  $("#ok", body).onclick = () => { gui({ loai: "chon_tin", link: t.link, tieu_de: t.tieu_de, nguon: t.nguon, ngay: t.ngay, ghi_chu: $("#gc", body).value }); $("#dlg").close(); };
}
["#tim", "#vung"].forEach((s) => $(s).addEventListener("input", renderTin));
$("#ngay").onchange = loadTin;
$("#btn_cham").onclick = () => gui({ loai: "cham_diem", ngay: $("#ngay").value }, "Đã yêu cầu chấm điểm. Nhắn Claude hoặc Codex: làm việc trên web");

// ---------------------------------------------------------------- ĐỀ XUẤT
// Mỗi file do tools.ranking sinh ra đã qua kiểm tra điểm, nguồn và lịch sử.
let activeDay = "", viewed = "", lastResult = "";
function chooseIdea(file, number, title) {
  const body = openDlg("Chọn làm video", `<p><b>${esc(title)}</b></p>
    <textarea id="gc" placeholder="Ghi chú về góc giải thích (không bắt buộc)"></textarea>
    <div class="row"><button class="primary" id="ok">Gửi vào hàng đợi</button></div>`);
  $("#ok", body).onclick = () => {
    gui({ loai: "chon_de_xuat", file, so: String(number), tieu_de: title, ghi_chu: $("#gc", body).value });
    $("#dlg").close();
  };
}

function showIdeas(file, text) {
  const target = $("#ideas");
  const [header, ...blocks] = text.replace(/\r/g, "").split(/^## /m);
  const info = header.split("\n").filter(Boolean);
  $("#daily_status").textContent = info.slice(1).join(" · ");
  target.innerHTML = "";
  for (const block of blocks.slice(0, 3)) {
    const [heading, group, question, ...lines] = block.split("\n").map(s => s.trim()).filter(Boolean);
    const title = heading.replace(/^\d+\. /, "");
    const rank = Number.parseInt(heading, 10);
    const [field, score] = group.split(" · ");
    const refs = lines.filter(x => /^(Nguồn khoa học|Bài gốc) https?:\/\//.test(x));
    const details = lines.filter(x => !refs.includes(x));
    const points = details.pop();
    const card = document.createElement("article");
    card.className = "card idea";
    card.innerHTML = `<div class="idea-meta"><b>#${rank}</b> ${esc(field)} <strong>${esc(score)}</strong></div>
      <h2>${esc(title)}</h2><p class="question">${esc(question)}</p>
      <p>${esc(details.shift().replace("**Cơ chế** — ", ""))}</p>
      <details><summary>Điểm và cách minh họa</summary>
        <ul class="points">${points.split(" · ").map(p => "<li>" + esc(p) + "</li>").join("")}</ul>${details.map(s => "<p>" + inline(s) + "</p>").join("")}
      </details>
      <div class="actions"><button class="ghost source">Xem nguồn</button><button class="primary select">Chọn làm video</button></div>`;
    $(".source", card).onclick = () => openDlg("Nguồn kiểm chứng", refs.map(s => {
      const idx = s.indexOf(" http"), url = s.slice(idx + 1);
      return `<p><b>${esc(s.slice(0, idx))}</b><br><a style="overflow-wrap:anywhere" href="${esc(safeUrl(url))}" target="_blank" rel="noopener noreferrer">${esc(url)}</a></p>`;
    }).join(""));
    $(".select", card).onclick = () => chooseIdea(file, rank, title);
    target.append(card);
  }
}
async function loadDX(data) {
  const t = data || await api("/api/tong_quan");
  const day = t.bay_gio.slice(0, 10);
  const picker = $("#file_dx");
  if (activeDay !== day || t.de_xuat.join("|") !== lastResult) {
    const current = activeDay === day && picker.value;
    const today = "de_xuat_chu_de_" + day + ".md";
    picker.innerHTML = '<option value="">Hôm nay</option>' + t.de_xuat.filter(f => f !== today).map(f =>
      `<option value="${esc(f)}">${esc(f.slice(-13,-3))}</option>`).join("");
    if (current) picker.value = current;
    lastResult = t.de_xuat.join("|");
    activeDay = day;
    const selected = $("#ngay").value;
    $("#ngay").innerHTML = t.ngay_tin.map(d => `<option>${esc(d)}</option>`).join("");
    if (t.ngay_tin.includes(selected)) $("#ngay").value = selected;
  }
  const f = picker.value || "de_xuat_chu_de_" + day + ".md";
  $("#daily_title").textContent = picker.value ? "Đề xuất ngày " + f.slice(-13,-3) : "3 đề xuất khoa học hôm nay";
  $("#now").textContent = "Cập nhật " + t.bay_gio;
  const exists = t.de_xuat.includes(f);
  const scanned = t.ngay_tin.includes(day);
  $("#rank_today").hidden = exists || !scanned;
  $("#rank_today").onclick = () => gui({loai:"cham_diem", ngay:day});
  if (viewed === f && exists) return;
  $("#dx").hidden = true;
  $("#ideas").innerHTML = "";
  if (!exists) {
    viewed = "";
    $("#daily_status").textContent = scanned
      ? `${t.so_tin_moi_nhat} tin RSS · Chờ AI chấm điểm. Nếu cần, gửi yêu cầu rồi nhắn “làm việc trên web”.`
      : "Chưa có lượt thu thập hôm nay. Đang chờ dữ liệu.";
    return;
  }
  const d = await api("/api/de_xuat/" + encodeURIComponent(f));
  if (f !== (picker.value || "de_xuat_chu_de_" + activeDay + ".md")) return;
  if (d.noi_dung.startsWith("# Science Shorts V2 · ")) {
    showIdeas(f, d.noi_dung);
  } else {
    $("#daily_status").textContent = "Lưu trữ theo thang điểm cũ";
    const el = $("#dx"); el.hidden = false; el.innerHTML = md(d.noi_dung);
    $$("h2", el).forEach(h => {
      const m = h.textContent.match(/^(\d+)\.\s*(.+?)(\s·|$)/);
      if (!m) return;
      const b = document.createElement("button"); b.className = "nho dxbtn"; b.textContent = "Chọn làm video";
      b.onclick = () => chooseIdea(f, m[1], m[2]); h.after(b);
    });
  }
  viewed = f;
}
$("#file_dx").onchange = () => loadDX();

// ---------------------------------------------------------------- VIDEO
const TT = { moi: "Mới tạo", cho_duyet: "Chờ duyệt", dang_dung: "Đang dựng", xong: "Đã dựng", da_dang: "Đã đăng" };
const gio = (s) => (s ? `${s.slice(11, 16)} ${s.slice(8, 10)}/${s.slice(5, 7)}` : "");
async function loadVideo() {
  const ds = await api("/api/video");
  const dem = (tt) => ds.filter((v) => v.trang_thai === tt).length;
  $("#dem_video").textContent = `${dem("xong")} video đã dựng · ${dem("da_dang")} đã đăng · file mp4 đang chiếm ${(ds.reduce((s, v) => s + v.mp4_mb, 0) / 1000).toFixed(2)} GB`;
  $$(".col .list").forEach((l) => (l.innerHTML = ""));
  ds.forEach((v) => {
    const c = document.createElement("div"); c.className = "card vcard";
    c.innerHTML = `<h4>${esc(v.tieu_de)}${v.da_bam_duyet ? '<span class="pill">đã bấm duyệt</span>' : ""}</h4>
      <div class="meta">${esc(v.ten)}${v.reference ? " · Bản tham chiếu" : ""} · ${v.so_khung} khung · voice ${v.so_voice}/${v.so_khung}${v.mp4 ? ` · ${v.mp4_mb} MB (${esc(v.mp4_luc)})` : ""}<br>sửa kịch bản ${esc(v.sua_luc)}${hen(v)}</div>
      <div class="btns"><button class="nho" data-a="kb">Kịch bản</button>${v.mp4 ? `<button class="nho ok" data-a="xem">Xem video</button><a class="nut" href="/media/${encodeURIComponent(v.ten)}.mp4" download>Tải về</a>` : ""}
      ${v.trang_thai === "xong" && !v.reference ? '<button class="nho primary" data-a="dang">Đánh dấu đã đăng</button>' : ""}${v.trang_thai === "da_dang" && !v.da_xoa ? '<button class="nho ghost" data-a="bo">Bỏ đánh dấu</button>' : ""}</div>`;
    $("[data-a=kb]", c).onclick = () => openKB(v);
    if (v.mp4) $("[data-a=xem]", c).onclick = () => openVid(v);
    const dang = $("[data-a=dang]", c), bo = $("[data-a=bo]", c);
    if (dang) dang.onclick = () => danhDauDang(v);
    if (bo) bo.onclick = () => doiDauDang("/api/bo_da_dang", { ten: v.ten }, "Đã bỏ đánh dấu");
    ($(`.col[data-tt=${v.trang_thai}] .list`) || $(`.col[data-tt=moi] .list`)).appendChild(c);
  });
}
function hen(v) {
  if (v.trang_thai !== "da_dang") return "";
  const x = v.da_xoa ? `Đã xoá file lúc ${gio(v.da_xoa)}` : !v.mp4 ? "Không còn file video" : "Giữ file trên máy";
  return `<br>đánh dấu đã đăng ${esc(gio(v.dang_luc))}<br><span class="hen">${esc(x)}</span>`;
}
async function doiDauDang(path, body, msg) {
  try { await api(path, body); toast(msg); } catch (e) { toast("Lỗi: " + e.message, true); }
  loadVideo();
}
function danhDauDang(v) {
  const body = openDlg("Đánh dấu đã đăng", `<p><b>${esc(v.tieu_de)}</b></p>
    <p class="muted">Chỉ ghi dấu nội bộ. Giữ nguyên MP4 và source. Thao tác này không xác nhận dọn project.</p>
    <div class="row"><button class="primary" id="ok">Đã đăng</button></div>`);
  $("#ok", body).onclick = () => { $("#dlg").close(); doiDauDang("/api/da_dang", { ten: v.ten, giu_ngay: 0 }, "Đã đánh dấu đã đăng"); };
}
function splitKhung(src) {
  const parts = src.replace(/\r/g, "").split(/\n(?=### Khung )/);
  return { dau: parts[0].startsWith("### Khung") ? "" : parts.shift(), khung: parts.filter((p) => p.startsWith("### Khung")) };
}
async function openKB(v) {
  const d = await api("/api/kich_ban/" + v.ten);
  const { dau, khung } = splitKhung(d.noi_dung);
  let cuoi = "";
  if (khung.length) { const last = khung[khung.length - 1]; const k = last.search(/\n## /); if (k > 0) { cuoi = last.slice(k); khung[khung.length - 1] = last.slice(0, k); } }
  const html = `
    <div class="row"><span class="muted">${esc(v.ten)} · ${esc(v.reference ? "Bản tham chiếu" : TT[v.trang_thai] || v.trang_thai)}</span><span class="spacer"></span>
      ${v.trang_thai === "cho_duyet" ? '<button class="primary" id="duyet">Duyệt kịch bản</button>' : ""}</div>
    <div class="md">${md(dau)}</div>
    ${khung.map((k, i) => {
      const so = (k.match(/^### Khung (\d+)/) || [])[1] || String(i + 1);
      const voice = (k.match(/\*\*Voice:\*\*\s*(.+)/) || [])[1] || "";
      const rest = k.split("\n").slice(1).filter((x) => !/^\*\*Voice:\*\*/.test(x)).join("\n");
      return `<div class="khung"><div class="md">${md(k.split("\n")[0])}</div>
        <div class="voice">${esc(voice)}</div>
        <details><summary>Hình ảnh, chữ, âm thanh…</summary><div class="md">${md(rest)}</div></details>
        <div class="row"><textarea data-khung="${esc(so)}" placeholder="Góp ý cho khung ${esc(so)}…"></textarea></div></div>`;
    }).join("")}
    <details><summary>Số liệu & nguồn</summary><div class="md">${md(cuoi)}</div></details>
    <h3>Cách đọc từ khó</h3>
    <div class="row"><input id="pa_tu" placeholder="Từ gốc (vd: El Niño)"><input id="pa_doc" placeholder="Cách đọc (vd: eo ni nô)"><button id="pa_ok">Thêm</button></div>
    <div class="row"><button class="primary" id="gopy">Gửi góp ý các khung</button></div>`;
  const body = openDlg(v.tieu_de, html);
  const btn = $("#duyet", body);
  if (btn) btn.onclick = () => { gui({ loai: "duyet_kich_ban", ten: v.ten }, "Đã duyệt. Nhắn Claude hoặc Codex: làm việc trên web"); $("#dlg").close(); loadVideo(); };
  $("#gopy", body).onclick = async () => {
    const ds = $$("textarea[data-khung]", body).filter((t) => t.value.trim());
    if (!ds.length) return toast("Chưa có góp ý nào", true);
    for (const t of ds) await api("/api/yeu_cau", { loai: "gop_y", ten: v.ten, khung: t.dataset.khung, ghi_chu: t.value.trim() });
    toast(`Đã gửi ${ds.length} góp ý. Nhắn Claude hoặc Codex: làm việc trên web`); $("#dlg").close(); refreshQueue();
  };
  $("#pa_ok", body).onclick = () => {
    const tu = $("#pa_tu", body).value.trim(), cd = $("#pa_doc", body).value.trim();
    if (!tu || !cd) return toast("Điền cả từ gốc và cách đọc", true);
    gui({ loai: "phien_am", ten: v.ten, tu, cach_doc: cd }, `Đã ghi: ${tu} → ${cd}`); $("#pa_tu", body).value = $("#pa_doc", body).value = "";
  };
}
function openVid(v) {
  const body = openDlg(v.tieu_de, `<video controls preload="metadata" src="/media/${encodeURIComponent(v.ten)}.mp4"></video>
    <div class="row"><b>Tiêu đề & mô tả để đăng</b><span class="spacer"></span><button class="nho" id="chep">Chép</button></div>
    <pre class="card" style="white-space:pre-wrap;margin:0">${esc(v.tieu_de_dang || "(chưa có title.txt)")}</pre>`);
  $("#chep", body).onclick = () => navigator.clipboard.writeText(v.tieu_de_dang || "").then(() => toast("Đã chép"));
  $("#dlg").addEventListener("close", () => { const vd = $("video", body); if (vd) vd.pause(); }, { once: true });
}

// ---------------------------------------------------------------- HÀNG ĐỢI
const TEN_LOAI = { cham_diem: "Chấm điểm tin", chon_tin: "Chọn tin", chon_de_xuat: "Chọn đề xuất", duyet_kich_ban: "Duyệt kịch bản", gop_y: "Góp ý khung", phien_am: "Cách đọc", khac: "Khác" };
function moTa(y) {
  return [y.tieu_de, y.ten && `video: ${y.ten}`, y.khung && `khung ${y.khung}`, y.ngay && `ngày ${y.ngay}`, y.so && `số ${y.so}`,
    y.tu && `${y.tu} → ${y.cach_doc}`, y.ghi_chu && `ghi chú: ${y.ghi_chu}`, y.ket_qua && `kết quả: ${y.ket_qua}`].filter(Boolean).join("\n");
}
async function refreshQueue() {
  const d = await api("/api/yeu_cau");
  const n = d.cho.length; $("#badge").hidden = !n; $("#badge").textContent = n; $("#nhac").hidden = !n; $("#nhac_so").textContent = n;
  const row = (y, huy) => `<div class="card yc"><div class="loai">${esc(TEN_LOAI[y.loai] || y.loai)}</div><div class="chi">${esc(moTa(y))}</div>
    <div class="luc">${esc(y.luc)}${huy ? `<br><button class="nho ghost" data-f="${esc(y._file)}">Huỷ</button>` : ""}</div></div>`;
  $("#hd_cho").innerHTML = d.cho.map((y) => row(y, true)).join("") || `<p class="muted">Không có yêu cầu nào đang chờ.</p>`;
  $("#hd_xong").innerHTML = d.xong.map((y) => row(y, false)).join("") || `<p class="muted">Chưa có.</p>`;
  $$("#hd_cho button[data-f]").forEach((b) => b.onclick = async () => { await api("/api/huy", { file: b.dataset.f }); refreshQueue(); });
}
$("#chep_lenh").onclick = () => navigator.clipboard.writeText("làm việc trên web").then(() => toast("Đã chép"));

// ---------------------------------------------------------------- khởi động
(async function init() {
  const t = await api("/api/tong_quan");
  await Promise.all([loadDX(t), refreshQueue()]);
  setInterval(() => {
    refreshQueue();
    if ($("#tab_dexuat").classList.contains("on")) loadDX().catch(e => toast(e.message, true));
  }, 30000);
})().catch((e) => toast("Không tải được dữ liệu: " + e.message, true));
