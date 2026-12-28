/* Saved attempts + "Not sure" for every test page (user, 28 Dec 2026). Device only: everything stays in localStorage.
   - Every submitted attempt goes into the list "aso-log:<test key>" and is never overwritten by a retake. An entry holds the
     answers, marks and Not sure flags, so the whole result page (score, topics, review, Copy answers) opens again from it.
   - "Not sure" is a flag beside the answer. It shows in the question grid, the result, the review and the Copy answers report.
   Two kinds of test pages exist: the usual ones hand over their inner functions as window.ASO_T (added by
   src/tools/add_attempts.py); the six oldest keep theirs as page globals (KEY, st, finish ...). */
(function () {
  if (window.__asoAttempts) return; window.__asoAttempts = 1;
  var W = window, D = document, T = W.ASO_T, OLD = !T && typeof W.KEY === "string" && typeof W.results === "function";
  if ((!T && !OLD) || !W.Q || !W.Q.length) return;
  var $ = function (id) { return D.getElementById(id); }, Q = W.Q, N = Q.length, L = "ABCD";
  var KEY = OLD ? W.KEY : T.key, LOG = "aso-log:" + KEY, DUR = OLD ? W.DUR : T.dur;
  function esc(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }
  function read(k) { try { return JSON.parse(localStorage.getItem(k) || "null"); } catch (e) { return null; } }
  function write(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); return true; } catch (e) { return false; } }
  function state(v) { if (OLD) { if (v !== undefined) W.st = v; return W.st; } return v === undefined ? T.st() : T.st(v); }
  function opts(q) { return q.opts || q.o; }
  function key(q) { return typeof q.ans === "number" ? q.ans : q.a; }
  function given(a) { return a !== null && a !== undefined && a >= 0; }
  function idx(list) { var o = []; (list || []).forEach(function (x, i) { if (x) o.push(i); }); return o; }
  function flags(list) { var o = []; for (var i = 0; i < N; i++) o.push((list || []).indexOf(i) >= 0); return o; }
  function plural(n, w) { return n + " " + w + (n === 1 ? "" : "s"); }

  /* fingerprint of the questions and the order of their options: tells an old attempt that the page has changed since */
  var FP = (function () { var h = 0, s = Q.map(function (q) { return q.q + "|" + opts(q).join("|"); }).join("\n"); for (var i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) | 0; return h; })();

  /* ---------- the list of attempts ---------- */
  function log() { var a = read(LOG); return Array.isArray(a) ? a : []; }
  function score(ans) {
    var o = { r: 0, w: 0, s: 0, tp: {} };
    Q.forEach(function (q, i) { var n = q.s || "Other", t = o.tp[n] || (o.tp[n] = [0, 0, 0]), a = ans[i];
      if (!given(a)) { o.s++; t[2]++; } else if (a === key(q)) { o.r++; t[0]++; } else { o.w++; t[1]++; } });
    o.net = o.r - 0.25 * o.w; return o;
  }
  /* returns the entry, or null when the browser could not store it */
  function record(st, at, used) {
    var list = log(), sig = JSON.stringify(st.ans);
    for (var i = 0; i < list.length; i++) if (at ? list[i].at === at : (JSON.stringify(list[i].ans) === sig)) return list[i];
    var c = score(st.ans), rev = Object.keys(st.rev || {}).filter(function (k) { return st.rev[k]; }).map(Number);
    var e = { at: at || 0, mode: st.mode === "exam" ? "exam" : "practice", timeUp: !!st.timeUp, used: used || 0, n: N, r: c.r, w: c.w, s: c.s, net: c.net,
      tp: c.tp, ans: st.ans.slice(), mark: idx(st.mark || st.mk), ns: idx(st.ns), rev: rev, fp: FP };
    list.push(e); list.sort(function (a, b) { return a.at - b.at; });
    if (!write(LOG, list)) return null;
    try { if (navigator.storage && navigator.storage.persist) navigator.storage.persist().catch(function () {}); } catch (x) {}
    return e;
  }

  /* ---------- small styles, in the page's own colours ---------- */
  var css = D.createElement("style");
  css.textContent =
    ".at{--c:var(--blue,var(--accent));--l:var(--rule,var(--line));--m:var(--f-mono,inherit);margin-top:26px}" +
    ".at-h{font-family:var(--m);font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);padding-bottom:8px;border-bottom:1px solid var(--fg,var(--ink));margin:0}" +
    ".at-r{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:2px 16px;align-items:center;width:100%;text-align:left;background:none;border:0;border-bottom:1px dotted var(--muted);border-radius:0;padding:12px 2px;font:inherit;color:inherit;cursor:pointer;line-height:1.4;min-height:44px}" +
    ".at-r:hover .at-d{color:var(--c)}.at-r[disabled]{cursor:default;opacity:1}" +
    ".at-d{display:block;font-size:1.02rem}.at-x{display:block;font-size:.9rem;color:var(--muted)}" +
    ".at-n{text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums}.at-n b{display:block;font-size:1.3rem;font-weight:400;color:var(--c);line-height:1.2}.at-n span{font-family:var(--m);font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}" +
    ".at-top{font-family:var(--f-mono,inherit);font-size:12px;letter-spacing:.04em;color:var(--muted);margin:8px 0 0;line-height:1.6}.at-top b{color:var(--blue,var(--accent));font-weight:500}.at-warn{color:var(--warn,var(--bad))}" +
    ".at-ns{margin-top:14px;border-left:3px solid var(--blue,var(--accent));padding:2px 0 2px 14px;max-width:68ch}" +
    "#b-ns[aria-pressed=true]{background:var(--blue,var(--accent));border-color:var(--blue,var(--accent));color:#fff}" +
    ".at-q{position:relative}.at-q::after{content:'?';position:absolute;right:-3px;top:-5px;width:13px;height:13px;border-radius:50%;background:var(--warn,var(--bad));color:#fff;font:700 10px/13px system-ui,sans-serif;text-align:center;z-index:1}" +
    /* phone: the bar sticks to the bottom, so it stays two rows high: Previous Next / Not sure, Mark, Clear */
    "@media (max-width:640px){.nav{display:flex}.nav #b-prev,.nav #b-next{flex:1 1 40%}.nav #b-ns{order:3}.nav #b-mark{order:4}.nav #b-clear{order:5}.nav #b-show{order:6;flex:1 1 100%}" +
    ".nav #b-ns,.nav #b-mark,.nav #b-clear{flex:1 1 27%;padding:11px 2px;font-size:10.5px;letter-spacing:0}}" +
    ".at-t{display:inline-block;font-family:var(--f-mono,inherit);font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:var(--warn,var(--bad));border:1px solid currentColor;padding:0 6px;line-height:1.7;border-radius:2px;margin-left:6px}";
  D.head.appendChild(css);

  function when(at) {
    if (!at) return "Date not saved";
    var d = new Date(at);
    return d.toLocaleDateString("en-IN", { day: "numeric", month: "short", year: "numeric" }) + ", " + d.toLocaleTimeString("en-IN", { hour: "numeric", minute: "2-digit" });
  }
  function listHTML(now) {
    var a = log(); if (!a.length) return "";
    return '<p class="at-h">Past attempts · ' + a.length + "</p>" + a.map(function (e, i) {
      var on = now && now.at === e.at && now.i === i;
      var x = [e.mode === "exam" ? "Exam" : "Practice", e.r + " right", e.w + " wrong", e.s + " skipped"];
      if (e.ns && e.ns.length) x.push(e.ns.length + " not sure");
      if (e.used) x.push(Math.max(1, Math.round(e.used / 60)) + " min");
      return '<button type="button" class="at-r" data-i="' + i + '"' + (on ? ' disabled aria-current="true"' : "") + '><span><span class="at-d">' + (i + 1) + ". " + esc(when(e.at)) +
        '</span><span class="at-x">' + x.join(" · ") + '</span></span><span class="at-n"><b>' + e.net.toFixed(2) + "</b><span>" + (on ? "Open now" : "Open →") + "</span></span></button>";
    }).reverse().join("");
  }
  function wire(box) { box.querySelectorAll(".at-r").forEach(function (b) { b.onclick = function () { open(+b.dataset.i); }; }); }

  /* ---------- places on the page ---------- */
  var startBox = D.createElement("div"); startBox.className = "at"; startBox.id = "at-start";
  var topLine = D.createElement("p"); topLine.className = "at-top"; topLine.id = "at-top";
  var nsLine = D.createElement("p"); nsLine.className = "at-ns"; nsLine.id = "at-ns"; nsLine.hidden = true;
  var resBox = D.createElement("div"); resBox.className = "at"; resBox.id = "at-res";
  function after(el, x) { el.parentNode.insertBefore(x, el.nextSibling); }
  after($(OLD ? "startExam" : "b-exam").parentNode, startBox);
  $(OLD ? "score" : "r-big").parentNode.insertBefore(topLine, $(OLD ? "score" : "r-big"));
  after($(OLD ? "verdict" : "r-note"), nsLine);
  after($(OLD ? "retry" : "b-again").parentNode, resBox);
  if (!OLD) { var rules = D.querySelector("#s-start .rules"); if (rules) { var rr = D.createElement("div");
    rr.innerHTML = "<b>Not sure</b><span>Tap it when you are guessing. Your result and the copied report will show which answers were guesses.</span>"; rules.appendChild(rr); } }
  function drawStart() { startBox.innerHTML = listHTML(null); startBox.hidden = !startBox.innerHTML; wire(startBox); }

  /* the Not sure button, beside Mark for review */
  var mark = $(OLD ? "mark" : "b-mark"), nb = D.createElement("button");
  nb.type = "button"; nb.id = "b-ns"; nb.className = mark.className; nb.title = "Tap when you are guessing (key N)"; nb.setAttribute("aria-pressed", "false"); nb.textContent = "Not sure";
  after(mark, nb);
  var legend = OLD ? D.querySelector("#test .legend") : D.querySelector("#s-test .key"); if (legend) legend.textContent = legend.textContent.replace(/\.\s*$/, "") + " · ? = not sure.";
  function cur() { return OLD ? W.cur : state().cur; }
  function toggle() { var st = state(); if (!st || st.done) return; st.ns = st.ns || []; var i = cur(); st.ns[i] = !st.ns[i]; doSave(); paint(); }
  nb.onclick = toggle;
  if (!OLD) $("b-submit").addEventListener("click", function () { var n = idx((state() || {}).ns).length, m = $("cf-msg"); if (n) m.textContent = m.textContent.replace(/ (Submit)/, " " + n + " not sure. $1"); });
  D.addEventListener("keydown", function (e) {
    if ((e.key !== "n" && e.key !== "N") || e.metaKey || e.ctrlKey || e.altKey || (e.target.closest && e.target.closest("input,textarea"))) return;
    var t = $(OLD ? "test" : "s-test"); if (OLD ? t.classList.contains("hide") : (t.hidden || !$("cf").hidden)) return; toggle();
  });
  function paint() {
    var st = state(); if (!st) return; var ns = st.ns || [], on = !!ns[cur()], bs = $(OLD ? "pal" : "grid").children;
    nb.setAttribute("aria-pressed", String(on));
    for (var i = 0; i < bs.length; i++) bs[i].classList.toggle("at-q", !!ns[i]);
  }

  /* ---------- take over the page's own functions ---------- */
  var F = OLD ? { save: W.save, render: W.render, finish: W.finish, review: W.drawReview, report: null } : T.f, viewing = null;
  function doSave() { var st = state(); if (st && !st.view) F.save(); }
  function render() { F.render(); paint(); }

  function review(f) {
    var ns = (state() || {}).ns || [], only = f === "ns";
    F.review(only ? "all" : f);
    var box = $(OLD ? "review" : "r-list"), n = 0;
    Array.prototype.slice.call(box.querySelectorAll(OLD ? ".rq" : ".rvq")).forEach(function (el) {
      var lab = el.querySelector(OLD ? ".qnum" : ".qmeta .no"), i = parseInt(lab.textContent.replace(/^\D+/, ""), 10) - 1;
      if (ns[i]) { n++; var t = D.createElement("span"); t.className = "at-t"; t.textContent = "Not sure"; var h = OLD ? lab : lab.parentNode, st2 = h.querySelector(OLD ? ".tag" : ".st"); after(st2 || lab, t); }
      else if (only) el.parentNode.removeChild(el);
    });
    if (only) {
      if (!n) box.innerHTML = '<p class="src" style="padding:16px 0">You did not mark any question as not sure.</p>';
      D.querySelectorAll(OLD ? "#filters .btn" : ".filters button").forEach(function (b) { var on = b.dataset.f === "ns"; if (OLD) b.classList.toggle("primary", on); else b.setAttribute("aria-pressed", String(on)); });
    }
  }
  (function () { var all = D.querySelectorAll(OLD ? "#filters .btn" : ".filters button"), last = null;
    all.forEach(function (b) { if (b.dataset.f === "r") last = b; }); if (!last) last = all[all.length - 1]; if (!last) return;
    var b = last.cloneNode(false); b.dataset.f = "ns"; b.textContent = "Not sure"; b.setAttribute("aria-pressed", "false"); b.classList.remove("primary"); b.onclick = function () { review("ns"); }; after(last, b); })();

  function split(st) { var o = { r: [], w: [], s: [] }; idx(st.ns).forEach(function (i) { var a = st.ans[i]; o[!given(a) ? "s" : a === key(Q[i]) ? "r" : "w"].push(i); }); o.n = o.r.length + o.w.length + o.s.length; return o; }
  function parts(o) { return [[o.r, "right"], [o.w, "wrong"], [o.s, "skipped"]].filter(function (x) { return x[0].length; }).map(function (x) { return x[0].length + " " + x[1]; }).join(", "); }

  /* Copy answers: the page writes its report as before, then the Not sure facts go in */
  function report() {
    var st = state(), o = split(st), was = st.mark, out;
    if (!o.n) return F.report.apply(null, arguments);
    st.mark = (was || []).map(function (m, i) { return m && !st.ns[i]; });
    try { out = F.report.apply(null, arguments); } finally { st.mark = was; }
    var ln = out.split("\n"), i, at = -1, asked = false;
    for (i = 0; i < ln.length; i++) {
      if (at < 0 && /^Net /.test(ln[i])) { ln[i] += " · Not sure " + o.n + " (" + parts(o) + ")"; at = i; }
      if (/wrong and skipped questions/.test(ln[i])) { ln[i] = ln[i].replace("wrong and skipped questions", "wrong, skipped and not-sure questions"); asked = true; }
      var m = /^Q(\d+)( \[[^\]]*\])?/.exec(ln[i]); if (m && st.ns[+m[1] - 1]) ln[i] = m[0] + " (NOT SURE)" + ln[i].slice(m[0].length);
    }
    if (!asked && at >= 0) ln.splice(at + 1, 0, "Please bring my wrong, skipped and not-sure questions back in the next mock.");
    if (o.r.length) {
      var add = ["RIGHT BUT NOT SURE (" + o.r.length + ")"];
      o.r.forEach(function (k) { var q = Q[k]; add.push("Q" + (k + 1) + " [" + q.s + "] — answer (" + L[key(q)] + ") " + opts(q)[key(q)], "   " + String(q.q).replace(/\s*\n\s*/g, " / ").replace(/\s+/g, " ").trim()); });
      add.push("");
      for (i = 0; i < ln.length; i++) if (/^RIGHT( BUT MARKED| \()/.test(ln[i])) break;
      ln.splice.apply(ln, [i, 0].concat(add));
    }
    return ln.join("\n");
  }

  /* the extra lines on the result page */
  function dress(e, i, total, failed) {
    var st = state(), o = split(st);
    topLine.innerHTML = failed ? '<span class="at-warn">This attempt could not be saved: the browser has no space left or blocks saving. Copy your answers now.</span>'
      : "<b>Attempt " + (i + 1) + " of " + total + "</b> · " + esc(when(e.at)) + " · saved on this device" +
        (e.fp !== FP ? '<br><span class="at-warn">This page was changed after the attempt. Your score then was ' + e.net.toFixed(2) + "; the list below may not match it.</span>" : "");
    nsLine.hidden = !o.n;
    if (o.n) { var g = o.r.length - 0.25 * o.w.length, k = o.r.length + o.w.length;
      nsLine.textContent = "You were not sure about " + plural(o.n, "question") + ": " + parts(o) + "." +
        (k ? (g > 0 ? " Answering them added " + g.toFixed(2) + " to your net." : g < 0 ? " Answering them cost you " + (-g).toFixed(2) + " net marks." : " Answering them made no difference to your net.") : ""); }
    resBox.innerHTML = total > 1 ? listHTML(failed ? null : { at: e.at, i: i }) : ""; resBox.hidden = !resBox.innerHTML; wire(resBox);
  }

  function finish(timeUp) {
    F.finish(timeUp); var st = state(); if (st.view) return;
    if (timeUp === true) st.timeUp = true;   /* the three oldest usual pages do not note it themselves */
    if (!st.at) { st.at = Date.now(); F.save(); }
    var used = st.mode !== "exam" ? 0 : OLD ? Math.min(DUR, Math.round((st.at - st.start) / 1000)) : DUR - Math.max(0, st.left);
    var e = record(st, st.at, used), a = log();
    dress(e || { at: st.at }, e ? a.map(function (x) { return x.at; }).indexOf(st.at) : 0, a.length, !e); drawStart();
  }

  /* open a saved attempt: the page's own result screen, drawn from the saved answers, and nothing is written back */
  function open(i) {
    var a = log(), e = a[i]; if (!e) return;
    var ans = []; for (var k = 0; k < N; k++) ans.push(given(e.ans[k]) ? e.ans[k] : (OLD ? null : -1));
    var rev = {}; (e.rev || []).forEach(function (x) { rev[x] = true; });
    var v = { view: true, mode: OLD && e.mode !== "exam" ? "prac" : e.mode, ans: ans, mark: flags(e.mark), mk: flags(e.mark), ns: flags(e.ns), rev: rev, cur: 0, left: DUR - (e.used || 0), start: e.at, done: true, timeUp: e.timeUp };
    Object.defineProperty(v, "at", { enumerable: true, get: function () { return e.at || Date.now(); }, set: function () {} });
    state(v);
    if (OLD) W.results("all"); else F.finish(e.timeUp);
    dress(e, i, a.length, false);
  }

  /* back on the start page: a half-done attempt can still be resumed, and no finished one is wiped */
  function home() {
    var s = read(KEY), b = $(OLD ? "resume" : "b-resume"), live = !!(s && s.ans && !s.done);
    if (OLD) { W.st = live ? s : null; b.classList.toggle("hide", !live); } else b.hidden = !live;
    if (live) b.textContent = "Resume saved attempt (" + (s.mode === "exam" ? "exam" : "practice") + ")";
    drawStart();
  }
  if (OLD) {
    W.save = doSave; W.render = render; W.finish = finish; W.drawReview = review;
    $("retry").onclick = function () { home(); W.show("intro"); };
  } else {
    T.hook({ save: doSave, render: render, finish: finish, review: review, report: F.report ? report : null, clearSave: function () {} });
    $("b-again").addEventListener("click", home);
  }

  /* an attempt finished before this script existed is taken into the list the first time the page (or the hub) opens it */
  var s0 = read(KEY);
  if (s0 && s0.done && s0.ans && s0.ans.length === N) record(s0, s0.at || s0.start || 0, s0.mode === "exam" && !OLD && s0.left !== undefined ? DUR - Math.max(0, s0.left) : 0);
  if (OLD) home(); else drawStart();
  var m = /^#attempt-(\d+)$/.exec(location.hash);
  if (m) { var al = log(); for (var j = al.length - 1; j >= 0; j--) if (al[j].at === +m[1]) { open(j); break; } }
})();
