#!/usr/bin/env python3
"""Non-minutes evergreen pillars built from the LIVE app data (no numbers typed by hand).
Usage: python3 -I studio/pillars.py DATA_DIR OUT_DIR [pillar ...]   (DATA_DIR holds board.json, tracking.json, players.json)
Writes evergreen/<id>.json specs (render with studio/series.py spec). Prints the ids written.
Data source: https://courtsideedgeapp-tech.github.io/data/{board,tracking,players,record}.json  (mirror of the live app)."""
import json, sys, os
D, OUT = sys.argv[1], sys.argv[2]
want = sys.argv[3:]
B = json.load(open(f"{D}/board.json")); TR = json.load(open(f"{D}/tracking.json"))
STARS = set(json.load(open(os.path.join(os.path.dirname(__file__), "..", "evergreen", "stars.json")))["players"])
T = {k: v["c"] for k, v in B["teams"].items() if v.get("c") and v["c"].get("g", 0) >= 20}
NAME = dict(ATL="Hawks", BKN="Nets", BOS="Celtics", CHA="Hornets", CHI="Bulls", CLE="Cavaliers", DAL="Mavericks", DEN="Nuggets", DET="Pistons", GSW="Warriors", HOU="Rockets", IND="Pacers", LAC="Clippers", LAL="Lakers", MEM="Grizzlies", MIA="Heat", MIL="Bucks", MIN="Timberwolves", NOP="Pelicans", NYK="Knicks", OKC="Thunder", ORL="Magic", PHI="76ers", PHX="Suns", POR="Trail Blazers", SAC="Kings", SAS="Spurs", TOR="Raptors", UTA="Jazz", WAS="Wizards")
TAGS = "#NBA #NBAStats #BasketballAnalytics #CourtsideEdge #LearnBasketball"
INV = "🔑 Invite-only beta (free app): comment INVITE and we'll send you one."
DISC = "Research, not betting advice. Do the homework! 📊"
specs = {}
def cap(first, body, take, q, tags): return f"{first}\n\n{body}\n\nThe takeaway: {take} 🧠\n\n{INV}\n\n{q} 👇\n\n{DISC}\n\n{TAGS} {tags}"
def top(key, rev=True, n=3): return sorted(((v[key], k) for k, v in T.items()), reverse=rev)[:n]
def spec(id_, series, why, hook, sub, rows_kick, rows, take, caption, cover_t=5.6, foot=None, colors=("INK", "GOLD")):
    specs[id_] = {"id": id_, "series": series, "why": why,
        "slides": [{"kind": "hook", "dur": 3.4, "lines": hook, "colors": list(colors[:len(hook)]), "size": 150, "sub": sub},
                   {"kind": "rows", "dur": 6.2, "kick": rows_kick, "rows": rows},
                   {"kind": "text", "dur": 3.4, "head": "THE TAKEAWAY", "lines": take}],
        "caption": caption, "endsub": "Comment INVITE for early access.", "cover_t": cover_t}
def p1(x): return f"{x:.1f}"

def pace():
    hi = top("pace"); lo = top("pace", False, 1)[0]
    rows = [[NAME[k].upper(), k + " - fastest" if i == 0 else k, p1(v), "POSSESSIONS / 48"] for i, (v, k) in enumerate(hi)]
    rows[2] = [rows[2][0], rows[2][1], rows[2][2], rows[2][3]]
    rows.append  # (3 rows max)
    gap = hi[0][0] - lo[0]
    spec("quiz_fastest_team", "GUESS THE STAT", "Quiz format: fans argue about the fastest team; pace from the live Team totals page.",
         ["FASTEST", "TEAM IN THE NBA?"], "Guess before the reveal.", "THE 3 FASTEST TEAMS (PACE)", rows,
         [f"Slowest team: {NAME[lo[1]]} at {p1(lo[0])}.", f"That is {p1(gap)} more possessions", "a game for the fastest team."],
         cap(f"🏀 WHO'S THE FASTEST TEAM IN THE NBA? ⚡", f"The {NAME[hi[0][1]]} play at {p1(hi[0][0])} possessions per 48 minutes, then the {NAME[hi[1][1]]} ({p1(hi[1][0])}) and {NAME[hi[2][1]]} ({p1(hi[2][0])}). The slowest? {NAME[lo[1]]} at {p1(lo[0])}. That's {p1(gap)} extra possessions a night for the fast teams.", "pace decides how many chances a game has, so check it before you judge a stat line.", "Did you guess right?", "#Pace #NBATrivia"), cover_t=5.8)
