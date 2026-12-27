/* Blasting Intelligence desktop: downloads inside the native window.
 *
 * In a browser, report PDFs open in a new tab and CSV/LAS/PLY exports are saved by the browser. A desktop
 * webview has no tabs, and an external browser would not carry the session cookie, so links to the API that
 * open a new tab or download a file are fetched here (with the session) and handed to the desktop process,
 * which shows a save dialog or opens the file with the system viewer.
 */
(function () {
  if (window.__biDesktopBridge) return;
  window.__biDesktopBridge = true;

  function fileName(res, url, fallback) {
    const cd = res.headers.get("Content-Disposition") || "";
    const star = /filename\*=UTF-8''([^;]+)/i.exec(cd);
    if (star) return decodeURIComponent(star[1]);
    const plain = /filename="?([^";]+)"?/i.exec(cd);
    if (plain) return plain[1];
    if (fallback) return fallback;
    try { return decodeURIComponent(new URL(url, location.href).pathname.split("/").pop()) || "download"; }
    catch (e) { return "download"; }
  }

  function toBase64(blob) {
    return new Promise((resolve, reject) => {
      const r = new FileReader();
      r.onload = () => resolve(String(r.result).split(",", 2)[1] || "");
      r.onerror = () => reject(r.error);
      r.readAsDataURL(blob);
    });
  }

  function notify(text, error) {
    const n = document.createElement("div");
    n.textContent = text;
    n.setAttribute("role", "status");
    n.style.cssText = "position:fixed;right:16px;bottom:16px;z-index:99999;max-width:420px;padding:10px 14px;" +
      "border-radius:6px;font:13px system-ui,sans-serif;box-shadow:0 4px 18px rgba(0,0,0,.35);color:#fff;" +
      "background:" + (error ? "#9b2c2c" : "#1f2a3d") + ";border:1px solid " + (error ? "#e05252" : "#e8742c");
    document.body.appendChild(n);
    setTimeout(() => n.remove(), error ? 9000 : 5000);
  }

  async function hand(url, suggested, openAfter) {
    const busy = document.documentElement.style.cursor;
    document.documentElement.style.cursor = "progress";
    try {
      const res = await fetch(url, { credentials: "include" });
      if (!res.ok) throw new Error(res.status + " " + res.statusText);
      const name = fileName(res, url, suggested);
      const data = await toBase64(await res.blob());
      const out = await window.pywebview.api.save_file(name, data, !!openAfter);
      if (out && out.error) notify(out.error, true);
      else if (out && out.path) notify(out.message || out.path, false);
    } catch (e) {
      notify("Download failed: " + (e && e.message ? e.message : e), true);
    } finally {
      document.documentElement.style.cursor = busy;
    }
  }

  document.addEventListener("click", function (ev) {
    if (ev.defaultPrevented || ev.button !== 0) return;
    const a = ev.target && ev.target.closest ? ev.target.closest("a[href]") : null;
    if (!a || !window.pywebview || !window.pywebview.api) return;
    const href = a.getAttribute("href") || "";
    const blob = href.startsWith("blob:");
    let sameOriginApi = false;
    try {
      const u = new URL(href, location.href);
      sameOriginApi = u.origin === location.origin && u.pathname.startsWith("/api/");
    } catch (e) { /* not a URL */ }
    const download = a.hasAttribute("download");
    const newTab = a.target === "_blank";
    if (!(blob || (sameOriginApi && (download || newTab)))) return; // ordinary links: unchanged
    ev.preventDefault();
    ev.stopPropagation();
    // A link that opens in a new tab is something to look at (a PDF report, a photo): open it with the system
    // viewer. A download link (CSV, LAS, PLY, OBJ export) asks where to save it.
    hand(a.href, a.getAttribute("download") || "", newTab && !download);
  }, true);
})();
