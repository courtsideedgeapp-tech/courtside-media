# Weekly runbook

Same setup as DAILY.md steps 1-2 and 7-8 (record.json, clone, push, raw URL check, Windsor post). Never name sportsbooks.

## Week in Review (Sundays ~2 PM ET) and Blowout Report (Saturdays ~12:45 PM ET)
1. Render both with `python3 -I studio/series.py weekly RECORD_JSON posts/weekly`. Files: week_review_END.mp4/.txt/.json and blowout_report_END.mp4/.txt/.json, where END is the last graded day.
2. (Dec 6 growth change: do NOT post week_review on Sundays. It shows win records and hit rates, which public posts must not show, and it gets 0-6 views. Only the Saturday blowout_report posts.) For the one that belongs to today's run (Sunday: week_review, Saturday: blowout_report): skip if END is already in ledger.json under that key; otherwise post as a Reel with the .txt caption exactly and cover_url = raw URL of the matching *_cover.jpg (same folder, push it with the mp4; never post without a cover), then add END to the ledger and push.
3. If blowout_report reports "skip" (fewer than 3 qualifying blowouts), say so and do not post.
4. Finish with ONE short message: what posted, media id, and the raw URL of the file for TikTok.

## Weekly Selection Tips (Sundays ~2 PM ET) - REPLACES the daily recaps and the Week in Review (Dec 13, owner request)
Goal: one video a week that teaches viewers how to make better selections using Courtside Edge data. Education and research only.
1. Read data/record.json from the Courtside Edge artifact (Artifact read with out_dir; it is over 1 MB, never print it inline). Use the last 14 to 28 graded days.
2. With python, find 1 to 3 patterns that help people pick better, using only real numbers: e.g. how often players with a Minutes slipping / Blowout risk / Teammates push the other way / Line already moved / Early season flag finished below their average minutes or stat, versus players with no flag; which stat types (REB+AST vs PTS) had the widest misses; how big blowouts changed star minutes. Re-check every number against record.json.
3. Build a 4-slide spec (hook names a star or a clear number in the first second; slide 2 the pattern with the real numbers; slide 3 'WHAT TO CHECK' two or three concrete checks (minutes trend, game script/spread, flags, line movement); last slide THE TAKEAWAY). Same render and guardrails as EVERGREEN.md creator steps (stat/myth format, cover with context, 'Do the homework.' end card, invite CTA).
4. Rules: never list the app's picks, win/loss records or hit rates; never name sportsbooks; no lock/parlay language; frame as research ('what the data says to check'), end caption with 'Research, not betting advice. Do the homework!' and a question.
5. Post to Instagram (Windsor, cover_url required), TikTok (ScheduleNChill account 372, run it, never mark paused) and YouTube Short (Windsor upload_video first, ScheduleNChill 373 as fallback). Record ids in ledger.json under key weekly_tips and push. Skip if this week's END date is already in the ledger.
6. Finish with ONE short message: the pattern, the numbers used, and the Instagram, TikTok and YouTube result.