def net():
    c = {k: v["ortg"] - v["drtg"] for k, v in T.items()}
    s = sorted(((v, k) for k, v in c.items()), reverse=True); hi = s[:3]; lo = s[-1]
    rows = [[NAME[k].upper(), f"{p1(T[k]['ortg'])} off / {p1(T[k]['drtg'])} def", f"{v:+.1f}", "NET RATING"] for v, k in hi]
    spec("stat_net_rating", "STAT OF THE WEEK", "Net rating is the cleanest team-strength number; top teams are well known.",
         [NAME[hi[0][1]].upper(), f"NET {hi[0][0]:+.1f}"], "Best in the NBA right now.", "BEST NET RATINGS", rows,
         [f"Worst: {NAME[lo[1]]} at {lo[0]:+.1f}.", "Points scored minus points allowed", "per 100 possessions."],
         cap(f"📈 {NAME[hi[0][1]].upper()} HAVE THE BEST NET RATING IN THE NBA: {hi[0][0]:+.1f}", f"Net rating = points scored minus points allowed per 100 possessions. {NAME[hi[0][1]]} {hi[0][0]:+.1f}, {NAME[hi[1][1]]} {hi[1][0]:+.1f}, {NAME[hi[2][1]]} {hi[2][0]:+.1f}. At the other end: {NAME[lo[1]]} at {lo[0]:+.1f}.", "net rating beats the standings for reading how good a team really is.", "Which team on this list surprises you most?", "#NetRating #NBATeams"), cover_t=5.8)
def threes():
    hi = top("tpar"); lo = top("tpar", False, 1)[0]
    rows = [[NAME[k].upper(), f"{v*100:.1f}% of shots", f"{v*100:.0f}%", "FROM THREE"] for v, k in hi]
    spec("stat_threes_share", "STAT OF THE WEEK", "Team shot diet is a talking point; 3-point share is on the Team totals page.",
         [NAME[hi[0][1]].upper(), f"{hi[0][0]*100:.0f}% THREES"], f"Fewest: {NAME[lo[1]]} {lo[0]*100:.0f}%.", "MOST 3-POINT HEAVY TEAMS", rows,
         [f"{NAME[lo[1]]} shoot just {lo[0]*100:.0f}% from deep.", "More threes = bigger swings", "from one night to the next."],
         cap(f"🎯 {NAME[hi[0][1]].upper()} TAKE {hi[0][0]*100:.0f}% OF THEIR SHOTS FROM THREE", f"Most 3-heavy teams: {NAME[hi[0][1]]} {hi[0][0]*100:.1f}%, {NAME[hi[1][1]]} {hi[1][0]*100:.1f}%, {NAME[hi[2][1]]} {hi[2][0]*100:.1f}%. The other end: {NAME[lo[1]]} at just {lo[0]*100:.1f}%.", "a team that lives on threes has a wider range of outcomes game to game.", "Team that shoots too many or too few threes?", "#ThreePointers #NBATeams"), cover_t=5.8)
def dvp():
    G = sorted(((v["G"]["pts"]["allowed"], k) for k, v in B["dvp"].items() if "G" in v), reverse=True)
    hi, lo = G[:3], G[-1]
    rows = [[NAME[k].upper(), "guards score vs them", p1(v), "GUARD PTS / GAME"] for v, k in hi]
    spec("stat_dvp_guards", "MATCHUP WATCH", "Defense vs position is a core app feature and a common fan debate.",
         [NAME[hi[0][1]].upper(), "GIVE UP THE MOST"], "Points to opposing guards.", "MOST POINTS ALLOWED TO GUARDS", rows,
         [f"Least: {NAME[lo[1]]} at {p1(lo[0])}.", "Same player, different matchup,", "very different ceiling."],
         cap(f"🛡️ WHICH DEFENSE GIVES UP THE MOST TO GUARDS? {NAME[hi[0][1]].upper()}", f"Opposing guards average {p1(hi[0][0])} points a game against the {NAME[hi[0][1]]}, then {p1(hi[1][0])} vs {NAME[hi[1][1]]} and {p1(hi[2][0])} vs {NAME[hi[2][1]]}. Against the {NAME[lo[1]]}: only {p1(lo[0])}.", "the matchup moves a player's outlook more than most fans expect.", "Which defense would you want your guard to face?", "#Matchups #DefenseVsPosition"), cover_t=5.8)
