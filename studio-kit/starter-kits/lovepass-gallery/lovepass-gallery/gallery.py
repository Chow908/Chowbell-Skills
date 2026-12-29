#!/usr/bin/env python3
"""Love / pass gallery: review AI-made images in a browser, one click each. Python 3.8+, standard library only.

From Chowbell Games (https://chowbellgames.com/for-ai.html). Free to copy, change, rebrand and ship: MIT No Attribution.

    python gallery.py --dir images                 # review every image under ./images
    python gallery.py --dir out --manifest out/manifest.json   # review an asset-factory run
    python gallery.py --demo                       # make 12 demo images in ./demo-images and open them

Open http://127.0.0.1:8765. Keys: L love, P pass, U undo, arrow keys move.
Every verdict is written to the manifest at once (status: new, loved or passed), so a generator can read it:
loved images get repainted at full quality and varied, passed images are never repeated.
It listens on 127.0.0.1 only unless you pass --host. It never deletes a file."""
import argparse, json, os, struct, sys, threading, zlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import unquote, urlparse

IMG_EXT = (".png", ".jpg", ".jpeg", ".webp")
LOCK = threading.Lock()


def png_bytes(w, h, pixel):
    """Write an RGB PNG with no dependencies. pixel(x, y) -> (r, g, b)."""
    raw = b"".join(b"\x00" + bytes(c for x in range(w) for c in pixel(x, y)) for y in range(h))
    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(raw, 6)) + chunk(b"IEND", b"")


def make_demo(folder, n=12):
    os.makedirs(folder, exist_ok=True)
    pal = [(255, 107, 184), (155, 108, 255), (47, 224, 200), (255, 196, 92), (123, 224, 168), (255, 138, 138)]
    for i in range(n):
        a, b = pal[i % len(pal)], pal[(i * 2 + 1) % len(pal)]
        cx, cy, r = 64 + (i * 37) % 128, 64 + (i * 53) % 128, 30 + (i * 7) % 40
        def px(x, y, a=a, b=b, cx=cx, cy=cy, r=r):
            t = y / 255.0
            base = tuple(int(13 + (b[k] - 13) * 0.25 * t) for k in range(3))
            if (x - cx) ** 2 + (y - cy) ** 2 < r * r:
                return a
            return base
        open(os.path.join(folder, "demo_%02d.png" % (i + 1)), "wb").write(png_bytes(256, 256, px))
    return folder


def load(args):
    if os.path.exists(args.manifest):
        m = json.load(open(args.manifest, encoding="utf8"))
    else:
        m = {"items": []}
    have = {i["path"] for i in m["items"]}
    for r, _d, fs in os.walk(args.dir):
        for f in sorted(fs):
            if f.lower().endswith(IMG_EXT):
                p = os.path.relpath(os.path.join(r, f), args.dir).replace(os.sep, "/")
                if p not in have:
                    m["items"].append({"id": p, "path": p, "brief": os.path.splitext(f)[0], "status": "new"})
    for i in m["items"]:
        i.setdefault("id", i["path"])
        i.setdefault("status", "new")
    return m


def save(args, m):
    tmp = args.manifest + ".tmp"
    open(tmp, "w", encoding="utf8").write(json.dumps(m, indent=1, ensure_ascii=False))
    os.replace(tmp, args.manifest)


