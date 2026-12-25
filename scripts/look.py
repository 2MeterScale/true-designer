#!/usr/bin/env python3
"""Take pictures of pages, lay them side by side, measure the floor.

  look.py lineup out.png mine.html https://example.com other.png ...
        first screens at phone size on one sheet, and a small table to compare them
  look.py sheet  out.png photo1.jpg photo2.jpg ...
        every picture you hold on one sheet, each with its size in pixels
  look.py shot   out.png page.html
        one screen of one page
  look.py floor  page.html
        what is broken, at 360, 390 and 1440 wide

Options
  --size 390x844   the screen (lineup, shot, floor)
  --screens 2      how many screens from the top (lineup)
  --scroll 844     start this far down (shot)
  --full           the whole page (shot)
  --per-row 6      how many in a row (lineup, sheet)
  --blind          mixed order, letters instead of names; the key goes to out.key.txt (lineup)

A line-up also saves every screen by itself in the folder out-screens/. Use those files the
next time instead of opening the same pages again:
  look.py lineup now.png best-screens/*.png mine.html

Needs Python 3.8 and a Chromium-family browser; LOOK_BROWSER=/path/to/it chooses one.
On other people's pages nothing is pressed, accepted or sent. Cookie and newsletter
windows are only hidden, in this browser.
"""
import argparse
import base64
import glob
import json
import os
import random
import re
import shutil
import socket
import struct
import subprocess
import sys
import tempfile
import time
import urllib.parse
import urllib.request
from pathlib import Path

PHONE = ("Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 "
         "(KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1")
PICTURES = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".avif"}
PHONE_WIDTH = 600          # narrower than this is treated as a phone
SHEET_WIDTH = 2400
LOAD_SECONDS = 15
PATIENCE = 30              # seconds a page may keep one question unanswered


# ---------------------------------------------------------------- the browser

def find_browser():
    chosen = os.environ.get("LOOK_BROWSER")
    if chosen:
        return chosen
    home = str(Path.home())
    patterns = [
        home + "/Library/Caches/ms-playwright/chromium_headless_shell-*/*/*headless*shell",
        home + "/.cache/ms-playwright/chromium_headless_shell-*/*/*headless*shell",
        home + "/AppData/Local/ms-playwright/chromium_headless_shell-*/*/*headless*shell.exe",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
        "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
        "C:/Program Files/Google/Chrome/Application/chrome.exe",
        "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe",
        home + "/.cache/ms-playwright/chromium-*/*/chrome",
    ]
    for pattern in patterns:
        found = [p for p in sorted(glob.glob(pattern)) if os.path.isfile(p)]
        if found:
            return found[-1]
    for name in ("google-chrome", "chromium", "chromium-browser", "brave-browser", "microsoft-edge"):
        if shutil.which(name):
            return shutil.which(name)
    sys.exit("No Chromium-family browser found. Install one, or set LOOK_BROWSER=/path/to/it.")