def transition():
    pt = TR["pt"]["T"]; a = sorted(((v["Transition"][0], v["Transition"][1], k) for k, v in pt.items() if "Transition" in v), reverse=True)
    eff = sorted(((v["Transition"][1], v["Transition"][0], k) for k, v in pt.items() if "Transition" in v), reverse=True)
    m = a[0]; worst = eff[-1]; best = eff[0]
    if m[2] != worst[2]: return
    rows = [[NAME[m[2]].upper(), "run most often", f"{m[0]*100:.0f}%", "OF PLAYS IN TRANSITION"], [NAME[m[2]].upper(), "points per possession", f"{m[1]:.2f}", "LOWEST IN THE NBA"], [NAME[best[2]].upper(), "points per possession", f"{best[0]:.2f}", "HIGHEST IN THE NBA"]]
    spec("stat_transition_paradox", "STAT OF THE WEEK", "Surprising: the team that runs most is the least efficient doing it.",
         [NAME[m[2]].upper(), "RUN THE MOST"], "...and score the least doing it.", "FAST BREAK, BY THE NUMBERS", rows,
         ["Running a lot is not the same", "as running well.", "Check frequency AND efficiency."],
         cap(f"🏃 {NAME[m[2]].upper()} RUN MORE THAN ANY TEAM... AND SCORE LESS THAN ANY TEAM WHEN THEY DO", f"{NAME[m[2]]} play {m[0]*100:.0f}% of their possessions in transition (most in the NBA) but average just {m[1]:.2f} points per possession there (lowest). The {NAME[best[2]]} lead at {best[0]:.2f}.", "how often a team does something and how well it does it are two different questions.", "Does your team run too much?", "#Transition #FastBreak"), cover_t=5.8)
def assists():
    rows_ = sorted(((v[3], TR["names"][k], v[0]) for k, v in TR["cur"].items() if TR["names"][k] in STARS and v[1] >= 15), reverse=True)[:3]
    rows = [[n.upper(), tm, p1(a), "ASSISTS / GAME"] for a, n, tm in rows_]
    spec("stat_assist_leaders", "STAR WATCH", "Assist leaders among stars fans know; from tracking data.",
         [rows_[0][1].split()[-1].upper(), f"{p1(rows_[0][0])} ASSISTS"], "Most among the stars.", "TOP PLAYMAKERS AMONG STARS", rows,
         ["Assists need teammates who", "make shots. Look at the", "supporting cast too."],
         cap(f"🎯 {rows_[0][1].upper()} AVERAGES {p1(rows_[0][0])} ASSISTS", f"Top playmakers among the NBA's stars: {rows_[0][1]} {p1(rows_[0][0])}, {rows_[1][1]} {p1(rows_[1][0])}, {rows_[2][1]} {p1(rows_[2][0])}.", "an assist total is part passer, part teammates finishing.", "Who's the best passer in the league right now?", "#Assists #Playmakers"), cover_t=5.8)
def rebounds():
    r = sorted(((v[9], TR["names"][k], v[0], v[6]) for k, v in TR["cur"].items() if TR["names"][k] in STARS and v[1] >= 15), reverse=True)[:3]
    rows = [[n.upper(), tm, p1(c), f"{p1(rb)} REBOUNDS"] for c, n, tm, rb in r]
    spec("stat_rebound_chances", "STAR WATCH", "Rebound chances show who is actually near the ball; stars named are well known.",
         [r[0][1].split()[-1].upper(), f"{p1(r[0][0])} CHANCES"], "Rebound chances per game.", "MOST REBOUND CHANCES (STARS)", rows,
         ["Chances come before boards.", "Check both numbers", "to see who is being fed."],
         cap(f"🏀 {r[0][1].upper()} GETS {p1(r[0][0])} REBOUND CHANCES A GAME", f"A rebound chance is a board within reach. {r[0][1]} {p1(r[0][0])} ({p1(r[0][3])} grabbed), {r[1][1]} {p1(r[1][0])} ({p1(r[1][3])}), {r[2][1]} {p1(r[2][0])} ({p1(r[2][3])}).", "chances tell you who is positioned for boards, totals tell you who finishes them.", "Best rebounder in the league?", "#Rebounds #BigMen"), cover_t=5.8)
def howto():
    o = max(T, key=lambda k: T[k]["ortg"]); d = max(T, key=lambda k: T[k]["drtg"])
    rows = [["PACE", "possessions per 48", p1(T[o]["pace"]), NAME[o].upper()], ["OFF RTG", "points per 100 possessions", p1(T[o]["ortg"]), f"{NAME[o].upper()} (BEST)"], ["DEF RTG", "points allowed per 100", p1(T[d]["drtg"]), f"{NAME[d].upper()} (WORST)"]]
    spec("howto_team_ratings", "HOW TO", "Teaches the three team numbers in the app's Team totals page, with real examples.",
         ["3 NUMBERS TO CHECK", "BEFORE ANY GAME"], "Pace. Offense. Defense.", "HOW TO READ A TEAM IN 10 SECONDS", rows,
         ["Fast + weak defense = more shots.", "Slow + great defense = fewer.", "Check all three, every time."],
         cap("🧠 3 NUMBERS TO CHECK BEFORE ANY GAME", f"1) Pace: possessions per 48 min. 2) Off rating: points scored per 100 possessions ({NAME[o]} lead at {p1(T[o]['ortg'])}). 3) Def rating: points allowed per 100 ({NAME[d]} allow the most at {p1(T[d]['drtg'])}). All three are on the Team totals page.", "a game's script starts with team numbers, not just player numbers.", "Which number do you check first?", "#HowTo #NBA101"), cover_t=5.8)

