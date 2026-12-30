"""Draws the last year of GitHub activity as steel columns. Needs GITHUB_TOKEN. Leaves the old chart alone if anything fails."""
import json, os, urllib.request
import art
q = '{user(login:"Al-hussein31"){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{contributionCount}}}}}}'
r = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": q}).encode(), {"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"], "User-Agent": "profile-readme"})
c = json.load(urllib.request.urlopen(r, timeout=30))["data"]["user"]["contributionsCollection"]["contributionCalendar"]
wk = [sum(d["contributionCount"] for d in w["contributionDays"]) for w in c["weeks"]]; mx = max(wk) or 1
for on in (True, False):
    art.anim_on = on; b = art.T(40, 82, f'{c["totalContributions"]:,}', 64, art.WHITE, "w") + art.T(43, 118, "contributions in the last year, one column a week", 25, "#B9C1C3")
    s = 1120/len(wk); base = 330
    for i, n in enumerate(wk):
        h = max(4, (n/mx)**.6*180); col = art.RED if n == mx else "#E6E9E8"
        a = f'<animate attributeName="height" from="0" to="{h:.1f}" begin="{i*.025:.2f}s" dur=".6s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines=".2 .8 .2 1"/><animate attributeName="y" from="{base}" to="{base-h:.1f}" begin="{i*.025:.2f}s" dur=".6s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines=".2 .8 .2 1"/>' if on else ""
        b += f'<rect x="{40+i*s:.1f}" width="{s*.62:.1f}" y="{base-h:.1f}" height="{h:.1f}" fill="{col}">{a}</rect>'
    b += f'<rect x="40" y="{base}" width="1120" height="6" fill="{art.STEEL}"/>'
    open(f"{art.OUT}/activity{'' if on else '-still'}.svg", "w").write(art.svg(1200, 370, f'{c["totalContributions"]:,} contributions in the last year', b, art.INK))
print(c["totalContributions"], len(wk))
