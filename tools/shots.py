"""Demo screenshots of every BettingBot tab (fake data, temp data folder).

Usage (Linux or Windows):  BB_SRC=<path to BettingBot source> python tools/shots.py [output folder]
On a server without a screen, set QT_QPA_PLATFORM=offscreen."""
import json, os, random, sys, tempfile, time
from datetime import datetime, timedelta, timezone
from pathlib import Path
HERE = Path(__file__).resolve().parent
# the BettingBot source folder (default: a "BettingBot" folder next to this guide's folder)
sys.path.insert(0, os.environ.get("BB_SRC", str(HERE.parent.parent / "BettingBot")))
OUT = Path(sys.argv[1] if len(sys.argv) > 1 else HERE.parent / "docs" / ".gitbook" / "assets")
OUT.mkdir(parents=True, exist_ok=True)
from app import config as C
d = Path(tempfile.mkdtemp()); C.DATA_DIR = d; C.SETTINGS_PATH = d / "settings.json"; C.DB_PATH = d / "bets.db"
import copy
cfg = copy.deepcopy(C.DEFAULTS)
cfg.update(dry_run=True, paused=True, min_ev_pct=12, max_stake=100, daily_loss_cap=300, stake_round=0.5,
           balance_refresh_min=60, webhook_url="https://discord.com/api/webhooks/demo", diag_notice_seen=True,
           seen_version=C.DEFAULTS.get("seen_version"))
cfg["units"].update(unit_source="manual", unit=50, filter_max_odds=5)
for k, m in (("sportsbet", "live"), ("bet365_au", "dry"), ("tab", "live"), ("ladbrokes_au", "live"), ("neds", "dry")):
    cfg["books"].setdefault(k, {})["mode"] = m
cfg["books"]["pointsbetau"] = {"mode": "live", "min_ev_pct": 20}
cfg["stake_rules"] = [
    {"name": "No ice hockey", "enabled": True, "conditions": {"sports": ["Ice Hockey"]}, "action": {"type": "skip"}},
    {"name": "Big EV x1.5", "enabled": True, "conditions": {"ev_min": 30, "fair_max": 2.5}, "action": {"type": "multiply", "value": 1.5}},
    {"name": "Cap long odds", "enabled": True, "conditions": {"odds_min": 4}, "action": {"type": "cap", "value": 0.5}}]
cfg["multis"] = {"mode": "dry", "books": ["sportsbet"], "sports": ["Soccer"], "sizes": ["2", "2f"]}
cfg["dogs"] = {"on": True, "tracks": ["Romford", "Hove"], "races": {}, "gap": 10}
C.SETTINGS_PATH.write_text(json.dumps(cfg))
from app.db import BetDB
db = BetDB(C.DB_PATH)
random.seed(7)
now = datetime.now()
SAMPLE = [("Basketball", "NBA", "Boston Celtics v Miami Heat", "Player Points", "prop", "Jaylen Brown 25+"),
          ("Basketball", "NBA", "Denver Nuggets v Phoenix Suns", "Player Assists", "prop", "Jamal Murray 7+"),
          ("Soccer", "England Premier League", "Arsenal v Chelsea", "Total Cards", "total", "Over 4.5 Total Cards"),
          ("Soccer", "Spain La Liga", "Sevilla v Valencia", "Corners", "total", "Under 9.5 Corners"),
          ("American Football", "NFL", "Chicago Bears v Detroit Lions", "Player Receptions", "prop", "Amon-Ra St. Brown 7+"),
          ("Basketball", "NBL", "Sydney Kings v Perth Wildcats", "Line", "line", "Sydney Kings -4.5"),
          ("Ice Hockey", "NHL", "Toronto Maple Leafs v Boston Bruins", "Shots on Goal", "prop", "Auston Matthews Over 4.5"),
          ("Tennis", "ATP", "Sinner v Alcaraz", "Total Games", "total", "Over 38.5 Games")]