def rim():
    ZD = B["zoneDef"]; lg = B["zoneLeague"]; lgp = lg[0] / lg[1] * 100
    r = sorted(((v[0] / v[1] * 100, k, v[1] / T[k]["g"]) for k, v in ZD.items() if k in T and v[1] > 300))
    lo, hi = r[:3], r[-1]
    rows = [[NAME[k].upper(), f"{a:.0f} rim shots allowed / game", f"{p:.1f}%", "FG% AT THE RIM"] for p, k, a in lo]
    spec("stat_rim_protection", "MATCHUP WATCH", "Rim protection is a team-defense debate fans argue about; from the shot-zone data on the app.",
         [NAME[lo[0][1]].upper(), f"ALLOW {lo[0][0]:.0f}% AT RIM"], f"League average: {lgp:.1f}%.", "TOUGHEST RIMS TO SCORE AT", rows,
         [f"Easiest: {NAME[hi[1]]} allow {hi[0]:.1f}%.", f"League average is {lgp:.1f}%.", "Shot quality matters too."],
         cap(f"🛡️ WHO PROTECTS THE RIM BEST? {NAME[lo[0][1]].upper()} ALLOW JUST {lo[0][0]:.1f}% AT THE RIM", f"Opponent field-goal percentage at the rim: {NAME[lo[0][1]]} {lo[0][0]:.1f}%, {NAME[lo[1][1]]} {lo[1][0]:.1f}%, {NAME[lo[2][1]]} {lo[2][0]:.1f}%. League average {lgp:.1f}%. The easiest rim to score at: {NAME[hi[1]]} at {hi[0]:.1f}%.", "where a defense gives up shots tells you more than how many points it allows.", "Best rim protector in the league: team or player?", "#RimProtection #NBADefense"), cover_t=5.8)
def ft_stars():
    out = []
    for p in json.load(open(f"{D}/players.json")):
        if p.get("name") not in STARS or not p.get("logc"): continue
        k = p["logc"]["k"]; rs = [dict(zip(k, r)) for r in p["logc"]["r"] if r[k.index("season")] == "2026-27" and r[k.index("st")] == "reg" and (r[k.index("min")] or 0) > 0]
        if len(rs) < 15: continue
        fa = sum(r["fta"] for r in rs) / len(rs); fm = sum(r["ftm"] for r in rs) / len(rs)
        out.append((fa, p["name"], p["team"], fm, len(rs)))
    r = sorted(out, reverse=True)[:3]
    rows = [[n.upper(), tm, p1(a), f"{p1(m)} MADE"] for a, n, tm, m, g in r]
    spec("stat_free_throw_trips", "STAR WATCH", "Who gets to the line is a star-power debate; from player game logs, stars only.",
         [r[0][1].split()[-1].upper(), f"{p1(r[0][0])} FT TRIPS"], "Free-throw attempts per game.", "MOST FREE THROWS AMONG STARS", rows,
         ["Getting to the line is a skill.", "It also keeps scoring steady", "on cold shooting nights."],
         cap(f"🎯 {r[0][1].upper()} GETS TO THE LINE {p1(r[0][0])} TIMES A GAME", f"Free-throw attempts per game among the NBA's stars: {r[0][1]} {p1(r[0][0])}, {r[1][1]} {p1(r[1][0])}, {r[2][1]} {p1(r[2][0])}. Made per game: {p1(r[0][3])}, {p1(r[1][3])}, {p1(r[2][3])}.", "a player who lives at the line has a higher floor than one who lives on jumpers.", "Who gets the most whistles, the star or the refs?", "#FreeThrows #StarPlayers"), cover_t=5.8)
