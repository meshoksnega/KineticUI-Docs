// KineticUI docs: mobile menus, copy buttons on code, "on this page" highlight.
(function () {
  var toggle = document.querySelector(".menu-toggle");
  var topnav = document.querySelector(".topnav");
  if (toggle && topnav) {
    toggle.addEventListener("click", function () { topnav.classList.toggle("open"); });
  }
  var docBtn = document.querySelector(".doc-menu-btn");
  var sidebar = document.querySelector(".sidebar");
  if (docBtn && sidebar) {
    docBtn.addEventListener("click", function () { sidebar.classList.toggle("open"); });
  }

  // Copy buttons on code blocks.
  document.querySelectorAll("pre").forEach(function (pre) {
    var btn = document.createElement("button");
    btn.className = "copy-btn";
    btn.type = "button";
    btn.textContent = "Copy";
    btn.addEventListener("click", function () {
      var text = pre.querySelector("code") ? pre.querySelector("code").innerText : pre.innerText;
      navigator.clipboard.writeText(text).then(function () {
        btn.textContent = "Copied";
        btn.classList.add("done");
        setTimeout(function () { btn.textContent = "Copy"; btn.classList.remove("done"); }, 1400);
      });
    });
    pre.appendChild(btn);
  });

  // ---- Search ------------------------------------------------------------
  var box = document.querySelector(".search");
  if (box) {
    var input = box.querySelector("input");
    var results = box.querySelector(".search-results");
    var root = box.getAttribute("data-root") || "";
    var index = null;
    var active = -1;

    var load = function () {
      if (index) return Promise.resolve(index);
      return fetch(root + "assets/search.json")
        .then(function (r) { return r.json(); })
        .then(function (data) { index = data; return data; })
        .catch(function () { index = []; return index; });
    };
    var esc = function (s) {
      return s.replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; });
    };
    var mark = function (text, words) {
      var out = esc(text);
      words.forEach(function (w) {
        if (w.length < 2) return;
        out = out.replace(new RegExp("(" + w.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + ")", "gi"), "<mark>$1</mark>");
      });
      return out;
    };
    var snippet = function (text, words) {
      var lower = text.toLowerCase();
      var at = -1;
      words.forEach(function (w) { var i = lower.indexOf(w); if (i >= 0 && (at < 0 || i < at)) at = i; });
      var start = Math.max(0, at - 40);
      return (start > 0 ? "…" : "") + text.slice(start, start + 140) + (text.length > start + 140 ? "…" : "");
    };
    var render = function () {
      var q = input.value.trim().toLowerCase();
      active = -1;
      if (!q) { results.innerHTML = ""; box.classList.remove("open"); return; }
      load().then(function (data) {
        var words = q.split(/\s+/).filter(Boolean);
        var scored = [];
        data.forEach(function (e) {
          var hay = (e.t + " " + e.h + " " + e.x).toLowerCase();
          if (!words.every(function (w) { return hay.indexOf(w) >= 0; })) return;
          var head = (e.t + " " + e.h).toLowerCase();
          var score = words.reduce(function (s, w) { return s + (head.indexOf(w) >= 0 ? 10 : 1); }, 0);
          scored.push({ e: e, s: score });
        });
        scored.sort(function (a, b) { return b.s - a.s; });
        var top = scored.slice(0, 8);
        if (!top.length) {
          results.innerHTML = '<div class="search-empty">No results for “' + esc(q) + '”</div>';
        } else {
          results.innerHTML = top.map(function (r) {
            var e = r.e;
            var title = e.h ? esc(e.t) + " › " + mark(e.h, words) : mark(e.t, words);
            return '<a class="search-hit" href="' + root + e.u + '"><b>' + title + "</b><span>" + mark(snippet(e.x, words), words) + "</span></a>";
          }).join("");
        }
        box.classList.add("open");
      });
    };
    var hits = function () { return Array.prototype.slice.call(results.querySelectorAll(".search-hit")); };
    input.addEventListener("focus", load);
    input.addEventListener("input", render);
    input.addEventListener("keydown", function (ev) {
      var list = hits();
      if (ev.key === "ArrowDown" || ev.key === "ArrowUp") {
        ev.preventDefault();
        if (!list.length) return;
        active = (active + (ev.key === "ArrowDown" ? 1 : -1) + list.length) % list.length;
        list.forEach(function (a, i) { a.classList.toggle("active", i === active); });
      } else if (ev.key === "Enter") {
        var target = list[active >= 0 ? active : 0];
        if (target) window.location.href = target.getAttribute("href");
      } else if (ev.key === "Escape") {
        input.value = ""; render(); input.blur();
      }
    });
    document.addEventListener("click", function (ev) {
      if (!box.contains(ev.target)) box.classList.remove("open");
    });
    document.addEventListener("keydown", function (ev) {
      if (ev.key === "/" && document.activeElement !== input && !/input|textarea/i.test(document.activeElement.tagName)) {
        ev.preventDefault();
        input.focus();
      }
    });
  }

  // Highlight the current section in "On this page".
  var links = Array.prototype.slice.call(document.querySelectorAll(".toc a"));
  if (!links.length || !("IntersectionObserver" in window)) return;
  var byId = {};
  links.forEach(function (a) { byId[a.getAttribute("href").slice(1)] = a; });
  var observer = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      if (entry.isIntersecting) {
        links.forEach(function (a) { a.classList.remove("active"); });
        var link = byId[entry.target.id];
        if (link) link.classList.add("active");
      }
    });
  }, { rootMargin: "-70px 0px -70% 0px" });
  Object.keys(byId).forEach(function (id) {
    var el = document.getElementById(id);
    if (el) observer.observe(el);
  });
})();
