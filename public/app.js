/* דוד הנדימן - פתרונות לבית | אינטראקציות האתר */
(function () {
  "use strict";
  var root = document.documentElement;
  var store = {
    get: function (k) { try { return localStorage.getItem(k); } catch (e) { return null; } },
    set: function (k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  };

  /* ---------- ערכת נושא ---------- */
  var themeBtn = document.querySelector("[data-theme-toggle]");
  function syncThemeBtn() {
    if (!themeBtn) return;
    var dark = root.getAttribute("data-theme") === "dark";
    themeBtn.setAttribute("aria-pressed", String(dark));
    themeBtn.setAttribute("aria-label", dark ? "מעבר למצב בהיר" : "מעבר למצב כהה");
    var sun = themeBtn.querySelector(".icon-sun");
    var moon = themeBtn.querySelector(".icon-moon");
    if (sun) sun.style.display = dark ? "" : "none";
    if (moon) moon.style.display = dark ? "none" : "";
  }
  if (themeBtn) {
    themeBtn.addEventListener("click", function () {
      var next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
      root.setAttribute("data-theme", next);
      store.set("david-theme", next);
      syncThemeBtn();
    });
    syncThemeBtn();
  }

  /* ---------- כותרת דביקה ---------- */
  var header = document.querySelector(".site-header");
  if (header) {
    var onScroll = function () { header.classList.toggle("scrolled", window.scrollY > 8); };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  /* ---------- מגירת תפריט + לכידת פוקוס ---------- */
  var menuBtn = document.querySelector("[data-menu-open]");
  var drawer = document.getElementById("drawer");
  var backdrop = document.querySelector(".drawer-backdrop");
  var lastFocus = null;

  function focusables(container) {
    return Array.prototype.slice.call(
      container.querySelectorAll('a[href],button:not([disabled]),input,select,textarea,[tabindex]:not([tabindex="-1"])')
    ).filter(function (el) { return el.offsetParent !== null || el === document.activeElement; });
  }
  function trapTab(container, e) {
    var items = focusables(container);
    if (!items.length) return;
    var first = items[0], last = items[items.length - 1];
    if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
    else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
  }
  function openDrawer() {
    if (!drawer) return;
    lastFocus = document.activeElement;
    drawer.classList.add("open");
    drawer.removeAttribute("hidden");
    if (backdrop) backdrop.classList.add("open");
    if (menuBtn) menuBtn.setAttribute("aria-expanded", "true");
    document.body.style.overflow = "hidden";
    var closeBtn = drawer.querySelector("[data-menu-close]");
    if (closeBtn) closeBtn.focus();
  }
  function closeDrawer() {
    if (!drawer) return;
    drawer.classList.remove("open");
    if (backdrop) backdrop.classList.remove("open");
    if (menuBtn) menuBtn.setAttribute("aria-expanded", "false");
    document.body.style.overflow = "";
    window.setTimeout(function () { if (!drawer.classList.contains("open")) drawer.setAttribute("hidden", ""); }, 320);
    if (lastFocus) lastFocus.focus();
  }
  if (menuBtn && drawer) {
    menuBtn.addEventListener("click", openDrawer);
    drawer.querySelector("[data-menu-close]").addEventListener("click", closeDrawer);
    if (backdrop) backdrop.addEventListener("click", closeDrawer);
    drawer.addEventListener("keydown", function (e) {
      if (e.key === "Escape") closeDrawer();
      if (e.key === "Tab") trapTab(drawer, e);
    });
    drawer.querySelectorAll("a").forEach(function (a) { a.addEventListener("click", closeDrawer); });
  }

  /* ---------- כלי נגישות ---------- */
  var a11yBtn = document.querySelector("[data-a11y-open]");
  var a11yPanel = document.getElementById("a11y-panel");
  var fontScale = parseFloat(store.get("david-font-scale") || "1") || 1;
  function applyFontScale() {
    root.style.setProperty("--font-scale", String(fontScale));
    store.set("david-font-scale", String(fontScale));
  }
  applyFontScale();
  function applyPref(name, attr, value) {
    if (value) root.setAttribute(attr, value); else root.removeAttribute(attr);
    store.set(name, value || "");
    syncA11yButtons();
  }
  function syncA11yButtons() {
    if (!a11yPanel) return;
    a11yPanel.querySelectorAll("[data-a11y-toggle]").forEach(function (btn) {
      var attr = btn.getAttribute("data-a11y-toggle");
      var val = btn.getAttribute("data-a11y-value");
      btn.setAttribute("aria-pressed", String(root.getAttribute(attr) === val));
    });
  }
  if (store.get("david-contrast") === "high") root.setAttribute("data-contrast", "high");
  if (store.get("david-underline") === "on") root.setAttribute("data-underline", "on");
  if (store.get("david-motion") === "reduced") root.setAttribute("data-motion", "reduced");

  if (a11yBtn && a11yPanel) {
    syncA11yButtons();
    a11yBtn.addEventListener("click", function () {
      var open = a11yPanel.hasAttribute("hidden");
      if (open) {
        a11yPanel.removeAttribute("hidden");
        a11yBtn.setAttribute("aria-expanded", "true");
        var first = a11yPanel.querySelector("button");
        if (first) first.focus();
      } else {
        a11yPanel.setAttribute("hidden", "");
        a11yBtn.setAttribute("aria-expanded", "false");
      }
    });
    a11yPanel.querySelector("[data-a11y-close]").addEventListener("click", function () {
      a11yPanel.setAttribute("hidden", "");
      a11yBtn.setAttribute("aria-expanded", "false");
      a11yBtn.focus();
    });
    a11yPanel.addEventListener("keydown", function (e) {
      if (e.key === "Escape") {
        a11yPanel.setAttribute("hidden", "");
        a11yBtn.setAttribute("aria-expanded", "false");
        a11yBtn.focus();
      }
      if (e.key === "Tab") trapTab(a11yPanel, e);
    });
    document.addEventListener("click", function (e) {
      if (!a11yPanel.hasAttribute("hidden") && !a11yPanel.contains(e.target) && !a11yBtn.contains(e.target)) {
        a11yPanel.setAttribute("hidden", "");
        a11yBtn.setAttribute("aria-expanded", "false");
      }
    });
    a11yPanel.querySelector("[data-font-inc]").addEventListener("click", function () {
      fontScale = Math.min(1.3, Math.round((fontScale + 0.1) * 10) / 10); applyFontScale();
    });
    a11yPanel.querySelector("[data-font-dec]").addEventListener("click", function () {
      fontScale = Math.max(0.9, Math.round((fontScale - 0.1) * 10) / 10); applyFontScale();
    });
    a11yPanel.querySelector("[data-font-reset]").addEventListener("click", function () {
      fontScale = 1; applyFontScale();
    });
    a11yPanel.querySelectorAll("[data-a11y-toggle]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var attr = btn.getAttribute("data-a11y-toggle");
        var val = btn.getAttribute("data-a11y-value");
        var name = "david-" + attr.replace("data-", "");
        applyPref(name, attr, root.getAttribute(attr) === val ? "" : val);
      });
    });
  }

  /* ---------- חיפוש שירות ---------- */
  var searchInput = document.getElementById("service-search");
  var searchResults = document.getElementById("search-results");
  var searchStatus = document.getElementById("search-status");
  if (searchInput && searchResults) {
    var items = Array.prototype.slice.call(searchResults.querySelectorAll("li[data-keywords]"));
    var activeIndex = -1;
    function visibleItems() { return items.filter(function (li) { return !li.hidden; }); }
    function setActive(i) {
      var vis = visibleItems();
      activeIndex = i;
      items.forEach(function (li) { li.querySelector("a").classList.remove("active"); });
      if (i >= 0 && vis[i]) {
        vis[i].querySelector("a").classList.add("active");
        searchInput.setAttribute("aria-activedescendant", vis[i].querySelector("a").id);
      } else {
        searchInput.removeAttribute("aria-activedescendant");
      }
    }
    function filter() {
      var q = searchInput.value.trim();
      var count = 0;
      items.forEach(function (li) {
        var match = !q || li.getAttribute("data-keywords").indexOf(q) !== -1 ||
          li.textContent.indexOf(q) !== -1;
        li.hidden = !match;
        if (match) count++;
      });
      var noResult = searchResults.querySelector(".no-result");
      if (noResult) noResult.hidden = count > 0;
      searchResults.hidden = false;
      searchInput.setAttribute("aria-expanded", "true");
      if (searchStatus) {
        searchStatus.textContent = q
          ? (count ? "נמצאו " + count + " שירותים מתאימים" : "לא נמצא שירות מתאים. אפשר להתקשר או לשלוח וואטסאפ.")
          : "";
      }
      setActive(-1);
    }
    function closeResults() {
      searchResults.hidden = true;
      searchInput.setAttribute("aria-expanded", "false");
      setActive(-1);
    }
    searchInput.addEventListener("input", filter);
    searchInput.addEventListener("focus", function () { if (searchInput.value.trim()) filter(); });
    searchInput.addEventListener("keydown", function (e) {
      var vis = visibleItems();
      if (e.key === "ArrowDown") { e.preventDefault(); if (searchResults.hidden) filter(); setActive(Math.min(vis.length - 1, activeIndex + 1)); }
      else if (e.key === "ArrowUp") { e.preventDefault(); setActive(Math.max(-1, activeIndex - 1)); }
      else if (e.key === "Enter" && activeIndex >= 0 && vis[activeIndex]) {
        e.preventDefault(); window.location.href = vis[activeIndex].querySelector("a").href;
      } else if (e.key === "Escape") { closeResults(); }
    });
    document.addEventListener("click", function (e) {
      if (!searchResults.contains(e.target) && e.target !== searchInput) closeResults();
    });
  }

  /* ---------- לפני / אחרי ---------- */
  document.querySelectorAll(".ba").forEach(function (ba) {
    var range = ba.querySelector('input[type="range"]');
    if (!range) return;
    function update() { ba.style.setProperty("--pos", range.value + "%"); }
    range.addEventListener("input", update);
    update();
  });

  /* ---------- סרטונים: עצירת האחר ---------- */
  var videos = document.querySelectorAll("video");
  videos.forEach(function (v) {
    v.addEventListener("play", function () {
      videos.forEach(function (other) { if (other !== v && !other.paused) other.pause(); });
    });
  });

  /* ---------- אנימציית כניסה ---------- */
  var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches ||
    root.getAttribute("data-motion") === "reduced";
  var revealEls = document.querySelectorAll(".reveal");
  if (reduced || !("IntersectionObserver" in window)) {
    revealEls.forEach(function (el) { el.classList.add("in"); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) { entry.target.classList.add("in"); io.unobserve(entry.target); }
      });
    }, { threshold: 0.12 });
    revealEls.forEach(function (el) { io.observe(el); });
  }

  /* ---------- טופס הצעת מחיר לוואטסאפ ---------- */
  var form = document.getElementById("quote-form");
  if (form) {
    var errorsBox = document.getElementById("form-errors");
    function setError(field, message) {
      var err = document.getElementById(field.id + "-error");
      if (err) err.textContent = message || "";
      if (message) field.setAttribute("aria-invalid", "true");
      else field.removeAttribute("aria-invalid");
      return !message;
    }
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var name = form.elements["name"];
      var city = form.elements["city"];
      var service = form.elements["service"];
      var desc = form.elements["description"];
      var time = form.elements["preferred-time"];
      var phone = form.elements["phone"];
      var consent = form.elements["consent"];
      var problems = [];

      if (!name.value.trim()) { setError(name, "נא למלא שם."); problems.push(name); } else setError(name, "");
      if (!city.value.trim()) { setError(city, "נא למלא עיר או אזור."); problems.push(city); } else setError(city, "");
      if (!service.value) { setError(service, "נא לבחור שירות."); problems.push(service); } else setError(service, "");
      if (desc.value.trim().length < 5) { setError(desc, "נא לתאר בקצרה את העבודה."); problems.push(desc); } else setError(desc, "");
      if (phone.value.trim() && !/^[0-9+\-\s]{9,15}$/.test(phone.value.trim())) {
        setError(phone, "מספר הטלפון לא נראה תקין."); problems.push(phone);
      } else setError(phone, "");
      if (!consent.checked) { setError(consent, "כדי לשלוח את הפנייה צריך לאשר את מדיניות הפרטיות."); problems.push(consent); }
      else setError(consent, "");

      if (problems.length) {
        errorsBox.hidden = false;
        errorsBox.textContent = "יש " + problems.length + " שדות שצריך להשלים או לתקן לפני השליחה.";
        problems[0].focus();
        return;
      }
      errorsBox.hidden = true;

      var lines = [
        "שלום דוד, אשמח להצעת מחיר.",
        "שם: " + name.value.trim(),
        "עיר/אזור: " + city.value.trim(),
        "שירות: " + service.value,
        "תיאור העבודה: " + desc.value.trim()
      ];
      if (time.value) lines.push("זמן מועדף: " + time.value);
      if (phone.value.trim()) lines.push("טלפון לחזרה: " + phone.value.trim());
      var url = "https://wa.me/972552953906?text=" + encodeURIComponent(lines.join("\n"));
      window.open(url, "_blank", "noopener");
      errorsBox.hidden = false;
      errorsBox.style.borderColor = "var(--teal)";
      errorsBox.style.color = "var(--teal)";
      errorsBox.textContent = "וואטסאפ נפתח עם פרטי הפנייה. אם החלון לא נפתח, אפשר להתקשר ל-055-295-3906.";
    });
    form.querySelectorAll("input,select,textarea").forEach(function (field) {
      field.addEventListener("input", function () { setError(field, ""); });
      field.addEventListener("change", function () { setError(field, ""); });
    });
  }

  /* ---------- שנה נוכחית ---------- */
  document.querySelectorAll("[data-year]").forEach(function (el) {
    el.textContent = String(new Date().getFullYear());
  });
})();