def orb():
    hi = top("orb"); lo = top("orb", False, 1)[0]
    rows = [[NAME[k].upper(), k, f"{v*100:.1f}%", "OFFENSIVE REBOUND RATE"] for v, k in hi]
    spec("quiz_offensive_rebounding", "GUESS THE STAT", "Quiz: which team crashes the offensive glass; from the Team totals page.",
         ["BEST OFFENSIVE", "REBOUNDING TEAM?"], "Guess before the reveal.", "THE 3 BEST ON THE OFFENSIVE GLASS", rows,
         [f"Fewest second chances: {NAME[lo[1]]} at {lo[0]*100:.1f}%.", "Extra possessions add up", "over a whole game."],
         cap(f"🏀 WHO'S THE BEST OFFENSIVE REBOUNDING TEAM? 🤔", f"Offensive rebound rate: {NAME[hi[0][1]]} {hi[0][0]*100:.1f}%, {NAME[hi[1][1]]} {hi[1][0]*100:.1f}%, {NAME[hi[2][1]]} {hi[2][0]*100:.1f}%. The lowest: {NAME[lo[1]]} at {lo[0]*100:.1f}%.", "second chances are free possessions, and some teams build their whole style on them.", "Did you guess the right team?", "#Rebounding #NBATrivia"), cover_t=5.8)
def tov():
    hi = top("tov"); lo = top("tov", False, 1)[0]
    rows = [[NAME[k].upper(), k, p1(v), "TURNOVERS / GAME"] for v, k in hi]
    spec("quiz_turnovers", "GUESS THE STAT", "Quiz: which team gives it away most; from the Team totals page.",
         ["MOST CARELESS", "TEAM IN THE NBA?"], "Guess before the reveal.", "MOST TURNOVERS PER GAME", rows,
         [f"Fewest: {NAME[lo[1]]} at {p1(lo[0])}.", "Every giveaway is a shot", "the other team gets."],
         cap(f"🏀 WHICH TEAM TURNS IT OVER THE MOST? 😬", f"Turnovers per game: {NAME[hi[0][1]]} {p1(hi[0][0])}, {NAME[hi[1][1]]} {p1(hi[1][0])}, {NAME[hi[2][1]]} {p1(hi[2][0])}. The cleanest team: {NAME[lo[1]]} at {p1(lo[0])}.", "turnovers cost a shot attempt, so they hide inside scoring numbers.", "Which team would you guess?", "#Turnovers #NBATrivia"), cover_t=5.8)
def ftr():
    hi = top("ftr"); lo = top("ftr", False, 1)[0]
    rows = [[NAME[k].upper(), k, f"{v:.3f}", "FT ATTEMPTS PER SHOT"] for v, k in hi]
    spec("stat_free_throw_rate", "STAT OF THE WEEK", "Which teams live at the line; from the Team totals page.",
         [NAME[hi[0][1]].upper(), "LIVE AT THE LINE"], f"FT rate {hi[0][0]:.3f}.", "HIGHEST FREE-THROW RATE", rows,
         [f"Lowest: {NAME[lo[1]]} at {lo[0]:.3f}.", "Free throws are the most", "efficient shots in the game."],
         cap(f"🎯 {NAME[hi[0][1]].upper()} GET TO THE LINE MORE THAN ANY TEAM", f"Free-throw rate (attempts per field-goal attempt): {NAME[hi[0][1]]} {hi[0][0]:.3f}, {NAME[hi[1][1]]} {hi[1][0]:.3f}, {NAME[hi[2][1]]} {hi[2][0]:.3f}. Lowest: {NAME[lo[1]]} at {lo[0]:.3f}.", "free throws are the most efficient shots, so a high rate lifts a team's floor.", "Do these teams get friendly whistles?", "#FreeThrows #NBATeams"), cover_t=5.8)

# ---- Dec 30 additions: teammate-out, back-to-back splits, 4th-quarter scoring, corner threes, how-to defense vs position ----
import datetime as _dt
_STAR_ORDER = json.load(open(os.path.join(os.path.dirname(__file__), "..", "evergreen", "stars.json")))["players"]
_PL = None
def _players():
    global _PL
    if _PL is None: _PL = {q["name"]: q for q in json.load(open(f"{D}/players.json")) if "name" in q and q.get("logc")}
    return _PL
def _log(n):
    k = _players()[n]["logc"]["k"]
    return [dict(zip(k, r)) for r in _players()[n]["logc"]["r"] if r[k.index("season")] == "2026-27" and r[k.index("st")] == "reg" and (r[k.index("min")] or 0) > 0]
