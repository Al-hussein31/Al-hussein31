"""Draws the profile artwork. Run: python3 scripts/art.py
Each file is written twice: animated, and still (for people who turn motion off)."""
import base64, os
from xml.sax.saxutils import escape as esc
H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(H, "..", "assets")
RED, INK, CON, STEEL, WHITE = "#D2351B", "#14181A", "#E6E9E8", "#5B6468", "#FFFFFF"
def b64(n): return base64.b64encode(open(f"{H}/{n}.woff2", "rb").read()).decode()
FONT = "<style>" + "".join(f"@font-face{{font-family:{n};src:url(data:font/woff2;base64,{b64(f)})}}" for n, f in (("W", "wide"), ("T", "text"))) + \
    ".w{font-family:W,Arial Black,Arial,sans-serif;font-weight:700;letter-spacing:-.02em}.t{font-family:T,Arial,sans-serif}.m{font-family:Menlo,Consolas,'DejaVu Sans Mono',monospace;white-space:pre}</style>"
MARK = "M0 0H26V30Q26 40 36 40H64Q74 40 74 30V0H100V100H74V70Q74 60 64 60H36Q26 60 26 70V100H0Z"
anim_on = True
def A(attr, values, times, dur, extra=""):
    if not anim_on: return ""
    v = ";".join(map(str, values)); t = ";".join(map(str, times))
    return f'<animate attributeName="{attr}" values="{v}" keyTimes="{t}" dur="{dur}s" repeatCount="indefinite" {extra}/>'
def M(values, times, dur):
    if not anim_on: return ""
    return f'<animateTransform attributeName="transform" type="translate" values="{";".join(values)}" keyTimes="{";".join(map(str,times))}" dur="{dur}s" repeatCount="indefinite" calcMode="spline" keySplines="{";".join([".4 0 .2 1"]*(len(times)-1))}"/>'
def svg(w, h, label, body, bg):
    m = 8 if w == 600 else 0  # small cards carry their own gap
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-m} {-m} {w+2*m} {h+2*m}" width="{w+2*m}" height="{h+2*m}" role="img" aria-label="{esc(label)}">{FONT}<rect width="{w}" height="{h}" rx="10" fill="{bg}"/>{body}</svg>'
def T(x, y, s, size, fill, cls="t", extra="", inner=""):
    return f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}" fill="{fill}" {extra}>{esc(s)}{inner}</text>'

def hero():
    rows = [r.ljust(140)[29:115] for r in open(f"{H}/portrait.txt").read().split("\n")][5:62]
    n, c = len(rows), 86; cw, ch = 5.2, 9.6; X, Y = 44, 26; W, HH = c*cw, n*ch
    def row(i, s, fill, op=1):
        return f'<text x="{X}" y="{Y+(i+.8)*ch:.1f}" class="m" font-size="8.6" textLength="{W:.1f}" lengthAdjust="spacing" fill="{fill}" opacity="{op}" xml:space="preserve">{esc(s.replace(" ", chr(160)))}</text>'
    por = "".join(row(i, "".join(":" if k == ":" else " " for k in r), "#3E484C") + row(i, "".join(" " if k == ":" else k for k in r), "#F1F3F2") for i, r in enumerate(rows))
    src = "LODENIX#TIMETABLE#RCD2000#MORPHEUS#CHASER#FORGEGROWTH#"; beam = ""; side = W*.94; ox, oy = (W-side)/2, (HH-side)/2
    def inside(px, py):
        u, v = (px-ox)/side*100, (py-oy)/side*100
        if not (0 <= u <= 100 and 0 <= v <= 100): return False
        if u <= 26 or u >= 74 or 40 <= v <= 60: return True
        dx, dy = min(u-26, 74-u), min(abs(v-40), abs(v-60)); return dx < 10 and dy < 10 and (10-dx)**2+(10-dy)**2 > 100
    k = 0
    for i in range(n):
        a = b = ""
        for j in range(c):
            if inside((j+.5)*cw, (i+.5)*ch): a += src[k % len(src)]; b += " "; k += 1
            else: a += " "; b += ":"
        beam += row(i, b, "#2A3235") + row(i, a, "#FF5236").replace('class="m"', 'class="m" font-weight="700"')
    D = 13; t = [0, .36, .50, .5001, .84, .98, 1]; top, bot = Y, Y+HH
    pr = f'<rect x="{X}" width="{W}" y="{top}" height="{HH}">' + A("y", [top, top, bot, top, top, top, top], t, D) + A("height", [HH, HH, 0, 0, 0, HH, HH], t, D) + "</rect>"
    br = f'<rect x="{X}" width="{W}" y="{top}" height="0">' + A("y", [top, top, top, top, top, bot, bot], t, D) + A("height", [0, 0, HH, HH, HH, 0, 0], t, D) + "</rect>"
    scan = f'<rect x="{X-8}" width="{W+16}" height="3" y="{top}" fill="{WHITE}" opacity="0">' + A("y", [top, top, bot, top, top, bot, bot], t, D) + A("opacity", [0, 0, 1, 0, 0, 1, 0], [0, .355, .36, .5001, .835, .84, .985], D, 'calcMode="discrete"') + "</rect>"
    x = 560
    body = f'<defs><clipPath id="p">{pr}</clipPath><clipPath id="b">{br}</clipPath></defs><g clip-path="url(#p)">{por}</g><g clip-path="url(#b)">{beam}</g>{scan}'
    body += T(x, 200, "Hussein", 112, WHITE, "w") + T(x, 312, "Yahaya", 112, WHITE, "w")
    body += f'<rect x="{x+4}" y="354" width="72" height="8" fill="{RED}"/>'
    body += T(x+3, 416, "Full-stack engineer, team lead at Lodenix.", 28, WHITE) + T(x+3, 456, "Web apps, automation and desktop tools.", 28, "#B9C1C3") + T(x+3, 496, "Building since 2022, from Nigeria (UTC+1).", 28, "#B9C1C3")
    return svg(1200, 600, "Hussein Yahaya, full-stack engineer and team lead at Lodenix. An ASCII portrait that turns into a steel H-beam.", body, INK)