BOOKS = ["sportsbet", "tab", "ladbrokes_au", "neds", "pointsbetau", "bet365_au"]
for i in range(60):
    sp, lg, ev, mk, mt, sel = random.choice(SAMPLE)
    odds = round(random.uniform(1.7, 4.2), 2); fair = round(odds / random.uniform(1.08, 1.35), 3)
    placed = now - timedelta(days=random.uniform(0.2, 28), hours=random.uniform(0, 6))
    units = random.choice([0.25, 0.5, 0.75, 1, 1, 1.5]); stake = round(units * 50, 2)
    st = random.choices(["won", "lost", "void", "pending"], [44, 48, 3, 5])[0]
    if placed > now - timedelta(hours=10): st = "pending"
    payout = round(stake * odds, 2) if st == "won" else (stake if st == "void" else (0 if st == "lost" else None))
    close = round(odds * random.uniform(0.9, 1.04), 2)
    bid = db.add(placed_at=placed.isoformat(timespec="seconds"), event_time=(placed + timedelta(hours=3)).isoformat(timespec="seconds"),
                 sport=sp, league=lg, event=ev, market=mk, market_name=mk, selection=sel, book=random.choice(BOOKS),
                 odds=odds, stake=stake, fair_odds=fair, ev_pct=round((odds / fair - 1) * 100, 2), closing_odds=close,
                 status="pending", source="bot", units=units, unit_size=50, stake_type=random.choice(["normal"] * 5 + ["ladder"]), staking="units")
    if st != "pending":
        db.settle(bid, st, payout)
        db.update(bid, settled_at=(placed + timedelta(hours=4)).isoformat(timespec="seconds"))
for b, amt in (("sportsbet", 842.10), ("tab", 515.00), ("ladbrokes_au", 233.40), ("neds", 401.75), ("pointsbetau", 128.00), ("bet365_au", 960.00)):
    db.set_balance(b, amt)
STATUSES = [("placed", "bet placed · receipt 1234567"), ("dry-run", "dry run: would have placed"),
            ("skipped", "live EV 6.2% below min 12.00%"), ("no-match", "no Sportsbet line Sydney Kings -4.5 (Sportsbet has -3.5)"),
            ("alert-only", "medium confidence: names differ"), ("skipped", "rule 'No ice hockey': skip (don't bet)"),
            ("rejected", "price moved 2.40 → 2.10, no longer +EV")]
for i in range(30):
    sp, lg, ev, mk, mt, sel = random.choice(SAMPLE); stt, why = random.choice(STATUSES)
    o = round(random.uniform(1.8, 3.5), 2); f = round(o / 1.15, 3)
    db.log_attempt(event=ev, selection=sel, market_type=mt, book=random.choice(BOOKS), ping_odds=o, live_price=o, fair_odds=f,
                   ping_ev=15.0, live_ev=round((o / f - 1) * 100, 2), stake=25.0 if stt in ("placed", "dry-run") else 0,
                   mode="live" if stt == "placed" else "dry", status=stt, reason=why, league=lg, market=mk,
                   bookie_selection=sel, confidence="exact")
db.close()

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication
app = QApplication([])
from app.gui import MainWindow, apply_dark_theme
apply_dark_theme(app, "dark")
from app.picks import Pick
from app.engine import Outcome
w = MainWindow()
w.resize(1560, 960)
w.show()
for k in ("sportsbet", "tab", "ladbrokes_au", "neds", "pointsbetau", "bet365_au"):
    w._session_status(k, "linked from Chrome", True)
# feed
ft = w.feed_tab; fd = ft.feed
picks = []
utc = datetime.now(timezone.utc)
for i, (sp, lg, ev, mk, mt, sel) in enumerate(SAMPLE * 2):
    h, a = ev.split(" v ")
    o = round(1.8 + (i % 7) * 0.31, 2)
    p = Pick("betsniper", sp, lg, h, a, mk, mt, sel, BOOKS[i % 5], o, round(o / (1.12 + (i % 5) * 0.06), 3),
             starts_at=utc + timedelta(hours=1 + i), received_at=utc)
    picks.append(p)