def _avg(rs, k): return sum(r[k] for r in rs) / len(rs)
def _fame(n): return _STAR_ORDER.index(n) if n in _STAR_ORDER else 999
def tmout():
    # star A in games star B (same team) missed vs games both played; past games only, dates cross-checked against B's own log
    c = []
    for n, q in _players().items():
        if n not in STARS: continue
        L = _log(n)
        for w in q.get("withouts") or []:
            b = w["name"]
            if b not in STARS or b not in _players(): continue
            bd = {r["d"] for r in _log(b)}; gd = {g["d"] for g in w["games"]}
            wo = [r for r in L if r["d"] not in bd and r["d"] in gd]; wi = [r for r in L if r["d"] in bd]
            if len(wo) >= 5 and len(wi) >= 10 and _avg(wo, "pts") - _avg(wi, "pts") >= 2.5:
                c.append((_avg(wo, "pts") - _avg(wi, "pts"), -(_fame(n) + _fame(b)), n, b, wo, wi))
    if not c: return
    c.sort(reverse=True); d, _, a, b, wo, wi = c[0]  # biggest jump among star pairs (>= 2.5 pts, >= 5 games without)
    ln = a.split()[-1]; bn = b.split()[-1]
    rows = [["POINTS", f"{len(wo)} games without {bn}", p1(_avg(wo, "pts")), f"VS {p1(_avg(wi, 'pts'))} WITH HIM"],
            ["SHOTS", f"{len(wo)} games without {bn}", p1(_avg(wo, "fga")), f"VS {p1(_avg(wi, 'fga'))} WITH HIM"],
            ["ASSISTS", f"{len(wo)} games without {bn}", p1(_avg(wo, "ast")), f"VS {p1(_avg(wi, 'ast'))} WITH HIM"]]
    spec("stat_teammate_out", "TEAMMATE OUT", "Star vs star on one team: what changes for one when the other sits. Both are stars.json names, past games only.",
         [ln.upper(), f"{p1(_avg(wo, 'pts'))} WITHOUT {bn.upper()}"], f"Versus {p1(_avg(wi, 'pts'))} when {bn} plays.", f"{ln.upper()} WHEN {bn.upper()} SITS", rows,
         [f"Minutes: {p1(_avg(wo, 'min'))} vs {p1(_avg(wi, 'min'))}.", f"Shots: {p1(_avg(wo, 'fga'))} vs {p1(_avg(wi, 'fga'))}.", f"Small sample: {len(wo)} games."],
         cap(f"🔄 {a.upper()} SCORES {p1(_avg(wo, 'pts'))} WHEN {b.upper()} SITS (VS {p1(_avg(wi, 'pts'))} WITH HIM)", f"In the {len(wo)} games {b} missed, {a} averaged {p1(_avg(wo, 'pts'))} points, {p1(_avg(wo, 'fga'))} shots and {p1(_avg(wo, 'ast'))} assists. In the {len(wi)} games they played together: {p1(_avg(wi, 'pts'))} points, {p1(_avg(wi, 'fga'))} shots, {p1(_avg(wi, 'ast'))} assists. Small sample, so treat it as a hint.", "when a co-star is out, the usage has to go somewhere.", f"Does {ln} look better with or without {bn}? One word.", "#TeammateOut #UsageRate"), cover_t=5.8)
def b2b():
    td = {}
    for n in _players():
        for r in _log(n): td.setdefault(r["tm"], set()).add(r["d"])
    pv = lambda d: (_dt.date.fromisoformat(d) - _dt.timedelta(days=1)).isoformat()
    c = []
    for n in _players():
        if n not in STARS: continue
        L = _log(n)
        if len(L) < 15: continue
        bb = [r for r in L if pv(r["d"]) in td[r["tm"]]]; rs = [r for r in L if pv(r["d"]) not in td[r["tm"]]]
        if len(bb) >= 5 and len(rs) >= 8 and _avg(bb, "pts") > _avg(rs, "pts"): c.append((_avg(bb, "pts") - _avg(rs, "pts"), n, _players()[n]["team"], bb, rs))
    c = sorted(c, reverse=True)[:3]
    if len(c) < 3: return
    c.sort(key=lambda x: _fame(x[1])); lead = c[0]
    rows = [[n.upper(), f"{len(bb)} back-to-backs vs {len(rs)} rested games", p1(_avg(bb, "pts")), f"PTS ON NIGHT 2 (VS {p1(_avg(rs, 'pts'))})"] for _, n, tm, bb, rs in c]
    ln = lead[1].split()[-1]
    spec("myth_back_to_back_stars", "MYTH", "Back-to-backs 'always hurt' is a classic fan argument; these stars scored MORE on the second night (stars.json names only).",
         [ln.upper(), f"{p1(_avg(lead[3], 'pts'))} ON BACK-TO-BACKS"], f"Versus {p1(_avg(lead[4], 'pts'))} with rest.", "STARS WHO SCORE MORE ON NIGHT 2", rows,
         [f"Small samples ({min(len(x[3]) for x in c)}-{max(len(x[3]) for x in c)} back-to-backs),", "so treat it as a hint,", "not a rule."],
         cap(f"🔥 THE BACK-TO-BACK MYTH? {lead[1].upper()} SCORES {p1(_avg(lead[3], 'pts'))} ON NIGHT 2 (VS {p1(_avg(lead[4], 'pts'))} RESTED)", f"A back-to-back means the second game of consecutive days. Stars scoring more on night 2: " + "; ".join(f"{n} {p1(_avg(bb, 'pts'))} vs {p1(_avg(rs, 'pts'))} rested ({len(bb)} games)" for _, n, tm, bb, rs in c) + ". Small samples, so a hint, not a rule.", "one tired night is not a trend, so check the split before you assume.", "Do back-to-backs really matter? YES or NO.", "#BackToBack #NBAMyths"), cover_t=5.8)