def head(t, d, fg, sub): return T(36, 66, t, 40, fg, "w") + T(37, 103, d, 23, sub)

def timetable():
    x0, y0, w, h = 36, 136, 132, 62; b = ""
    for i, d in enumerate(["Mon", "Tue", "Wed", "Thu"]): b += T(x0+i*w+4, y0+14, d, 17, STEEL)
    for r in range(3):
        for i in range(4): b += f'<rect x="{x0+i*w}" y="{y0+24+r*h}" width="{w-6}" height="{h-6}" rx="4" fill="#fff"/>'
    def blk(i, r, s, f, tf=WHITE): return f'<rect x="{x0+i*w}" y="{y0+24+r*h}" width="{w-6}" height="{h-6}" rx="4" fill="{f}"/>' + T(x0+i*w+12, y0+24+r*h+35, s, 19, tf)
    b += blk(1, 0, "Room 2", INK) + blk(0, 2, "Lab A", INK) + blk(2, 2, "Hall C", INK)
    X = lambda i, r, dx=0: f"{i*w+dx} {r*h}"
    vals = [X(0,0), X(0,0), X(1,0), X(1,0,-9), X(1,0,9), X(1,0,-6), X(1,0), X(3,1), X(3,1), X(0,0)]; t = [0,.1,.24,.27,.30,.33,.42,.58,.94,1]
    b += f'<g transform="translate({3*w} {h})">{M(vals,t,7)}<rect x="{x0}" y="{y0+24}" width="{w-6}" height="{h-6}" rx="4" fill="{RED}"/>' + T(x0+12, y0+59, "Room 2", 19, WHITE) + "</g>"
    b += f'<g opacity="0">{A("opacity",[0,1,0],[0,.25,.44],7,chr(99)+"alcMode=\"discrete\"")}<rect x="392" y="128" width="172" height="34" rx="4" fill="{INK}"/>' + T(406, 152, "Room is taken", 20, WHITE) + "</g>"
    b += f'<g opacity="1">{A("opacity",[0,1,0],[0,.58,.95],7,chr(99)+"alcMode=\"discrete\"")}<rect x="438" y="128" width="126" height="34" rx="4" fill="{RED}"/>' + T(452, 152, "No clash", 20, WHITE) + "</g>"
    return svg(600, 370, "University timetable: a lecture is refused where the room is taken, then lands in a free slot", head("University timetable", "Refuses to double-book a room or a lecturer", INK, STEEL) + b, CON)

