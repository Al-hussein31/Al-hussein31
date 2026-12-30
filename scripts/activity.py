"""Draws the last year of GitHub activity as steel columns. Needs GITHUB_TOKEN. Leaves the old chart alone if anything fails."""
import datetime, json, os, urllib.request
import art
q = '{user(login:"Al-hussein31"){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}'
r = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": q}).encode(), {"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"], "User-Agent": "profile-readme"})
c = json.load(urllib.request.urlopen(r, timeout=30))["data"]["user"]["contributionsCollection"]["contributionCalendar"]
wk = [sum(d["contributionCount"] for d in w["contributionDays"]) for w in c["weeks"]]; mx = max(wk) or 1
days = [d["contributionCount"] for w in c["weeks"] for d in w["contributionDays"]]
run = longest = 0
for n in days:
    run = run + 1 if n else 0; longest = max(longest, run)
stats = [(f'{c["totalContributions"]:,}', "contributions, last year"), (str(sum(n > 0 for n in days)), "active days"), (str(longest), "days, longest streak"), (str(max(days)), "in my busiest day")]
for on in (True, False):
    art.anim_on = on; b = "".join(art.T(40+i*290, 92, v, 68, art.WHITE, "w") + art.T(43+i*290, 130, l, 24, "#B9C1C3") for i, (v, l) in enumerate(stats)) + art.T(43, 446, "One column a week. Red is the best one.", 22, "#B9C1C3")
    s = 1120/len(wk); base = 400
    for i, n in enumerate(wk):
        h = max(4, (n/mx)**.6*180); col = art.RED if n == mx else "#E6E9E8"
        a = f'<animate attributeName="height" from="0" to="{h:.1f}" begin="{i*.025:.2f}s" dur=".6s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines=".2 .8 .2 1"/><animate attributeName="y" from="{base}" to="{base-h:.1f}" begin="{i*.025:.2f}s" dur=".6s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines=".2 .8 .2 1"/>' if on else ""
        b += f'<rect x="{40+i*s:.1f}" width="{s*.62:.1f}" y="{base-h:.1f}" height="{h:.1f}" fill="{col}">{a}</rect>'
    b += f'<rect x="40" y="{base}" width="1120" height="6" fill="{art.STEEL}"/>'
    open(f"{art.OUT}/activity{'' if on else '-still'}.svg", "w").write(art.svg(1200, 480, f'{c["totalContributions"]:,} contributions in the last year, {stats[1][0]} active days, longest streak {longest} days', b, art.INK))

# Current streak: count back from today. A quiet today does not end it until the day is over.
cal = [(d["date"], d["contributionCount"]) for w in c["weeks"] for d in w["contributionDays"]]
back = cal[:-1] if cal[-1][1] == 0 else cal
now = 0
for _, n in reversed(back):
    if not n: break
    now += 1
start = datetime.date.fromisoformat(back[-now][0]).strftime("%-d %B %Y") if now else ""
last = cal[-30:]
FLAME = "M0 -44C6 -24 30 -14 30 12A30 30 0 0 1 -30 12C-30 0 -22 -8 -18 -18C-12 -12 -8 -10 -6 -12C-2 -20 -4 -32 0 -44Z"
CORE = "M0 -12C4 0 15 6 15 20A15 15 0 0 1 -15 20C-15 10 -4 4 0 -12Z"
for on in (True, False):
    art.anim_on = on; R = 116; L = 2*3.14159*R; cx, cy = 200, 214
    ring = f'<animate attributeName="stroke-dashoffset" from="{L:.0f}" to="0" dur="1.6s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines=".3 0 .1 1"/>' if on else ""
    def flick(v, d): return f'<animateTransform attributeName="transform" type="scale" values="{v}" dur="{d}s" repeatCount="indefinite"/>' if on else ""
    b = f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#2A3235" stroke-width="14"/><circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{art.RED}" stroke-width="14" stroke-dasharray="{L:.0f}" transform="rotate(-90 {cx} {cy})">{ring}</circle>'
    b += f'<circle cx="{cx}" cy="{cy-R}" r="52" fill="{art.INK}"/><g transform="translate({cx} {cy-R+2})"><g><path d="{FLAME}" fill="{art.RED}"/>{flick("1 1;.94 1.08;1.04 .95;.97 1.05;1 1", 1.3)}</g><g><path d="{CORE}" fill="#FFD9D2"/>{flick("1 1;1.1 .88;.9 1.12;1 1", .9)}</g></g>'
    b += art.T(cx, cy+42, str(now), 104 if now < 100 else 78, art.WHITE, "w", 'text-anchor="middle"') + art.T(cx, cy+78, "day" if now == 1 else "days", 25, "#B9C1C3", "t", 'text-anchor="middle"')
    b += art.T(400, 112, "Current streak" if now else "New streak loading", 50, art.WHITE, "w") + art.T(402, 152, f"Building every day since {start}" if now else "Back at it tomorrow", 26, "#B9C1C3")
    for i, (d, n) in enumerate(last):
        x, y = 402 + (i % 15)*50, 196 + (i // 15)*50
        inrun = now and d >= back[-now][0] and n
        col = art.RED if inrun else "#8B9599" if n else "#2A3235"
        a = f'<animate attributeName="opacity" values="0;0;1;1" keyTimes="0;{(.3+i*.06)/2.6:.3f};{(.45+i*.06)/2.6:.3f};1" dur="2.6s" fill="freeze"/>' if on else ""
        if on and i == len(last)-1 and inrun: a += '<animate attributeName="fill" values="#D2351B;#FF8A70;#D2351B" begin="2.6s" dur="1.6s" repeatCount="indefinite"/>'
        b += f'<rect x="{x}" y="{y}" width="42" height="42" rx="4" fill="#2A3235"/><rect x="{x}" y="{y}" width="42" height="42" rx="4" fill="{col}">{a}</rect>'
    b += art.T(402, 334, f"Last 30 days. Red is this streak. Longest so far: {longest} days.", 23, "#B9C1C3")
    open(f"{art.OUT}/streak{'' if on else '-still'}.svg", "w").write(art.svg(1200, 380, f"Current streak: {now} days. Longest: {longest} days.", b, art.INK))
print(c["totalContributions"], "streak", now, "since", start)