fd.picks = fd.main_picks = picks
fd.health.state, fd.health.detail = "live", ""
outs = ["placed", "dry-run", "skipped", "no-match", "alert-only", "pending"]
for i, p in enumerate(picks):
    ft.first_seen[p.key] = datetime.now() - timedelta(minutes=i * 3)
    st = outs[i % len(outs)]
    ft.outcomes[p.key] = Outcome(st, p.book, {"placed": "placed $25.00", "dry-run": "dry run", "skipped": "live EV below min",
                                                "no-match": "no exact line at the bookie", "alert-only": "medium confidence",
                                                "pending": "waiting"}[st], 25.0, p.odds, "exact")
ft.only_mine.setChecked(False)
ft.render()
try:
    ft.set_health()
except Exception as e:
    print("health", e)

def shot(widget, name, full=None):
    QApplication.processEvents(); time.sleep(0.05); QApplication.processEvents()
    target = full or w
    if full is not None:
        full.adjustSize()
    target.grab().save(str(OUT / f"{name}.png"))
    print("saved", name)

pages = [("overview", w.overview), ("feed", ft), ("multis", w.multis_tab), ("dogs", w.dogs_tab), ("activity", w.activity_tab),
         ("bankroll", w.bankroll_tab), ("bets", w.bets_tab), ("stats", w.stats_tab), ("settings", w.settings_tab)]
def run():
    for b, amt in (("sportsbet", 842.10), ("tab", 515.00), ("ladbrokes_au", 233.40), ("neds", 401.75), ("pointsbetau", 128.00), ("bet365_au", 960.00)):
        w.db.set_balance(b, amt)
    ft.render()
    w.bankroll_tab.update_header(); w.bankroll_tab.refresh_rows()
    from PySide6.QtWidgets import QLabel
    for lab in w.findChildren(QLabel):
        t = lab.text()
        if str(d) in t or os.environ.get("BB_SRC", "~~") in t:
            lab.setText("C:\\Users\\You\\AppData\\Roaming\\BettingBot")
    for name, pg in pages:
        w.tabs.setCurrentWidget(pg)
        try:
            pg.refresh()
        except Exception:
            pass
        for _ in range(5):
            QApplication.processEvents(); time.sleep(0.05)
        shot(pg, name)
        inner = pg.widget() if hasattr(pg, "widget") and callable(pg.widget) and pg.widget() is not None else None
        if inner is not None:
            inner.resize(pg.viewport().width(), inner.sizeHint().height())
            QApplication.processEvents()
            inner.setAutoFillBackground(True)
            from PySide6.QtGui import QPixmap, QPainter, QColor
            pm = inner.grab(); bg = QPixmap(pm.size()); bg.fill(QColor("#0B0F17"))
            pt = QPainter(bg); pt.drawPixmap(0, 0, pm); pt.end()
            bg.save(str(OUT / f"{name}_full.png")); print("saved", name + "_full")
    # dialogs
    from app.gui_rules import RuleDialog
    from app.gui_health import SetupDialog
    from app.gui_licence import LicenceDialog
    from app.gui import BetDialog
    for name, mk in (("rule_dialog", lambda: RuleDialog(w, cfg["stake_rules"][1])), ("setup_dialog", lambda: SetupDialog(w)),
                     ("licence_dialog", lambda: LicenceDialog(None)), ("bet_dialog", lambda: BetDialog(w, w.cfg, 3080.0))):
        try:
            dlg = mk(); dlg.show()
            QApplication.processEvents()
            from PySide6.QtWidgets import QLabel as _L
            for lab in dlg.findChildren(_L):
                if "chrome_extension" in lab.text():
                    lab.setText(lab.text().replace(os.path.join(os.environ.get("BB_SRC", ""), "chrome_extension"), "%LOCALAPPDATA%\\Programs\\BettingBot\\chrome_extension"))
            for _ in range(5):
                QApplication.processEvents(); time.sleep(0.05)
            dlg.grab().save(str(OUT / f"{name}.png")); print("saved", name); dlg.close()
        except Exception as e:
            print("dialog failed", name, e)
    w._closing = True
    app.quit()
QTimer.singleShot(1500, run)
app.exec()
