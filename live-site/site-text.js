/* Fills the page with the text from the Google Sheet. */
(function () {
  var root = document.documentElement;
  var URL = String(window.SITE_TEXT_URL || "").trim();
  var KEY = "siteText:" + URL;
  function reveal() { root.classList.remove("cms-wait"); }

  function parseCSV(s) {
    var rows = [], row = [], f = "", q = false;
    for (var i = 0; i < s.length; i++) {
      var c = s[i];
      if (q) {
        if (c === '"') { if (s[i + 1] === '"') { f += '"'; i++; } else q = false; }
        else f += c;
      } else if (c === '"') q = true;
      else if (c === ",") { row.push(f); f = ""; }
      else if (c === "\n" || c === "\r") {
        if (c === "\r" && s[i + 1] === "\n") i++;
        row.push(f); rows.push(row); row = []; f = "";
      } else f += c;
    }
    if (f !== "" || row.length) { row.push(f); rows.push(row); }
    return rows;
  }

  function toRows(table) {
    var h = -1, col = {};
    for (var i = 0; i < table.length && h < 0; i++) {
      for (var j = 0; j < table[i].length; j++) if (/^\s*code/i.test(table[i][j])) { h = i; break; }
    }
    if (h < 0) return [];
    table[h].forEach(function (name, j) {
      name = name.trim().toLowerCase();
      if (/^code/.test(name)) col.code = j;
      else if (name === "text") col.text = j;
      else if (/^more/.test(name)) col.more = j;
      else if (/^link/.test(name)) col.link = j;
    });
    return table.slice(h + 1).map(function (r) {
      function g(k) { return col[k] == null ? "" : String(r[col[k]] || "").replace(/\r/g, ""); }
      return { code: g("code").trim(), text: g("text"), more: g("more"), link: g("link").trim() };
    }).filter(function (r) { return r.code; });
  }

  function esc(s) { return s.replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function smart(s) {
    return s.replace(/(\w)'(\w)/g, "$1\u2019$2").replace(/(^|[\s(\[\u2014-])'/g, "$1\u2018").replace(/'/g, "\u2019")
            .replace(/(^|[\s(\[\u2014-])"/g, "$1\u201C").replace(/"/g, "\u201D").replace(/\.\.\./g, "\u2026");
  }
  function inline(s, acc) {
    s = esc(smart(String(s || "").trim()));
    s = s.replace(/\*([^*\n]+)\*/g, '<span class="' + (acc || "acc") + '">$1</span>');
    s = s.replace(/\[([^\]\n]+)\]/g, '<span class="new">$1</span>');
    return s.replace(/\s*\n+\s*/g, "<br>");
  }
  function paras(s) {
    return String(s || "").split(/\n+/).map(function (p) { return p.trim(); }).filter(Boolean)
      .map(function (p) { return "<p>" + inline(p) + "</p>"; }).join("");
  }
  // "Are You Looking To" boxes: *script*, CAPITALS = small spaced letters, the rest plain
  function grid(s) {
    var out = [], parts = smart(String(s || "").trim()).split(/\*([^*]+)\*/);
    parts.forEach(function (p, i) {
      if (i % 2) { out.push(["s", p.trim()]); return; }
      var words = p.trim().split(/\s+/).filter(Boolean), run = null;
      words.forEach(function (w) {
        var letters = w.replace(/[^A-Za-z]/g, "");
        var type = letters.length > 1 ? (w === w.toUpperCase() ? "c" : "p") : null;
        if (!run || (type && type !== run[0])) { run = [type || "p", w]; out.push(run); }
        else run[1] += " " + w;
      });
    });
    return out.filter(function (r) { return r[1]; }).map(function (r) {
      return '<span class="' + (r[0] === "s" ? "s" : r[0] === "c" ? "c" : "t") + '">' + esc(r[1]) + "</span>";
    }).join("");
  }
  function safeHref(u) {
    u = String(u || "").trim();
    if (!u) return "";
    if (/^(https?:|mailto:|tel:|#)/i.test(u)) return u;
    if (/^[\w.-]+\.[a-z]{2,}(\/.*)?$/i.test(u)) return "https://" + u;
    return "";
  }
  function linkFor(kind, t) {
    t = t.trim();
    if (kind === "mail") return "mailto:" + t;
    if (kind === "tel") { var d = t.replace(/[^\d+]/g, ""); if (/^\d{10}$/.test(d)) d = "+1" + d; return "tel:" + d; }
    return safeHref(t);
  }

  function apply(rows) {
    if (!rows.length) return;
    var one = {}, many = {};
    rows.forEach(function (r) { (many[r.code] = many[r.code] || []).push(r); if (!(r.code in one)) one[r.code] = r; });
    var all = function (sel, fn) { Array.prototype.forEach.call(document.querySelectorAll(sel), fn); };

    if (one["meta.title"]) document.title = smart(one["meta.title"].text.trim());
    all("[data-k]", function (el) {
      if (el.tagName === "TITLE") return;
      var r = one[el.getAttribute("data-k")]; if (!r) return;
      var t = r.text || "";
      el.hidden = !t.trim();
      var html = el.getAttribute("data-f") === "p" ? paras(t) : inline(t);
      if (el.classList.contains("script")) html = html.replace(/\u2019/g, '<span class="apo">\u2019</span>');
      el.innerHTML = html;
      var kind = el.getAttribute("data-link");
      if (kind) el.href = linkFor(kind, t);
    });
    all("[data-k-href]", function (el) { var r = one[el.getAttribute("data-k-href")]; var h = r && safeHref(r.link); if (h) el.href = h; });
    all("[data-k-more]", function (el) { var r = one[el.getAttribute("data-k-more")]; if (r) el.innerHTML = inline(r.more); });
    all("[data-k-content]", function (el) { var r = one[el.getAttribute("data-k-content")]; if (r) el.setAttribute("content", smart(r.text.trim())); });
    all("[data-k-ph]", function (el) { var r = one[el.getAttribute("data-k-ph")]; if (r) el.placeholder = smart(r.text.trim()); });
    all("[data-mail]", function (el) { var r = one[el.getAttribute("data-mail")]; if (r && r.text.trim()) el.href = "mailto:" + r.text.trim(); });

    all("[data-list]", function (box) {
      var items = many[box.getAttribute("data-list")]; if (!items || !items.length) return;
      var max = +box.getAttribute("data-max") || items.length;
      items = items.filter(function (r) { return r.text.trim(); }).slice(0, max);
      var tpl = box.querySelector("template"); if (!tpl) return;
      Array.prototype.slice.call(box.children).forEach(function (n) { if (n !== tpl) box.removeChild(n); });
      var cls = (box.getAttribute("data-cls") || "").split("|"), sw = (box.getAttribute("data-sw") || "").split("|");
      items.forEach(function (r, i) {
        var n = tpl.content.firstElementChild.cloneNode(true);
        if (box.hasAttribute("data-cls")) {
          n.className = "g" + (i + 1) + " " + cls[i % cls.length];
          var a = n.querySelector(".art"); if (a) a.className = "art art-swatch-" + sw[i % sw.length];
        }
        Array.prototype.forEach.call(n.querySelectorAll("[data-t]"), function (x) {
          var t = x.getAttribute("data-t");
          if (t === "text") x.innerHTML = inline(r.text);
          else if (t === "grid") x.innerHTML = grid(r.text);
          else if (t === "more") { x.innerHTML = inline(r.more); x.hidden = !r.more.trim(); }
          if (x.hasAttribute("data-href")) { var h = safeHref(r.link); if (h) x.href = h; else x.removeAttribute("href"); }
          x.removeAttribute("data-t");
        });
        box.appendChild(n);
      });
    });

    // Leadership Lens sign-up: posts to the Mailchimp list in the button's Link cell
    var form = document.getElementById("lens-form"), btn = one["lens.btn"];
    if (form && btn) {
      var link = safeHref(btn.link), m = link.match(/^(https:\/\/[\w.-]+\.list-manage\.com)\/subscribe(?:\/post)?\?(.*)$/i);
      var trap = form.querySelector(".hp-field input");
      if (m) {
        form.action = m[1] + "/subscribe/post?" + m[2];
        var u = (m[2].match(/(?:^|&(?:amp;)?)u=([^&]+)/) || [])[1], id = (m[2].match(/(?:^|&(?:amp;)?)id=([^&]+)/) || [])[1];
        if (trap && u && id) trap.name = "b_" + u + "_" + id;
      } else if (link) { form.action = link; form.method = "get"; }
    }
  }

  function run(csv) { try { apply(toRows(parseCSV(csv))); } catch (e) { if (window.console) console.warn("Website text:", e); } }

  if (window.__SITE_TEXT__) { run(window.__SITE_TEXT__); reveal(); return; }   // used when the site is built
  if (!URL) { reveal(); return; }
  var cached = null;
  try { cached = localStorage.getItem(KEY); } catch (e) {}
  if (cached) { run(cached); reveal(); }
  var timer = setTimeout(reveal, 1200);
  fetch(URL, { cache: "no-store" })
    .then(function (r) { if (!r.ok) throw new Error(r.status); return r.text(); })
    .then(function (csv) {
      if (csv !== cached && toRows(parseCSV(csv)).length) {
        run(csv);
        try { localStorage.setItem(KEY, csv); } catch (e) {}
      }
    })
    .catch(function () {})
    .then(function () { clearTimeout(timer); reveal(); });
})();