def q4():
    tr = json.load(open(f"{D}/tracking.json")); c = []
    for pid, rows in tr["qm"].items():
        n = tr["names"].get(pid)
        if n in STARS and len(rows) >= 20: c.append((sum(r[8] for r in rows) / len(rows), n, sum(sum(r[5:9]) for r in rows) / len(rows), len(rows), _players().get(n, {}).get("team", "")))
    r = sorted(c, reverse=True)[:3]
    rows = [[n.upper(), f"{p1(t)} pts a game, last {g}", p1(a), "4TH-QUARTER PTS / GAME"] for a, n, t, g, tm in r]
    spec("stat_fourth_quarter_scorers", "STAR WATCH", "Who scores in the 4th is a star-debate staple; quarter splits from the app's tracking data, stars only, last 20 games.",
         [r[0][1].split()[-1].upper(), f"{p1(r[0][0])} IN THE 4TH"], "Fourth-quarter points per game.", "TOP 4TH-QUARTER SCORERS (STARS)", rows,
         [f"{r[0][1].split()[-1]} gets {r[0][0]/r[0][2]*100:.0f}% of his points", "in the final 12 minutes.", f"Last {r[0][3]} games."],
         cap(f"🔥 WHO SCORES THE MOST IN THE 4TH? {r[0][1].upper()}: {p1(r[0][0])} A GAME", f"Fourth-quarter points per game over the last {r[0][3]} games: {r[0][1]} {p1(r[0][0])} (of {p1(r[0][2])} total), {r[1][1]} {p1(r[1][0])} (of {p1(r[1][2])}), {r[2][1]} {p1(r[2][0])} (of {p1(r[2][2])}).", "late-game scoring shows who the offense runs through when it matters.", "Who do you want with the ball in the 4th?", "#Clutch #FourthQuarter"), cover_t=5.8)
def zones():
    Z = B["zoneDef"]; ZL = B["zoneLeague"]  # opponent shots by zone: [fgm, fga] x 10 zones; zones order ra,paint,midL,midC,midR,c3L,c3R,a3L,a3C,a3R
    corner = lambda v: (v[11] + v[13]) / sum(v[1::2])
    acc = lambda v: (v[10] + v[12]) / (v[11] + v[13]) * 100
    sh = sorted(((corner(v), k) for k, v in Z.items() if k in T), reverse=True); lg = corner(ZL)
    hi, lo = sh[:3], sh[-1]
    rows = [[NAME[k].upper(), f"opponents hit {acc(Z[k]):.1f}% of them", f"{v*100:.1f}%", "OF SHOTS ALLOWED ARE CORNER 3s"] for v, k in hi]
    spec("quiz_corner_threes", "GUESS THE STAT", "Quiz: which defense leaves the corners open most; opponent shot-zone data from the app's Team pages.",
         ["WHO GIVES UP THE", "MOST CORNER 3s?"], "Guess before the reveal.", "MOST CORNER THREES ALLOWED (SHARE)", rows,
         [f"Fewest: {NAME[lo[1]]} at {lo[0]*100:.1f}%.", f"League average: {lg*100:.1f}%.", "The corner is the shortest three."],
         cap(f"📍 WHICH DEFENSE GIVES UP THE MOST CORNER THREES? 🤔", f"Share of opponent shots that are corner threes: {NAME[hi[0][1]]} {hi[0][0]*100:.1f}%, {NAME[hi[1][1]]} {hi[1][0]*100:.1f}%, {NAME[hi[2][1]]} {hi[2][0]*100:.1f}%. League average {lg*100:.1f}%. The fewest: {NAME[lo[1]]} at {lo[0]*100:.1f}%.", "the corner is the shortest three, so how a defense guards it shows up in shot quality.", "Did you guess right?", "#CornerThree #NBADefense"), cover_t=5.8)