def rcd():
    D = 5; t = [0, .15, .5, .85, 1]; sp = 'calcMode="spline" keySplines=".4 0 .2 1;.4 0 .2 1;.4 0 .2 1;.4 0 .2 1"'
    def cur(y, d): return f"M70 {y}Q300 {y+d} 530 {y}"
    def beam(y, sw, col, dash=""):
        return f'<path d="{cur(y,44)}" fill="none" stroke="{col}" stroke-width="{sw}" {dash}>' + A("d", [cur(y,0), cur(y,0), cur(y,44), cur(y,0), cur(y,0)], t, D, sp) + "</path>"
    b = beam(232, 46, "#fff") + beam(219, 3, RED) + beam(246, 6, RED)
    b += f'<path d="M84 262l-20 36h40zM516 262l-20 36h40z" fill="#fff"/><path d="M44 300H124M476 300H556" stroke="#fff" stroke-width="4"/>'
    b += f'<g transform="translate(0 22)">{M(["0 -22","0 -8","0 22","0 -8","0 -22"],t,D)}<path d="M300 132V194M284 176l16 20 16-20" fill="none" stroke="#fff" stroke-width="7"/></g>'
    b += T(228, 336, "BS 8110 design", 21, "#FFD9D2")
    return svg(600, 370, "RCD2000: a concrete beam bending under a load", head("RCD2000", "Concrete design, rebuilt from FORTRAN", WHITE, "#FFE3DD") + b, "#B92C15")

def morpheus():
    b = ""; D = 8
    for i in range(46):
        a = 8 + abs(((i*37) % 29) - 14) * 2.6 * (1 - abs(i-22.5)/30); x = 37 + i*11.5; lo = 5
        ks = [lo, a, a*.35, a*.9, a*.3, lo, lo, a*.7, lo, lo]; tt = [0, .06+(i%5)*.008, .14, .22, .30, .38, .58, .63, .68, 1]
        b += f'<rect x="{x:.1f}" width="6" rx="3" y="{170-a/2:.1f}" height="{a:.1f}" fill="{RED if i%7 else WHITE}">' + A("height", [f"{k:.1f}" for k in ks], tt, D) + A("y", [f"{170-k/2:.1f}" for k in ks], tt, D) + "</rect>"
    def show(a, z, inner): return f'<g opacity="1">{A("opacity",[0,1,0],[0,a,z],D,"calcMode=" + chr(34) + "discrete" + chr(34))}{inner}</g>'
    b += show(.10, .96, T(37, 256, '"Hey Morpheus, send me a screenshot"', 24, WHITE))
    b += show(.42, .96, T(37, 296, "Ready. Say yes to send it.", 24, "#B9C1C3"))
    b += show(.66, .96, T(37, 336, '"Yes"', 24, WHITE) + T(110, 336, "Sent.", 24, "#FF6A50"))
    return svg(600, 370, "Morpheus: a voice command, a confirmation, then the action", head("Morpheus", "Runs a Mac by voice. Asks before it sends.", WHITE, "#B9C1C3") + b, INK)

def chaser():
    D = 8; steps = [("Alert read", 60), ("Complaint", 212), ("Deadline", 364), ("CBN file", 516)]; b = f'<path d="M60 210H516" stroke="#B4BCBC" stroke-width="6"/>'
    b += f'<path d="M60 210H516" stroke="{RED}" stroke-width="6" stroke-dasharray="456" stroke-dashoffset="0">' + A("stroke-dashoffset", [456,456,304,304,152,152,0,0], [0,.08,.18,.32,.42,.60,.70,1], D) + "</path>"
    for (s, x), at in zip(steps, [.05, .18, .42, .70]):
        b += f'<circle cx="{x}" cy="210" r="17" fill="#fff" stroke="#B4BCBC" stroke-width="5"/><circle cx="{x}" cy="210" r="19" fill="{RED}">{A("opacity",[0,1],[0,at],D,"calcMode=" + chr(34) + "discrete" + chr(34))}</circle>'
        b += T(x, 262, s, 21, INK, "t", f'text-anchor="{"start" if x==60 else "end" if x==516 else "middle"}"' if x not in (60, 516) else ('text-anchor="start" dx="-24"' if x == 60 else 'text-anchor="end" dx="24"'))
    b += T(37, 330, "Hackathon build, in progress", 21, STEEL)
    return svg(600, 370, "Chaser: alert read, complaint drafted, deadline tracked, Central Bank file prepared", head("Chaser", "Chases failed bank transfers for you", INK, STEEL) + b, CON)

def main():
    global anim_on
    os.makedirs(OUT, exist_ok=True)
    for anim_on in (True, False):
        for f in (hero, timetable, rcd, morpheus, chaser):
            open(f"{OUT}/{f.__name__}{'' if anim_on else '-still'}.svg", "w").write(f())
if __name__ == "__main__": main()
