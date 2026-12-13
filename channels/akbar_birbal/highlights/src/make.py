"""Highlight covers + character Story cards for @birbal.files (1080x1920), via headless Chrome."""
import subprocess, sys, pathlib
S = pathlib.Path(sys.argv[1]); OUT = pathlib.Path(sys.argv[2])
NM = "/Users/apple/Desktop/mental_health_insta_pipeline/engine/node_modules/@fontsource"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
INK, GOLD, CREAM, PLUM, PLUM2, RED = "#2a1a22", "#e9c46a", "#f6ecd6", "#2e1f33", "#5a3a5e", "#c1272d"
FONTS = f"""
@font-face{{font-family:B;font-weight:800;src:url('file://{NM}/baloo-2/files/baloo-2-devanagari-800-normal.woff2')}}
@font-face{{font-family:B;font-weight:800;src:url('file://{NM}/nunito/files/nunito-latin-900-normal.woff2');unicode-range:U+0000-00FF}}
@font-face{{font-family:B;font-weight:700;src:url('file://{NM}/baloo-2/files/baloo-2-devanagari-700-normal.woff2')}}
@font-face{{font-family:B;font-weight:700;src:url('file://{NM}/nunito/files/nunito-latin-800-normal.woff2');unicode-range:U+0000-00FF}}
*{{margin:0;box-sizing:border-box}} html,body{{width:1080px;height:1920px;overflow:hidden;font-family:B,sans-serif}}"""
st = 'stroke="%s" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"' % INK
ICONS = {
 "1-shuru-karein": f'''<line x1="122" y1="122" x2="168" y2="168" {st} stroke-width="30"/><line x1="122" y1="122" x2="168" y2="168" stroke="{GOLD}" stroke-width="16" stroke-linecap="round"/>
   <circle cx="86" cy="86" r="52" fill="{CREAM}" {st}/><circle cx="86" cy="86" r="34" fill="#cfe7ea" {st} stroke-width="6"/><path d="M68 74 q10-14 26-12" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round"/>''',
 "2-case-1": f'''<path d="M28 58 h52 l14 16 h78 v96 h-144z" fill="#c98f2e" {st}/><path d="M28 86 h144 v84 h-144z" fill="{GOLD}" {st}/>
   <text x="100" y="158" text-anchor="middle" font-family="B" font-weight="800" font-size="78" fill="{INK}">1</text>''',
 "3-vote": f'''<path d="M70 30 h62 v70 h-62z" fill="{CREAM}" {st} transform="rotate(-8 100 65)"/><path d="M84 62 l12 14 l24 -28" fill="none" stroke="{RED}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" transform="rotate(-8 100 65)"/>
   <path d="M30 92 h140 v82 h-140z" fill="{GOLD}" {st}/><path d="M64 92 h72" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><path d="M30 120 h140" stroke="{INK}" stroke-width="6" opacity=".35"/>''',
 "5-suraag": f'''<circle cx="64" cy="100" r="38" fill="{GOLD}" {st}/><circle cx="64" cy="100" r="14" fill="{PLUM}" {st} stroke-width="6"/>
   <path d="M100 90 h76 v20 h-76z" fill="{GOLD}" {st}/><path d="M146 110 v26 h14 v-26 M166 110 v18" fill="{GOLD}" {st}/><path d="M146 110 h14 v26 h-14z M164 110 h12 v18 h-12z" fill="{GOLD}" {st}/>''',
}
def cover(name, inner):
    return f"""<html><head><style>{FONTS}
body{{background:radial-gradient(circle at 50% 50%, {PLUM2} 0, {PLUM} 55%, #1e1422 100%)}}
.ring{{position:absolute;left:190px;top:610px;width:700px;height:700px;border-radius:50%;border:22px solid {GOLD};
 box-shadow:0 0 0 10px {INK}, inset 0 0 0 10px {INK}; background:radial-gradient(circle, #6b4670 0, {PLUM} 75%);overflow:hidden;display:flex;align-items:center;justify-content:center}}
.dots{{position:absolute;inset:0;background-image:radial-gradient(circle, rgba(233,196,106,.18) 5px, transparent 6px);background-size:70px 70px}}
</style></head><body><div class="dots"></div><div class="ring">{inner}</div></body></html>"""
for k, svg in ICONS.items():
    (S / f"{k}.html").write_text(cover(k, f'<svg viewBox="0 0 200 200" width="500" height="500">{svg}</svg>'))