class Socket:
    """The few lines of WebSocket that the browser's debugging port needs."""

    def __init__(self, url):
        parts = urllib.parse.urlparse(url)
        self.sock = socket.create_connection((parts.hostname, parts.port), timeout=PATIENCE)
        key = base64.b64encode(os.urandom(16)).decode()
        self.sock.sendall((f"GET {parts.path} HTTP/1.1\r\nHost: {parts.hostname}:{parts.port}\r\n"
                           "Upgrade: websocket\r\nConnection: Upgrade\r\n"
                           f"Sec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n").encode())
        self.buffer = bytearray()
        while b"\r\n\r\n" not in self.buffer:
            self._more()
        end = self.buffer.index(b"\r\n\r\n") + 4
        if b" 101 " not in self.buffer[:end]:
            raise ConnectionError("the browser refused the debugging connection")
        del self.buffer[:end]

    def _more(self):
        data = self.sock.recv(1 << 20)
        if not data:
            raise ConnectionError("the browser closed the connection")
        self.buffer += data

    def _take(self, count):
        while len(self.buffer) < count:
            self._more()
        data = bytes(self.buffer[:count])
        del self.buffer[:count]
        return data

    def send(self, text):
        data, mask = text.encode(), os.urandom(4)
        size = len(data)
        head = (bytes([0x81, 0x80 | size]) if size < 126 else
                bytes([0x81, 0xFE]) + struct.pack(">H", size) if size < 65536 else
                bytes([0x81, 0xFF]) + struct.pack(">Q", size))
        veil = (mask * (size // 4 + 1))[:size]
        masked = (int.from_bytes(data, "big") ^ int.from_bytes(veil, "big")).to_bytes(size, "big")
        self.sock.sendall(head + mask + masked)

    def receive(self):
        message = b""
        while True:
            first, second = self._take(2)
            size = second & 0x7F
            if size == 126:
                size = struct.unpack(">H", self._take(2))[0]
            elif size == 127:
                size = struct.unpack(">Q", self._take(8))[0]
            data = self._take(size)
            if first & 0x0F in (0x0, 0x1, 0x2):
                message += data
                if first & 0x80:
                    return message.decode("utf-8", "replace")
            elif first & 0x0F == 0x8:
                raise ConnectionError("the browser closed the connection")


class Browser:
    def __enter__(self):
        self.home = tempfile.mkdtemp(prefix="look-")
        self.process = subprocess.Popen(
            [find_browser(), "--headless", "--remote-debugging-port=0", f"--user-data-dir={self.home}/profile",
             "--no-first-run", "--no-default-browser-check", "--hide-scrollbars", "--mute-audio",
             "--disable-gpu", "--force-color-profile=srgb", "--allow-file-access-from-files", "about:blank"],
            stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True, errors="replace")
        address = None
        for line in self.process.stderr:
            found = re.search(r"DevTools listening on (ws://\S+)", line)
            if found:
                address = found.group(1)
                break
        if not address:
            raise RuntimeError("The browser did not start. Try another one with LOOK_BROWSER=...")
        self.socket, self.count, self.events = Socket(address), 0, []
        return self

    def __exit__(self, *_):
        self.process.terminate()
        try:
            self.process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            self.process.kill()
            self.process.wait()
        shutil.rmtree(self.home, ignore_errors=True)

    def call(self, method, params=None, session=None):
        self.count += 1
        number = self.count
        message = {"id": number, "method": method, "params": params or {}}
        if session:
            message["sessionId"] = session
        self.socket.send(json.dumps(message))
        while True:
            answer = json.loads(self.socket.receive())
            if answer.get("id") == number:
                if "error" in answer:
                    raise RuntimeError(f"{method}: {answer['error'].get('message')}")
                return answer.get("result", {})
            if "method" in answer:
                self.events = self.events[-200:] + [answer]


class Page:
    def __init__(self, browser, size, scale=2):
        self.browser, self.size = browser, size
        self.target = browser.call("Target.createTarget", {"url": "about:blank"})["targetId"]
        self.session = browser.call("Target.attachToTarget",
                                    {"targetId": self.target, "flatten": True})["sessionId"]
        self.resize(size, scale)
        if size[0] < PHONE_WIDTH:
            self.call("Emulation.setUserAgentOverride", {"userAgent": PHONE})
            self.call("Emulation.setTouchEmulationEnabled", {"enabled": True})

    def call(self, method, params=None):
        return self.browser.call(method, params, self.session)

    def resize(self, size, scale):
        self.call("Emulation.setDeviceMetricsOverride", {
            "width": size[0], "height": size[1], "deviceScaleFactor": scale, "mobile": size[0] < PHONE_WIDTH})

    def run(self, code):
        result = self.call("Runtime.evaluate",
                           {"expression": code, "returnByValue": True, "awaitPromise": True, "timeout": 60000})
        if "exceptionDetails" in result:
            raise RuntimeError(result["exceptionDetails"].get("exception", {}).get("description", "script failed"))
        return result["result"].get("value")

    def go(self, address):
        self.address = address
        failed = self.call("Page.navigate", {"url": address}).get("errorText")
        if failed:
            raise RuntimeError(f"cannot open {address}: {failed}")

    def settle(self):
        """Wait for the page, wake what loads on scrolling, clear what floats over it."""
        away = self.address.startswith("http")
        until = time.time() + LOAD_SECONDS
        while time.time() < until and self.run("document.readyState") != "complete":
            time.sleep(0.25)
        self.run("Promise.race([document.fonts.ready.then(() => 1), new Promise(r => setTimeout(r, 4000))])")
        time.sleep(2 if away else 0.2)
        for share in (0.5, 1, 1.5, 2, 3, 4):
            self.scroll(f"innerHeight * {share}", 0.25 if away else 0.05)
        self.scroll(0)
        if away:
            if self.run(GUARDED):           # its owner wants people only: respect that
                raise RuntimeError("the site asks whether a person is looking; open it yourself if you need it")
            self.run(CLEAR)
            time.sleep(1.2)
            self.run(CLEAR)
        time.sleep(0.3)

    def scroll(self, top, wait=0.0):
        self.run(f"scrollTo({{top: {top}, behavior: 'instant'}})")
        time.sleep(wait)

    def picture(self, full=False):
        self.call("Page.bringToFront")
        params = {"format": "png"}
        if full:
            box = self.call("Page.getLayoutMetrics")["cssContentSize"]
            params.update(captureBeyondViewport=True,
                          clip={"x": 0, "y": 0, "width": box["width"], "height": box["height"], "scale": 1})
        return base64.b64decode(self.call("Page.captureScreenshot", params)["data"])

    def close(self):
        self.browser.call("Target.closeTarget", {"targetId": self.target})


def address_of(name):
    if re.match(r"^(https?|file):", name):
        return name
    path = Path(name).resolve()
    if not path.exists():
        sys.exit(f"There is no {path}")
    return path.as_uri()


# ---------------------------------------------------------------- run inside the page

GUARDED = r"""/verify(ing)? (that )?you are (a )?human|security verification|just a moment|are you a robot|access denied/i
  .test(`${document.title} ${document.body.innerText.slice(0, 600)}`) && document.body.innerText.length < 1200"""

CLEAR = r"""(() => {
  const said = /cookie|consent|newsletter|subscri|sign[- ]?up|first order|shipping (country|to|in)|shopping in|(your|select|choose).{0,12}(country|region|location)|you are located|クッキー|同意|メールマガジン/i;
  const named = /cookie|consent|onetrust|klaviyo|popup|pop-up|modal|newsletter|geoloc|chat|intercom|didomi|usercentrics|iubenda|cmp|privy/i;
  const hide = (e) => e.style.setProperty('display', 'none', 'important');
  for (const e of document.querySelectorAll('body *')) {
    const s = getComputedStyle(e);
    if (s.display === 'none') continue;
    const name = `${e.id} ${e.getAttribute('class') || ''} ${e.getAttribute('aria-label') || ''}`;
    if (e.shadowRoot && said.test(e.shadowRoot.textContent || '')) { hide(e); continue; }
    if (e.tagName === 'IFRAME') { if (s.position === 'fixed' || named.test(`${name} ${e.src}`)) hide(e); continue; }
    const floats = s.position === 'fixed' || s.position === 'sticky' || e.tagName === 'DIALOG' || (s.position === 'absolute' && +s.zIndex > 90);
    if (!floats || /^(HEADER|NAV|MAIN)$/.test(e.tagName) || e.querySelector('header')) continue;
    const r = e.getBoundingClientRect(), words = (e.innerText || '').slice(0, 1500);
    const veil = r.width * r.height > innerWidth * innerHeight / 2 && !words.trim() && !e.querySelector('img,video,picture');
    const asks = r.width * r.height > innerWidth * innerHeight / 2 && e.querySelector('select,input:not([type=search])') && words.length < 400;
    if (veil || asks || named.test(name) || said.test(words)) hide(e);
  }
  for (const e of [document.documentElement, document.body]) e.style.setProperty('overflow', 'visible', 'important');
})()"""

SHOWN = r"""
  const seen = (e) => { const s = getComputedStyle(e); if (s.visibility !== 'visible' || s.display === 'none') return 0;
    let o = 1; for (let p = e; p; p = p.parentElement) { const c = getComputedStyle(p); o *= +c.opacity;
      if (c.overflow !== 'visible' && !/^(inline|contents)$/.test(c.display) && (p.clientWidth < 2 || p.clientHeight < 2)) return 0; } return o; };
  const texts = function* () { const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    while (w.nextNode()) { const n = w.currentNode, e = n.parentElement;
      if (n.textContent.trim() && e && !/^(SCRIPT|STYLE|NOSCRIPT|TEMPLATE|OPTION)$/.test(e.tagName)) yield [n, e]; } };
  const boxes = (n) => { const r = document.createRange(); r.selectNodeContents(n); return [...r.getClientRects()].filter((q) => q.width > 1 && q.height > 1); };
  const photos = () => [...document.querySelectorAll('img,video,canvas,svg,[style*="background"],section,div,a,header,figure')].filter((e) => {
    const r = e.getBoundingClientRect(); if (r.width < 90 || r.height < 90 || !seen(e)) return false;
    return /^(IMG|VIDEO|CANVAS|svg)$/.test(e.tagName) || /url\(/.test(getComputedStyle(e).backgroundImage); });
  const press = () => [...document.querySelectorAll('a[href],button,input:not([type=hidden]),select,textarea,summary,[role=button],[onclick]')].filter((e) => seen(e));
"""

# A small table for the line-up: what stands on the first screen, and what the letters are like further down.
COUNT = "(() => {" + SHOWN + r"""
  const H = innerHeight, W = innerWidth, on = (r) => r.top < H - 4 && r.bottom > 4 && r.left < W - 4 && r.right > 4;
  const pics = photos().map((e) => e.getBoundingClientRect()).filter((r) => on(r));
  const own = pics.filter((r, i) => !pics.some((q, j) => j < i && Math.abs(q.left - r.left) < 6 && Math.abs(q.top - r.top) < 6 && Math.abs(q.width - r.width) < 12));
  const lines = [], sizes = {}; let first = 0, all = 0, bold = 0;
  for (const [n, e] of texts()) { if (!seen(e)) continue; const b = boxes(n); if (!b.length || b[0].top > H * 5) continue;
    const s = getComputedStyle(e), c = n.textContent.replace(/\s+/g, ' ').trim().length, z = Math.round(parseFloat(s.fontSize));
    all += c; sizes[z] = (sizes[z] || 0) + c; if (+s.fontWeight >= 600) bold += c;
    if (on(b[0])) { first += c; lines.push(...b); } }
  const share = (r, q) => Math.min(r.bottom, q.bottom) - Math.max(r.top, q.top) > Math.min(r.height, q.height) * .5;
  const apart = (r, q) => q.left >= r.right - 4 || q.right <= r.left + 4;
  const beside = own.filter((r) => r.height > 120 && [...lines, ...own].some((q) => q !== r && share(r, q) && apart(r, q))).length;
  let covered = 0; for (let y = 5; y < H; y += 10) for (let x = 5; x < W; x += 10) if (own.some((r) => x > r.left && x < r.right && y > r.top && y < r.bottom)) covered++;
  return { pictures: own.length, share: Math.round(100 * covered / (Math.ceil((H - 5) / 10) * Math.ceil((W - 5) / 10))), beside, letters: first,
    press: press().filter((e) => on(e.getBoundingClientRect())).length, sizes: Object.values(sizes).filter((c) => c > all / 100).length, bold: all ? Math.round(100 * bold / all) : 0 };
})()"""

# The lines of letters on this screen, with their colour, before the letters are hidden and the ground behind them is measured.
LETTERS = "(() => {" + SHOWN + r"""
  const pen = document.createElement('canvas').getContext('2d', { willReadFrequently: true }), known = {};
  const rgba = (c) => known[c] ||= (pen.clearRect(0, 0, 1, 1), pen.fillStyle = c, pen.fillRect(0, 0, 1, 1), [...pen.getImageData(0, 0, 1, 1).data]);
  const found = [];
  for (const [n, e] of texts()) { const o = seen(e); if (o < .05) continue; const s = getComputedStyle(e);
    if (s.webkitTextFillColor === 'rgba(0, 0, 0, 0)') continue;
    const c = rgba(e instanceof SVGElement ? s.fill : s.webkitTextFillColor || s.color); if (!c[3]) continue;
    const b = boxes(n).filter((q) => q.top >= 0 && q.bottom <= innerHeight && q.left >= -1 && q.right <= innerWidth + 1).filter((q) => {
      const h = document.elementFromPoint(q.left + q.width / 2, q.top + q.height / 2); return h && (h === e || e.contains(h) || h.contains(e)); });
    if (b.length) found.push({ text: n.textContent.replace(/\s+/g, ' ').trim().slice(0, 28), size: parseFloat(s.fontSize), weight: +s.fontWeight,
      color: [c[0], c[1], c[2], c[3] / 255 * o], boxes: b.map((q) => [q.left, q.top, q.width, q.height].map(Math.round)) }); }
  return found; })()"""

BARE = """(() => { const s = document.createElement('style'); s.id = 'look-bare'; s.textContent = `*,*::before,*::after,::placeholder{color:transparent!important;
  -webkit-text-fill-color:transparent!important;text-shadow:none!important;text-decoration-color:transparent!important;transition:none!important}
  svg text{fill:transparent!important}`; document.head.append(s); })()"""
DRESSED = "document.getElementById('look-bare')?.remove()"

# On a page of our own: the contrast of every line against the worst tenth of the pixels really behind it.
CONTRAST = r"""(async (shot, items) => {
  const img = new Image(); img.src = 'data:image/png;base64,' + shot; await img.decode();
  const c = document.createElement('canvas'); c.width = img.width; c.height = img.height; const g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(img, 0, 0);
  const lin = (v) => (v /= 255) <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4, lum = (r, g, b) => .2126 * lin(r) + .7152 * lin(g) + .0722 * lin(b);
  return items.map((t) => { const [r, gr, b, a] = t.color, all = [];
    for (const [x, y, w, h] of t.boxes) { const d = g.getImageData(Math.max(0, x), Math.max(0, y), Math.max(1, w), Math.max(1, h)).data, step = 4 * Math.max(1, Math.floor(d.length / 4 / 600));
      for (let i = 0; i < d.length; i += step) { const mix = (f, k) => f * a + d[i + k] * (1 - a), one = lum(mix(r, 0), mix(gr, 1), mix(b, 2)), two = lum(d[i], d[i + 1], d[i + 2]);
        all.push((Math.max(one, two) + .05) / (Math.min(one, two) + .05)); } }
    all.sort((p, q) => p - q); return all[Math.floor(all.length / 10)]; }); })"""

FLOOR = "(async () => {" + SHOWN + r"""
  const W = document.documentElement.clientWidth, out = [], phone = screen.width < 600, say = (kind, what) => out.push([kind, what]), cut = (s) => s.replace(/\s+/g, ' ').trim().slice(0, 30);
  const name = (e) => `<${e.tagName.toLowerCase()}> "${cut(e.innerText || e.getAttribute('aria-label') || e.alt || e.name || (e.currentSrc || '').split('/').pop() || e.className || '')}"`;
  if (phone && !document.querySelector('meta[name=viewport]')) say('width', 'no <meta name="viewport">: a phone lays the page out 980 wide');
  const clipped = (e) => { for (let p = e.parentElement; p && p !== document.body; p = p.parentElement) if (getComputedStyle(p).overflowX !== 'visible') return true; return false; };
  if (document.documentElement.scrollWidth > W + 1) for (const e of document.querySelectorAll('body *')) { const r = e.getBoundingClientRect();
    if (r.right > W + 1 && r.width && seen(e) && !clipped(e) && ![...e.children].some((k) => k.getBoundingClientRect().right > W + 1)) say('width', `${name(e)} hangs ${Math.round(r.right - W)} px over the side`); }
  const sizes = {}; let all = 0, bold = 0; const cjk = /[\u3040-\u30ff\u3400-\u9fff]/;
  for (const [n, e] of texts()) { if (!seen(e) || !boxes(n).length) continue; const s = getComputedStyle(e), z = parseFloat(s.fontSize), t = n.textContent.trim();
    sizes[Math.round(z)] = (sizes[Math.round(z)] || 0) + t.length; all += t.length; if (+s.fontWeight >= 600) bold += t.length;
    if (z < 11) say('small', `${z} px: "${cut(t)}"`);
    const joined = t.replace(/\s*\n\s*/g, '\n'), typed = joined.match(/[^\s]{0,6}([\u3040-\u30ff\u3400-\u9fff、。] +[\u3040-\u30ff\u3400-\u9fff]|[^\s]\u3000+[^\s])[^\s]{0,6}/);
    if (typed && !/^(PRE|CODE|TEXTAREA)$/.test(e.tagName)) say('japanese', `a typed space: "${typed[0]}"`);
    const torn = joined.match(/[^\s]{0,6}[\u3040-\u30ff\u3400-\u9fff、。]\n[\u3040-\u30ff\u3400-\u9fff][^\s]{0,6}/);
    if (torn && /^normal|^nowrap/.test(s.whiteSpace)) say('japanese', `a line break in the source shows as a gap: "${torn[0].replace('\n', ' ')}"`); }
  for (const e of document.querySelectorAll('p,li,dd,h1,h2,h3,h4,figcaption,blockquote')) for (const s of (seen(e) ? e.innerText || '' : '').split(/[。！？\n]/)) { const k = (s.match(/、/g) || []).length;
    if (k > 3) say('japanese', `${k} commas in one sentence: "${cut(s)}..."`); }
  for (const e of document.querySelectorAll('h1,h2,h3,h4,h5,[role=heading]')) { if (!seen(e)) continue; const lines = [], z = parseFloat(getComputedStyle(e).fontSize), w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT);
    while (w.nextNode()) { const n = w.currentNode; for (let i = 0; i < n.length && i < 160; i++) { const r = document.createRange(); r.setStart(n, i); r.setEnd(n, i + 1); const q = r.getClientRects()[0]; if (!q || !q.width) continue;
      const l = lines[lines.length - 1]; if (l && Math.abs(l.y - q.top) < z * .6) l.t += n.data[i]; else lines.push({ y: q.top, t: n.data[i] }); } }
    const t = lines.map((l) => l.t.trim()).filter(Boolean), last = t[t.length - 1] || '';
    if (getComputedStyle(e).writingMode === 'horizontal-tb' && t.length > 1) { if (cjk.test(last) ? last.replace(/[。、！？]/g, '').length < 3 : /^\S{1,4}$/.test(last)) say('breaks', `heading ends in a line of "${last}": ${t.join(' / ')}`);
      for (const l of t.slice(1)) if (/^[、。，．」』）】〉》ぁぃぅぇぉっゃゅょァィゥェォッャュョー々！？]/.test(l)) say('breaks', `line begins with "${l[0]}": ${t.join(' / ')}`); } }
  const inline = (e) => getComputedStyle(e).display === 'inline' && [...e.parentElement.childNodes].some((k) => k.nodeType === 3 && k.data.trim().length > 1);
  for (const e of press()) { const r = (e.closest('label') || e).getBoundingClientRect(); if (r.width < 1 || r.height < 1 || inline(e)) continue; const s = Math.round(Math.min(r.width, r.height));
    if (s < 24) say('press', `${name(e)} is ${Math.round(r.width)} x ${Math.round(r.height)}`); else if (phone && s < 40) say('press-small', `${name(e)} ${Math.round(r.width)} x ${Math.round(r.height)}`); }
  const need = async (what, src, r, nw, nh, fit) => { if (!nw) return say('pictures', `${what} does not load`); if (r.width < 60) return;
    if (/\.svg|image\/svg/.test(src)) return; const scale = fit === 'contain' || fit === 'scale-down' ? Math.min(r.width / nw, r.height / nh) : Math.max(r.width / nw, r.height / nh);
    if (1 / scale < 1.7) say('pictures', `${what}: ${(1 / scale).toFixed(1)} pixels to a point, looks soft (${nw} x ${nh} shown ${Math.round(r.width)} x ${Math.round(r.height)})`);
    if (fit === 'fill' && Math.abs(r.width / r.height / (nw / nh) - 1) > .03) say('pictures', `${what} is stretched`); };
  for (const e of document.images) { const r = e.getBoundingClientRect(); if (!r.width || !seen(e)) continue; await need(name(e), e.currentSrc || e.src, r, e.naturalWidth, e.naturalHeight, getComputedStyle(e).objectFit);
    if (!e.hasAttribute('alt')) say('words', `${name(e)} has no alt`); }
  for (const e of document.querySelectorAll('body *')) { const m = getComputedStyle(e).backgroundImage.match(/url\("(.+?)"\)/), r = e.getBoundingClientRect(); if (!m || r.width < 60 || !seen(e)) continue;
    const i = new Image(); i.src = m[1]; await i.decode().catch(() => 0); await need(`background "${m[1].slice(0, 5) === 'data:' ? 'data' : m[1].split('/').pop().slice(0, 30)}"`, m[1], r, i.naturalWidth, i.naturalHeight, 'cover'); }
  const top = Object.entries(sizes).filter(([, c]) => c > all / 100).sort((a, b) => b[1] - a[1]);
  return { out, sizes: top.map(([z, c]) => `${z}px ${Math.round(100 * c / all)}%`), bold: all ? Math.round(100 * bold / all) : 0, height: document.documentElement.scrollHeight }; })()"""


# ---------------------------------------------------------------- the four commands

def sheet_page(browser, figures, columns, width, out):
    """Lay pictures on one sheet with the same browser and save it."""
    cells = "".join(f"<figure>{''.join(f'<img src={json.dumps(s)}>' for s in shots)}<figcaption>{label}</figcaption></figure>"
                    for label, shots in figures)
    html = (f"<!doctype html><meta charset=utf-8><style>body{{margin:0;padding:24px;background:#8c8c8c;display:grid;width:max-content;"
            f"grid-template-columns:repeat({columns},{width}px);gap:24px;align-items:start}}figure{{margin:0}}img{{display:block;width:100%;margin:0 0 8px}}"
            f"figcaption{{font:15px/1.4 system-ui,sans-serif;color:#fff;overflow-wrap:anywhere}}</style>{cells}")
    path = Path(browser.home) / "sheet.html"
    path.write_text(html, encoding="utf-8")
    page = Page(browser, (1200, 800), 1)
    page.go(path.as_uri())
    page.settle()
    Path(out).write_bytes(page.picture(full=True))
    page.close()


def screens_of(item, name, args, folder):
    """The first screens of one page, saved as files, and what can be counted on them."""
    if Path(item).suffix.lower() in PICTURES and not item.startswith("http"):
        return [address_of(item)], None
    with Browser() as browser:              # one for each page: a page that hangs takes nobody with it
        page = Page(browser, args.size)
        page.go(address_of(item))
        page.settle()
        count, shots, reached = page.run(COUNT), [], -1
        for screen in range(args.screens):
            page.scroll(screen * args.size[1], 0.6 if screen else 0)
            top = page.run("Math.round(scrollY)")
            if top == reached:              # the page has ended
                break
            reached = top
            path = folder / f"{re.sub(r'[^A-Za-z0-9.-]+', '-', name)}{f'-{screen + 1}' if screen else ''}.png"
            path.write_bytes(page.picture())
            shots.append(path.resolve().as_uri())
        return shots, count


def lineup(args):
    out, rows = Path(args.out), []
    folder = out.with_name(out.stem + "-screens")
    if args.blind and any(Path(item).resolve().parent == folder.resolve() for item in args.items):
        sys.exit(f"Your own pictures are in {folder}, which --blind clears first. Give the sheet another name.")
    folder.mkdir(parents=True, exist_ok=True)
    if args.blind:                          # names of an earlier run would give the game away
        for earlier in folder.glob("*.png"):
            earlier.unlink()
    for item, name in zip(args.items, names_for(args.items)):
        try:
            rows.append((item, *screens_of(item, name, args, folder), name))
        except (RuntimeError, OSError) as problem:
            print(f"left out: {item} ({problem})", file=sys.stderr)
    if not rows:
        sys.exit("Nothing could be opened.")
    if args.blind:
        random.SystemRandom().shuffle(rows)
        rows = [(item, unnamed(shots, chr(65 + i), folder), count, name) for i, (item, shots, count, name) in enumerate(rows)]
    columns = min(len(rows), args.per_row or max(2, SHEET_WIDTH // (min(args.size[0], 800) + 10)))
    width = min(args.size[0], (SHEET_WIDTH - 24 * columns) // columns)
    labels = [chr(65 + i) if args.blind else row[3] for i, row in enumerate(rows)]
    with Browser() as browser:
        sheet_page(browser, [(label, row[1]) for label, row in zip(labels, rows)], columns, width, out)
    if args.blind:
        key = out.with_suffix(".key.txt")
        key.write_text("\n".join(f"{label} = {row[0]}" for label, row in zip(labels, rows)) + "\n", encoding="utf-8")
        print(f"key, not for the readers: {key.resolve()}")
    else:
        compare(labels, rows)
    if any(folder.iterdir()):
        print(f"each screen by itself: {folder.resolve()}")
    else:                                   # only ready-made pictures were given
        folder.rmdir()
    print(f"now open it and look: {out.resolve()}")


def unnamed(shots, letter, folder):
    """The same pictures under a letter, so that a file name tells a reader nothing."""
    renamed = []
    for number, shot in enumerate(shots):
        source = Path(urllib.request.url2pathname(urllib.parse.urlparse(shot).path))
        target = folder / f"{letter}{f'-{number + 1}' if number else ''}{source.suffix.lower()}"
        shutil.copyfile(source, target)
        if source.parent == folder.resolve():
            source.unlink()
        renamed.append(target.resolve().as_uri())
    return renamed


def compare(labels, rows):
    counted = [(label, row[2]) for label, row in zip(labels, rows) if row[2]]
    if not counted:
        return
    print(f"{'first screen':34}{'pictures':>9}{'cover':>7}{'beside*':>9}{'letters':>9}{'to press':>10}{'sizes':>7}{'bold':>6}")
    for label, c in counted:
        print(f"{label[:33]:34}{c['pictures']:>9}{c['share']:>6}%{c['beside']:>9}{c['letters']:>9}{c['press']:>10}{c['sizes']:>7}{c['bold']:>5}%")
    print("* pictures that share their width with words or another picture. Sizes and bold: the first five screens.\n")


def names_for(items):
    """A name for each item, no two alike: two pages of one site must not share a file."""
    short = [short_name(item) for item in items]
    names = [long_name(item) if short.count(name) > 1 else name for item, name in zip(items, short)]
    return [f"{name} no.{names[:i].count(name) + 1}" if names.count(name) > 1 else name for i, name in enumerate(names)]


def long_name(item):
    if re.match(r"^https?:", item):
        address = urllib.parse.urlparse(item)
        return (address.netloc.replace("www.", "") + address.path).rstrip("/")
    path = Path(item).resolve()
    return f"{path.parent.name}/{path.name}"


def short_name(item):
    if re.match(r"^https?:", item):
        return urllib.parse.urlparse(item).netloc.replace("www.", "")
    path = Path(item)
    return f"{path.parent.name}/{path.name}" if path.stem in ("index", "page") else path.name


def sheet(args):
    columns = min(len(args.items), args.per_row or 4)
    with Browser() as browser:
        page, figures = Page(browser, (800, 600), 1), []
        page.go((Path(browser.home).as_uri() + "/"))
        for item in args.items:
            address = address_of(item)
            size = page.run(f"(async () => {{ const i = new Image(); i.src = {json.dumps(address)}; await i.decode().catch(() => 0); return [i.naturalWidth, i.naturalHeight]; }})()")
            note = f"{size[0]} x {size[1]}, sharp up to {size[0] // 2} wide" if size[0] else "cannot be read"
            figures.append((f"{Path(item).name}<br>{note}", [address]))
            print(f"{Path(item).name:40} {note}")
        page.close()
        sheet_page(browser, figures, columns, (SHEET_WIDTH - 24 * columns) // columns, args.out)
    print(Path(args.out).resolve())


def shot(args):
    with Browser() as browser:
        page = Page(browser, args.size)
        page.go(address_of(args.items[0]))
        page.settle()
        if args.scroll:
            page.scroll(args.scroll, 0.6)
        Path(args.out).write_bytes(page.picture(args.full))
    print(Path(args.out).resolve())


KINDS = {"width": "Hangs over the side", "contrast": "Too little contrast with what is behind it (a shadow is not counted)",
         "small": "Letters under 11 px", "press": "Too small to press (under 24 px)", "breaks": "Headings that break badly",
         "japanese": "Japanese setting", "pictures": "Pictures", "words": "Pictures without words for those who cannot see them",
         "press-small": "Under 40 px on a phone; 44 is better"}


def floor(args):
    sizes = [args.size] if args.size_given else [(360, 780), (390, 844), (1440, 900)]
    found, letters = {}, []
    with Browser() as browser:
        helper = Page(browser, (800, 600), 1)
        for size in sizes:
            page = Page(browser, size, 1)
            page.go(address_of(args.items[0]))
            page.settle()
            result = page.run(FLOOR)
            for kind, what in result["out"] + low_contrast(page, helper, result["height"]):
                found.setdefault(kind, {}).setdefault(what, []).append(size[0])
            letters.append(f"{size[0]}: {', '.join(result['sizes'])}; bold {result['bold']}%")
            page.close()
    for kind, title in KINDS.items():
        for i, (what, widths) in enumerate(found.get(kind, {}).items()):
            if i == 0:
                print(f"\n{title}")
            if i < 12:
                print(f"  - {what}  [{', '.join(map(str, widths))}]")
            elif i == 12:
                print(f"  - and {len(found[kind]) - 12} more")
    if not found:
        print("Nothing broken that a script can see.")
    print("\nLetters, to compare with the line-up\n  " + "\n  ".join(letters))
    print("\nBy hand: the client's own words, invented facts on the list, reading every line the worst way, keyboard, letters at 200 %.\n"
          "This says nothing about whether the page is good.")


def low_contrast(page, helper, height):
    problems, step = [], page.size[1] - 80
    for top in range(0, max(1, min(height, 20000)), step):
        page.scroll(top, 0.6)                # long enough for what fades in on scrolling
        items = page.run(LETTERS)
        if not items:
            continue
        page.run(BARE)
        time.sleep(0.05)
        picture = base64.b64encode(page.picture()).decode()
        page.run(DRESSED)
        ratios = helper.run(f"{CONTRAST}({json.dumps(picture)}, {json.dumps(items)})")
        for item, ratio in zip(items, ratios):
            large = item["size"] >= 24 or (item["size"] >= 18.66 and item["weight"] >= 700)
            if ratio < (3 if large else 4.5) - 0.05:
                problems.append(("contrast", f"{ratio:.1f} : 1, needs {3 if large else 4.5}: \"{item['text']}\" ({item['size']:g} px)"))
    return list(dict.fromkeys(problems))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=["lineup", "sheet", "shot", "floor"])
    parser.add_argument("paths", nargs="+")
    parser.add_argument("--size")
    parser.add_argument("--screens", type=int, default=1)
    parser.add_argument("--scroll", type=int, default=0)
    parser.add_argument("--per-row", type=int)
    parser.add_argument("--full", action="store_true")
    parser.add_argument("--blind", action="store_true")
    args = parser.parse_intermixed_args()    # options may stand anywhere
    args.size_given = bool(args.size)
    try:
        width, height = (args.size or "390x844").lower().split("x")
        args.size = (int(width), int(height))
    except ValueError:
        parser.error("--size looks like 390x844")
    if args.command == "floor":
        args.items = args.paths
    else:
        args.out, args.items = args.paths[0], args.paths[1:]
        if Path(args.out).suffix.lower() != ".png" or not args.items:
            parser.error(f"{args.command} wants the picture to write first (out.png), then what to show")
    try:
        {"lineup": lineup, "sheet": sheet, "shot": shot, "floor": floor}[args.command](args)
    except (RuntimeError, OSError) as problem:
        sys.exit(f"look.py: {problem}")


if __name__ == "__main__":
    main()
