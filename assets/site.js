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