# किरदार cover: Birbal's face from the close render
(S / "4-kirdaar.html").write_text(cover("4", f'<div style="width:100%;height:100%;background:url(file://{S.parent}/ch/f000290.jpg) no-repeat;background-size:1000px auto;background-position:-172px -334px"></div>'))

CHARS = [
 ("birbal", "f000050.jpg", "1/4", "बीरबल", "बादशाह के सबसे होशियार मंत्री", "डर से नहीं, दिमाग़ से हर केस सुलझाते हैं 🧠"),
 ("akbar", "f000110.jpg", "2/4", "बादशाह अकबर", "हिंदुस्तान के बादशाह", "अजीब पहेलियों के शौक़ीन... और बीरबल जीते तो सबसे ज़ोर से हँसते हैं 👑"),
 ("mulla", "f000170.jpg", "3/4", "मुल्ला दो प्याज़ा", "दरबारी, बीरबल के पुराने प्रतिद्वंद्वी", "हर बार बीरबल से आगे निकलने की कोशिश... अब तक नाकाम 😏"),
 ("bhola", "f000230.jpg", "4/4", "भोला", "शाही रसोइया", "दिल का भी भोला, नाम का भी... पर भूत के केस में सबसे पहले फँसा 😰"),
]
for cid, img, n, name, role, line in CHARS:
    (S / f"char-{cid}.html").write_text(f"""<html><head><style>{FONTS}
body{{background:url(file://{S.parent}/ch/{img}) center -40px/1080px auto no-repeat {PLUM}}}
.top{{position:absolute;left:0;right:0;top:0;height:560px;background:linear-gradient({PLUM}ee 0,{PLUM}aa 55%,transparent)}}
.bot{{position:absolute;left:0;right:0;bottom:0;height:900px;background:linear-gradient(transparent,{PLUM}dd 35%,{PLUM} 70%)}}
.chip{{position:absolute;top:250px;left:70px;background:{GOLD};color:{INK};font-weight:800;font-size:40px;padding:6px 30px 0;border-radius:40px;border:6px solid {INK}}}
.num{{position:absolute;top:258px;right:70px;color:{CREAM};font-weight:800;font-size:42px}}
.kick{{position:absolute;top:350px;left:70px;color:{CREAM};font-weight:700;font-size:46px;opacity:.9}}
.card{{position:absolute;left:60px;right:60px;bottom:290px}}
.name{{color:{GOLD};font-weight:800;font-size:{120 if len(name)<10 else 100}px;line-height:1.05;text-shadow:4px 0 0 {INK},-4px 0 0 {INK},0 4px 0 {INK},0 -4px 0 {INK},3px 3px 0 {INK},-3px 3px 0 {INK},3px -3px 0 {INK},-3px -3px 0 {INK},0 10px 0 {INK}}}
.role{{color:{CREAM};font-weight:800;font-size:50px;margin-top:14px}}
.line{{margin-top:30px;background:{CREAM};color:{INK};font-weight:700;font-size:48px;line-height:1.35;padding:26px 34px 18px;border-radius:30px;border:7px solid {INK};box-shadow:0 10px 0 {INK}}}
.foot{{position:absolute;bottom:190px;left:0;right:0;text-align:center;color:{GOLD};font-weight:800;font-size:38px}}
</style></head><body><div class="top"></div><div class="bot"></div>
<div class="chip">बीरबल फ़ाइल्स</div><div class="num">किरदार {n}</div><div class="kick">केस 1 के किरदार 🔍</div>
<div class="card"><div class="name">{name}</div><div class="role">{role}</div><div class="line">{line}</div></div>
<div class="foot">@birbal.files • हर हफ़्ते नया केस</div></body></html>""")

OUT.mkdir(parents=True, exist_ok=True)
for h in sorted(S.glob("*.html")):
    sub = "covers" if h.name[0].isdigit() else "stories"
    (OUT / sub).mkdir(exist_ok=True)
    png = OUT / sub / (h.stem + ".png")
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                    "--force-device-scale-factor=1", f"--window-size=1080,1920", f"--screenshot={png}", f"file://{h}"],
                   check=True, capture_output=True, timeout=60)
    print(png)