PAGE = r"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Love / pass</title><style>
:root{--bg:#0d0a17;--card:#1c1632;--line:#352b58;--ink:#f4efe6;--dim:#c3bad6;--love:#ff6bb8;--pass:#8a85a0;--ok:#7be0a8}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 system-ui,sans-serif}
header{position:sticky;top:0;background:#110d1eee;border-bottom:1px solid var(--line);padding:12px 18px;display:flex;gap:14px;align-items:center;flex-wrap:wrap;z-index:2}
h1{font-size:18px;margin:0 12px 0 0}.tabs button,.v button{font:600 14px system-ui;border:1px solid var(--line);background:transparent;color:var(--ink);border-radius:999px;padding:6px 14px;cursor:pointer}
.tabs button[aria-pressed=true]{background:var(--ink);color:var(--bg)}.hint{color:var(--dim);font-size:13px;margin-left:auto}
main{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:14px;padding:18px}
.c{background:var(--card);border:2px solid var(--line);border-radius:14px;overflow:hidden;outline:none}.c:focus{border-color:var(--ink)}
.c.loved{border-color:var(--love)}.c.passed{opacity:.45}.c img{display:block;width:100%;aspect-ratio:1;object-fit:cover;background:#000}
.m{padding:8px 10px}.m b{display:block;font-size:13px;overflow-wrap:anywhere}.m span{color:var(--dim);font-size:12px}
.v{display:flex;gap:8px;padding:0 10px 10px}.v button{flex:1}.v .l:hover,.c.loved .l{background:var(--love);border-color:var(--love);color:#1a0b14}
.v .p:hover,.c.passed .p{background:var(--pass);border-color:var(--pass);color:#111}.empty{color:var(--dim);padding:30px}
.c img{touch-action:pan-y pinch-zoom;user-select:none;cursor:grab;object-fit:contain}#undo{color:inherit;background:transparent;border:1px solid currentColor;padding:7px 12px;border-radius:18px;cursor:pointer}.c:focus-visible{outline:2px solid white}header{flex-wrap:wrap}.tabs{flex-wrap:wrap}.hint{line-height:2}</style></head><body><header><h1>Love Swipes</h1><div class="tabs" role="group" aria-label="Filter">
<button data-f="new" aria-pressed="true">New <span id="n-new"></span></button><button data-f="loved" aria-pressed="false">Loved <span id="n-loved"></span></button>
<button data-f="passed" aria-pressed="false">Passed <span id="n-passed"></span></button><button data-f="all" aria-pressed="false">All</button></div>
<span class="hint">Swipe right to love · left to pass · L / P · arrows move <button id="undo">Undo (U)</button><span id="notice" role="status"></span></span></header>
<main id="g" aria-live="polite"></main><script>
let items=[],f='new',last=[];const g=document.getElementById('g');
async function load(){items=(await (await fetch('api/items')).json()).items;draw()}
function count(){for(const s of['new','loved','passed'])document.getElementById('n-'+s).textContent=items.filter(i=>i.status==s).length}
function draw(){count();const show=items.filter(i=>f=='all'||i.status==f);g.innerHTML=show.length?'':'<p class="empty">Nothing here.</p>';
for(const i of show){const c=document.createElement('article');c.className='c '+i.status;c.tabIndex=0;c.dataset.id=i.id;
c.innerHTML='<img loading="lazy" alt=""><div class="m"><b></b><span></span></div><div class="v"><button class="l">Love</button><button class="p">Pass</button></div>';
c.querySelector('img').src='img/'+encodeURIComponent(i.path);c.querySelector('img').alt=i.brief||i.path;c.querySelector('b').textContent=i.brief||i.path;
c.querySelector('span').textContent=(i.category?i.category+' · ':'')+(i.round?'round '+i.round:i.path);
c.querySelector('.l').onclick=()=>vote(i.id,'loved');c.querySelector('.p').onclick=()=>vote(i.id,'passed');const img=c.querySelector('img');img.draggable=false;
let start;
img.onpointerdown=e=>{if(!e.isPrimary||e.button!==0)return;start=[e.clientX,e.clientY];img.setPointerCapture(e.pointerId)};
img.onpointermove=e=>{if(!start||!e.isPrimary)return;const dx=e.clientX-start[0];c.style.borderColor=Math.abs(dx)<46?'':dx>0?'var(--love)':'var(--pass)';if(!matchMedia('(prefers-reduced-motion: reduce)').matches)img.style.transform='translateX('+Math.max(-60,Math.min(60,dx))+'px)'};
img.onpointercancel=()=>{start=null;c.style.borderColor='';img.style.transform=''};
img.onpointerup=e=>{if(!start||!e.isPrimary)return;const dx=e.clientX-start[0],dy=e.clientY-start[1];img.onpointercancel();if(Math.abs(dx)>=55&&Math.abs(dx)>Math.abs(dy)*1.5)vote(i.id,dx>0?'loved':'passed',true)};
g.appendChild(c)}}
let busy=false;
async function vote(id,s,exact=false,undo=false){
 const it=items.find(i=>i.id===id);if(!it||busy)return;
 const prev=it.status,ns=exact?s:prev===s?'new':s;if(ns===prev)return;
 const note=document.getElementById('notice');busy=true;
 try{
 const r=await fetch('api/vote',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({id,status:ns})});
 if(!r.ok)throw Error();
 if(undo)last.pop();else last.push([id,prev]);it.status=ns;
 const list=Array.from(g.querySelectorAll('.c')),pos=list.findIndex(x=>x.dataset.id===String(id));
 draw();note.textContent=undo?' Restored':' Saved · '+ns;
 const next=g.querySelectorAll('.c');if(next.length)next[Math.max(0,Math.min(pos,next.length-1))].focus();
 }catch(e){note.textContent=' Could not confirm save. Reload and check.'}finally{busy=false}
}
function restore(){const entry=last[last.length-1];if(entry)vote(entry[0],entry[1],true,true)}
document.getElementById('undo').onclick=restore;
document.querySelectorAll('.tabs button').forEach(b=>b.onclick=()=>{f=b.dataset.f;document.querySelectorAll('.tabs button').forEach(x=>x.setAttribute('aria-pressed',x==b));draw()});
document.addEventListener('keydown',e=>{const c=document.activeElement&&document.activeElement.closest('.c');
if(e.key=='u'||e.key=='U'){restore();return}
if(!c){if(e.key.startsWith('Arrow')){const x=g.querySelector('.c');if(x)x.focus()}return}
if(e.key=='l'||e.key=='L')vote(c.dataset.id,'loved');else if(e.key=='p'||e.key=='P')vote(c.dataset.id,'passed');
else if(e.key=='ArrowRight'||e.key=='ArrowDown'){const n=c.nextElementSibling;if(n)n.focus()}else if(e.key=='ArrowLeft'||e.key=='ArrowUp'){const n=c.previousElementSibling;if(n)n.focus()}});
load();</script></body></html>"""


def serve(args):
    root = os.path.realpath(args.dir)

    class H(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def _send(self, code, body, ctype):
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            p = urlparse(self.path).path
            if p in ("/", "/index.html"):
                return self._send(200, PAGE.encode(), "text/html; charset=utf-8")
            if p == "/api/items":
                with LOCK:
                    m = load(args)
                return self._send(200, json.dumps(m).encode(), "application/json")
            if p.startswith("/img/"):
                f = os.path.realpath(os.path.join(root, unquote(p[5:])))
                if not f.startswith(root + os.sep) or not f.lower().endswith(IMG_EXT) or not os.path.isfile(f):
                    return self._send(404, b"not found", "text/plain")
                ct = "image/png" if f.lower().endswith(".png") else "image/webp" if f.lower().endswith(".webp") else "image/jpeg"
                return self._send(200, open(f, "rb").read(), ct)
            self._send(404, b"not found", "text/plain")

        def do_POST(self):
            if urlparse(self.path).path != "/api/vote":
                return self._send(404, b"not found", "text/plain")
            try:
                d = json.loads(self.rfile.read(min(int(self.headers.get("Content-Length", 0)), 10000)))
                assert d["status"] in ("new", "loved", "passed")
            except Exception:
                return self._send(400, b"bad request", "text/plain")
            with LOCK:
                m = load(args)
                hit = [i for i in m["items"] if i["id"] == d["id"]]
                if not hit:
                    return self._send(404, b"no such item", "text/plain")
                hit[0]["status"] = d["status"]
                save(args, m)
            self._send(200, b'{"ok":true}', "application/json")

    httpd = ThreadingHTTPServer((args.host, args.port), H)
    print("Love / pass gallery: http://%s:%d  (images: %s, manifest: %s). Ctrl+C to stop." % (args.host, args.port, root, args.manifest))
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dir", default="images", help="folder of images to review (default: images)")
    ap.add_argument("--manifest", help="manifest JSON (default: <dir>/manifest.json)")
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--demo", action="store_true", help="make demo images in ./demo-images and review them")
    ap.add_argument("--list", action="store_true", help="print the manifest counts and exit")
    args = ap.parse_args(argv)
    if args.demo:
        args.dir = make_demo("demo-images")
    if not os.path.isdir(args.dir):
        sys.exit("No folder %r. Pass --dir, or try --demo." % args.dir)
    args.manifest = args.manifest or os.path.join(args.dir, "manifest.json")
    if args.list:
        m = load(args)
        for s in ("new", "loved", "passed"):
            print(s, sum(1 for i in m["items"] if i["status"] == s))
        return
    with LOCK:
        save(args, load(args))
    serve(args)


if __name__ == "__main__":
    main()
