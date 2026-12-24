/* Web-only parts of ga/practice/drill.html. The first half runs before the app (reading and saving answers in this browser), the second half after it. */
(function () {
  var KEY = "aso-drill", old = null, note = "";
  try { old = localStorage.getItem(KEY); } catch (e) { note = "This browser does not allow saving. Your answers will be lost when you close the page."; }
  if (old) try { var s = JSON.parse(old); if (!Array.isArray(s.log)) throw 0; window.SAVED = s; }
    catch (e) { try { localStorage.setItem(KEY + "-damaged", old); } catch (x) {} note = "Your saved answers could not be read. Press Load answers and pick your last saved copy."; }
  window.SAVE_NOTE = note;
  window.STORE = { postMessage: function (text) { return new Promise(function (ok) { document.getElementById("alert").classList.remove("info"); localStorage.setItem(KEY, text); ok(); }); } };
  if (navigator.storage && navigator.storage.persist) navigator.storage.persist().catch(function () {});

  window.DRILL_WEB = function () {
    var A = window.APP, ids = {}, $ = function (i) { return document.getElementById(i); };
    BANK.forEach(function (d) { ids[d.id] = 1; });
    function say(t, bad) { $("alert").textContent = t; $("alert").hidden = false; $("alert").classList.toggle("info", !bad); }
    function show(v) { document.querySelector('.tab[data-go="' + v + '"]').click(); }
    function good(a) { return a && ids[a.q] && !isNaN(Date.parse(a.t)) && a.p >= -1 && a.p <= 3 && typeof a.ok === "boolean"; }

    /* a link such as drill.html#pfr opens All questions with that topic chosen */
    function open() {
      var h = location.hash.slice(1), t; if (!h) return;
      show("all"); t = $("topic"); t.value = h; if (t.value !== h) { t.value = ""; show("today"); return; } t.onchange();
    }

    $("savefile").onclick = function () {
      var a = document.createElement("a"), d = new Date(); d.setMinutes(d.getMinutes() - d.getTimezoneOffset());
      a.href = URL.createObjectURL(new Blob([JSON.stringify(A.save)], { type: "application/json" })); a.download = "aso-drill-answers-" + d.toISOString().slice(0, 10) + ".json";
      document.body.appendChild(a); a.click(); a.remove(); setTimeout(function () { URL.revokeObjectURL(a.href); }, 2000);
      say("Saved a copy with " + A.save.log.length + " answers to your Downloads folder.");
    };
    $("loadfile").onclick = function () { $("file").value = ""; $("file").click(); };
    /* loading only adds: an answer already here (same question, same time) is not added twice, and nothing is removed */
    A.load = function (text) {
      var f, have = {}, n = 0, log; try { f = JSON.parse(text); } catch (e) {}
      log = f && Array.isArray(f.log) ? f.log.filter(good) : []; if (!log.length) return say("That is not an ASO Drill answers file. Nothing was changed.", true);
      if (!A.save.log.length && /^20\d\d-\d\d-\d\d$/.test(f.exam)) { A.save.exam = f.exam; $("exam").value = f.exam; }
      A.save.log.forEach(function (a) { have[a.q + a.t] = 1; });
      log.forEach(function (a) { if (have[a.q + a.t]) return; have[a.q + a.t] = 1; n++; var x = { q: a.q, t: a.t, p: a.p, ok: a.ok }; if (a.g) x.g = true; if (a.src === "carry") x.src = "carry"; A.save.log.push(x); });
      A.save.log.sort(function (a, b) { return Date.parse(a.t) - Date.parse(b.t); });
      return window.STORE.postMessage(JSON.stringify(A.save)).then(function () { show("today"); say("Loaded. " + n + " answers added, " + A.save.log.length + " in all."); }, function (e) { say("The answers could NOT be saved in this browser. " + (e && e.message || e), true); });
    };
    $("file").onchange = function () { var f = this.files[0]; if (f) f.text().then(A.load); };

    /* the page is open twice: take over what the other tab saved */
    window.addEventListener("storage", function (e) {
      if (e.key !== KEY || !e.newValue) return; var s; try { s = JSON.parse(e.newValue); } catch (x) { return; }
      A.save.log = s.log; A.save.exam = s.exam; A.save.extra = s.extra; $("exam").value = s.exam;
      if ($("ask").hidden) show($("all").hidden ? "today" : "all");
    });
    window.addEventListener("hashchange", open); open();
    if (!old && !note) say("No answers are saved in this browser yet. If you have an answers file, press Load answers first.");
  };
})();