def howto_dvp():
    F = sorted(((v["F"]["pts"]["allowed"], k) for k, v in B["dvp"].items() if "F" in v and k in NAME), reverse=True)
    hi, lo = F[0], F[-1]; avg = sum(v for v, _ in F) / len(F)
    rows = [[NAME[hi[1]].upper(), "give up the most to forwards", p1(hi[0]), "FORWARD PTS ALLOWED / GAME"], [NAME[lo[1]].upper(), "give up the least to forwards", p1(lo[0]), "FORWARD PTS ALLOWED / GAME"], ["THE GAP", f"league average is {p1(avg)}", p1(hi[0] - lo[0]), "POINTS BETWEEN THEM"]]
    spec("howto_defense_vs_position", "HOW TO", "Teaches the app's Defense vs Position page with the real top and bottom team.",
         [NAME[hi[1]].upper(), f"ALLOW {p1(hi[0])} TO FORWARDS"], f"{NAME[lo[1]]} allow just {p1(lo[0])}.", "HOW TO READ DEFENSE VS POSITION", rows,
         ["Pick the position, then", "look at what the defense", "allows to that position."],
         cap(f"🧠 HOW TO READ DEFENSE VS POSITION: {NAME[hi[1]].upper()} ALLOW {p1(hi[0])} TO FORWARDS", f"Opposing forwards combine for {p1(hi[0])} points a game against the {NAME[hi[1]]} but just {p1(lo[0])} against the {NAME[lo[1]]}. League average: {p1(avg)}. Open Defense vs Position in the app, pick a position and compare the team to the league line.", "a good matchup can be worth more than a good night of rest.", "Which defense do you fear most? One team.", "#HowTo #DefenseVsPosition"), cover_t=5.8)

def heat():
    P = json.load(open(f"{D}/players.json"))
    playing = {t["abbr"] for g in B["games"] for t in (g["away"], g["home"])}
    TH = {"pts": ([15, 20, 25, 30, 35], "PTS"), "reb": ([6, 8, 10, 12, 14], "REB"), "ast": ([5, 6, 8, 10, 12], "AST"), "fg3m": ([3, 4, 5, 6], "3PM")}
    best = {}
    for q in P:
        nm = q.get("name")
        if nm not in STARS or q.get("team") not in playing or q.get("status") != "Active" or not q.get("logc"): continue
        k = q["logc"]["k"]; rows = [dict(zip(k, r)) for r in q["logc"]["r"]]
        rows = sorted([r for r in rows if r.get("season") == "2026-27" and (r.get("min") or 0) > 0], key=lambda r: r["d"], reverse=True)
        for st, (ths, lab) in TH.items():
            avg = sum((r.get(st) or 0) for r in rows) / max(len(rows), 1)
            for t in ths:
                if t < 0.7 * avg: continue
                n = 0
                for r in rows:
                    if (r.get(st) or 0) >= t: n += 1
                    else: break
                if n >= 5 and ((nm, st) not in best or t > best[(nm, st)][1]): best[(nm, st)] = (n, t, lab, nm, q["team"], q.get("opp"), n * t / max(avg, 1))
    seen, picks = set(), []
    for v in sorted(best.values(), key=lambda v: -v[6]):
        if v[3] in seen: continue
        seen.add(v[3]); picks.append(v)
        if len(picks) == 3: break
    if len(picks) < 3: return
    rows = [[n.upper(), f"{tm} vs {opp}", f"{c}", f"GAMES IN A ROW WITH {t}+ {lab}"] for c, t, lab, n, tm, opp, _ in picks]
    top = picks[0]
    spec("heat_daily", "DAILY HEAT CHECK", "Daily streak card for players in tonight's games; streaks are history (no lines, no picks).",
         [top[3].split()[-1].upper(), f"{top[0]} STRAIGHT {top[1]}+ {top[2]}"], "Hottest streaks going into tonight.", "STREAKS GOING INTO TONIGHT", rows,
         ["Streaks are history, not a forecast.", "Check the matchup and the minutes", "before you read anything into it."],
         cap(f"🔥 DAILY HEAT CHECK: {top[3].upper()} HAS {top[1]}+ {top[2]} IN {top[0]} STRAIGHT", " ".join(f"{n} {c} straight with {t}+ {lab} (tonight: {tm} vs {opp})." for c, t, lab, n, tm, opp, _ in picks), "a streak tells you what happened, not what will; pair it with the matchup and minutes.", "Which streak ends first?", "#HeatCheck #NBAStreaks"), cover_t=5.8)
FN = dict(heat=heat, tmout=tmout, b2b=b2b, q4=q4, zones=zones, howto_dvp=howto_dvp, rim=rim, ft_stars=ft_stars, orb=orb, tov=tov, ftr=ftr, pace=pace, net=net, threes=threes, dvp=dvp, transition=transition, assists=assists, rebounds=rebounds, howto=howto)
for k in (want or FN):
    FN[k]()
for i, s in specs.items():
    json.dump(s, open(f"{OUT}/{i}.json", "w"), indent=1, ensure_ascii=False); print(i)
