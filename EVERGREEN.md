# Evergreen content runbook

Two scheduled tasks share a queue file, `evergreen/queue.json`.
- CREATOR (Sundays ~6:11 PM ET and Wednesdays ~6:11 PM ET): tops the queue up to 8 pending videos, two per day (slot "am" and slot "pm"), for the next days.
- PUBLISHER AM (daily ~12:31 PM ET) posts today's pending "am" item; PUBLISHER PM (daily ~7:03 PM ET) posts today's pending "pm" item. Each posts to Instagram, TikTok AND YouTube Shorts, then marks it posted.
- Posting rhythm per day: 8:23 AM recap, 12:31 PM evergreen, 7:03 PM evergreen (plus Sat blowout report, Sun week in review).

Never name sportsbooks. Results-only, framed as research, never advice. No tonight's picks, parlays, locks, or #NBABetting / #SportsBetting. Post only to Instagram account id 17841480704510652 (courtside.edge.app) with the Windsor.ai for Social Media connector. Never print or store secrets. Work without asking questions.


## VARIETY RULE (Dec 26, owner feedback: "it's only minutes, nothing else helpful or engaging") - READ FIRST
Every video belongs to ONE pillar. Look at the last 6 queue items and posted ids: never repeat a pillar back to back, and MINUTES is at most 1 of any 5 videos (the queue had 37 minutes videos in a row, do not do that again). Rotate through these pillars:
1. TEAM STYLE - pace, offense/defense rating, net rating, 3-point share, rebounding, turnovers (data: board.json teams[abbr].c).
2. MATCHUPS - defense vs position (board.json dvp[abbr][G|F|C][pts|reb|ast|fg3m].allowed), play types (tracking.json pt.T[abbr][Isolation|Transition|Spotup|Cut...] = [freq, ppp, pctl, poss]).
3. STAR WATCH - assists, rebound chances, passes (tracking.json cur[pid] = [tm,gp,min,ast,pa,pm,reb,oreb,dreb,rc,oc,dc,rcp]), shot zones (players.json shots / board.json zones). Stars only (stars.json).
4. GUESS THE STAT / QUIZ - the hook is a question ("FASTEST TEAM IN THE NBA?"), the answer lands on the rows slide. Drives comments.
5. HOW TO - teach one number from the app's pages (Team totals, defense vs position, Heat Check). Real example from the data, never a generic lecture.
6. TEAMMATE OUT - players.json withouts: how a player's stat line changed in games a teammate missed (stars only, past games only).
7. MINUTES / BLOWOUT myths and stats (the old pillar, max 1 in 5).
`studio/pillars.py DATA_DIR evergreen [pillar...]` builds ready-to-render specs for pillars pace, net, threes, dvp, transition, assists, rebounds, howto straight from the data (no hand-typed numbers): run it, render the ones not in `topics_used`, and extend it with new pillars (shots zones, withouts, rest/back-to-backs, second-half scoring) instead of writing minutes specs. Re-run it on each top-up: the numbers refresh, so the same pillar a few weeks later is a new story; skip any id used in the last 10 days.
Every caption ends with a question that invites a one-word reply (this/that, a team name, a number guess). Titles say something a fan can argue about. Never use data from games not yet played.

## Queue format
`{"items":[{"date":"2026-11-23","id":"myth_rest_days","title":"...","type":"myth|howto|stat","mp4":"evergreen/myth_rest_days.mp4","cover":"evergreen/myth_rest_days_cover.jpg","caption":"evergreen/myth_rest_days.txt","slot":"am|pm","status":"pending|posted","media_id":null}]}`
`topics_used` (same file) lists topic ids already covered so nothing repeats.

## CREATOR steps
1. Attach the repo (add_repo, access push, courtsideedgeapp-tech/courtside-media) and clone it. Download the live app data (public mirror, refreshed hourly) into a data folder with the shell or WebFetch: `https://courtsideedgeapp-tech.github.io/data/{board,tracking,players,record}.json` (board = teams, defense vs position, play types; tracking = per-player assists/rebound chances; players = game logs; record = graded history). The old artifact BjcjLESc4j84Qu8nPBQGZp is frozen: never read it.
2. Read `evergreen/queue.json`. Count items with status pending dated today or later. If 8 or more, stop with "queue full".
3. Slots: every day (America/Toronto), two per day ("am" then "pm"), after the latest dated slot already in the queue; fill until 8 pending exist. Never pair two videos of the same type on one day; make the pm video a different type and topic from the am one.
4. For each slot pick the PILLAR by the Variety rule below (never by habit). Pick a topic NOT in `topics_used`.
5. Ground every video in a REAL, RECOGNIZABLE example (see Relevance rule) from record.json when the topic allows it (a final-score blowout and a starter's minutes, a total vs its line, a Heat Check result). Re-check every number against the record before using it. Never use data about games not yet played. A pure concept video is fine when no real example fits, but never invent a number.
6. Write a spec JSON `evergreen/<id>.json` and render: `python3 -I studio/series.py spec evergreen/<id>.json evergreen/<id>.mp4`. Slide kinds: hook (lines, colors, size, sub), text (head, lines max 4, foot), stat (kick, name, big, bigsub, lines), rows (kick, 3 rows of [title, sub, big, label]). Colors are names: GOLD, INK, RED, GREEN, OR, MUTED. Keep 3-4 slides, 14-20 seconds total. Hook = short punchy claim; last slide = THE TAKEAWAY. The renderer rejects banned terms and requires "Research, not betting advice" in the caption. Caption: emoji-filled, fun, SEO-friendly, a question at the end, 6-8 hashtags (#NBA #NBAStats #BasketballAnalytics #CourtsideEdge #LearnBasketball plus topic tags).
7. Look at the cover jpg (Read tool) for overflow or clipping; fix the spec and rerun if needed.
8. Add the items to the queue (status pending), append topic ids to topics_used, commit (all files) and `git push origin HEAD:main`. Verify each mp4 and cover returns 200 at https://raw.githubusercontent.com/courtsideedgeapp-tech/courtside-media/main/evergreen/<file>.
9. Finish with ONE short message: the new videos (date, title, type) and the TikTok-ready raw URLs.

## PUBLISHER steps
1. Attach the repo (add_repo push) and clone. Read `evergreen/queue.json`. Today = `TZ=America/Toronto date +%F`.
2. Find the EARLIEST item with date <= today (overdue items count, post them today), status pending and slot equal to this task's slot (AM task = "am", PM task = "pm"; items without a slot count as "am"). None: stop with "nothing due". (Dec 8 fix: publishers kept skipping overdue items, so whole days were missed.)
3. Verify mp4 and cover URLs return 200. Post: execute_action, connector "instagram", action "create_video_post", account "17841480704510652", params video_url (raw mp4 URL), cover_url (raw cover jpg URL, REQUIRED, never post without it), caption (the .txt file exactly), share_to_feed true.
3b. SEED THE COMMENTS (do not skip). Right after the Reel publishes, post ONE first comment on it: execute_action, connector "instagram", action "create_comment", account "17841480704510652", params {media_id = the media id returned in step 3, message}. Message = a short, specific question about the video's star or topic that invites a one-word reply (for example "Quick vote: would you have sat him in the 4th? Reply YES or NO 👇"). No links, no pick or line talk, no sportsbooks, no asking people to follow. If it fails, skip it; never retry more than once.
4. TikTok is LIVE again (ban ended 2026-12-07; never write "paused"). TikTok via the ScheduleNChill connector (ToolSearch "schedulenchill"): get_accounts (tiktok account, currently id 372), get_tiktok_creator_info (can_post must be true), upload_media source "url" = raw mp4 URL (filename = the mp4 name, alt_text = title, folder "evergreen"), schedule_post when "now", account_ids [id], media_ids [media_id], content = the .txt caption exactly, platform_options [{account_id, options:{privacy_level:"PUBLIC_TO_EVERYONE", allow_comment:true, allow_duet:false, allow_stitch:false}}]. After ~60 s get_post must show published; retry_post once if failed. No TikTok sound needed (video has its own beat). A TikTok failure must not undo the Instagram post.
5. YouTube Short. FIRST TRY Windsor (free plan allows only 1 upload/day, so expect an error after the first; own upload path, avoids ScheduleNChill's shared daily upload limit): if the Windsor youtube connector is connected (get_connectors lists "youtube"), execute_action connector "youtube", action "upload_video", params {video_url: the raw GitHub mp4 URL, title: item title or caption first line (max 100 chars), description: the .txt caption + a line `📲 More NBA stat breakdowns on Instagram: @courtside.edge.app` + a final line `#Shorts`, tags:["NBA","NBAStats","LearnBasketball","CourtsideEdge","Shorts"], category_id:"27", made_for_kids:false, privacy_status:"public"}. Save the returned video id as youtube_post_id. IF Windsor youtube is not connected or the call errors, FALL BACK to ScheduleNChill exactly as written below. (Fallback, original step:) YouTube Short via ScheduleNChill: account = the youtube one from get_accounts (currently id 373). Reuse the media_id from step 4; if step 4 was skipped, first upload the mp4 with upload_media (source "url", filename = the mp4 name, alt_text = title, folder "evergreen") and use that media_id. schedule_post when "now", content = the .txt caption + a line `📲 More NBA stat breakdowns on Instagram: @courtside.edge.app` + a final line `#Shorts`, options {title: item title or caption first line (max 100 chars), tags:["NBA","NBAStats","LearnBasketball","CourtsideEdge","Shorts"], privacy:"public", category:"27", made_for_kids:"no", altered_content:"no"}. get_post after ~60 s must show published; retry_post once. A YouTube failure must not undo the other posts.
6. Set status posted, media_id, tiktok_post_id and youtube_post_id, commit, push.
7. Finish with ONE short message: title, Instagram media id, TikTok and YouTube post ids and status.

## Invite call to action (all evergreen videos)
The app is invite-only; signup is by comment. Every spec sets `"endsub": "Comment INVITE for early access."` and every caption includes the line `🔑 Invite-only beta (free app): comment INVITE and we'll send you one.` just before the Research disclaimer. Keep videos under ~12 seconds; the brand line "DO THE HOMEWORK." stays on every end card and in every caption; open with the star or the surprising number in the first second.

## Relevance rule (READ BEFORE PICKING ANY EXAMPLE)
Examples must be about things our audience already cares about. A fringe starter (e.g. Julian Reese) is NOT interesting even if his minutes drop is the biggest in the data. Never rank by "biggest drop" alone.
- Only NAME a player who is in `evergreen/stars.json`, or who was a Heat Check / top-pick subject 3+ times in the last 14 days of record.json. Anyone else: skip the example.
- Prefer: stars and well-known starters, hyped rookies (Flagg, Harper, Boozer), marquee teams and primetime games, and stories fans will have already seen (a star sitting out a blowout 4th quarter, a huge total, a famous upset).
- Rank candidates by name recognition first, then by size of the effect. Pick the best of the top 5, not the largest number.
- If no recognizable example fits, use a team-level or game-level story (team scores, totals vs line, blowout margins) or a clean concept video. Never fall back to an obscure name.
- Hook line must work without knowing the player: lead with the idea, then the star.
- Before rendering, say in the spec comment why a fan would care. If you cannot, pick another example.

## Topic bank (pick unused; add more in the same spirit)
Myths: rest days mean a star sits; home court boosts every stat; back-to-backs always hurt; last game predicts the next; season average is the truth; a big game total lifts everyone; revenge games; starters always play 30+; a hot shooter stays hot; one big game changes a role.
How-to: read a box score in 10 seconds; role beats raw numbers; pace and game totals; variance (why one game proves nothing); foul trouble; garbage time; usage vs minutes; sample size; home/away splits; what a minutes restriction does.
Stat of the week: the biggest minutes drop in a blowout; the closest total vs its line; the week's most surprising result (hit or miss), explained with the minutes or game script.

## Thumbnail rule (frame 0 is the TikTok thumbnail)
TikTok has no cover option via ScheduleNChill, so frame 0 IS the thumbnail. The hook slide must name the star and the number (e.g. "WEMBANYAMA / PLAYED 21 MIN"), never a generic headline alone.

## Thumbnail and CTA size rule (owner feedback, Nov 29)
- The cover/thumbnail must always give context about the video (what it is plus the star or number). It must NEVER be the "INVITE-ONLY BETA" / "COMMENT INVITE" call to action. The invite CTA lives only on the end card and in the caption.
- Keep the end-card INVITE word modest (recap.py uses 200px, not 330) so it reads as a call to action, not the headline.
- Hook text stays at or below 170px in evergreen specs; for a stat or data video, set `"cover_t"` in the spec to a settled frame of the data slide (hook duration + about 2.2 s) so the cover shows the numbers. Posted Reels keep their old covers (Windsor cannot change them).


## Growth rules (Dec 1, 2026) - NOTE: the VARIETY RULE above overrides any "minutes first" advice below; keep the star-plus-number hook, but spread pillars.
The Instagram account has 1 follower and almost every Reel gets under 5 views with ~100% skip rate. Fix the first second:
- Frame 0 and the cover: a STAR NAME plus a NUMBER (for example "DURANT PLAYED 25 MIN"), never the account name or a label like "STAT OF THE WEEK".
- Lead with the story a fan already knows (a star sitting a blowout 4th quarter, a famous upset). Concept videos (myths) outperform recaps, so favour myth and star-minutes videos over howto.
- Captions: first line is a hook a stranger would stop for. Ask one question. Keep the invite line.
- No prop lines, no season win records, no 'locks' language in any public caption.
- Never buy followers or engagement.

### Growth update (Dec 1 run 1)
- Best 14-day Reels: myth "hot streak" (37 views, 61% skip), Durant/Maxey blowout stat (19 views, 77% skip), blowout report (15). Pick-list recaps: 0-3 views, ~100% skip. So: myths and star-minutes stories first, never pick-list recaps.
- Dropped totals-vs-line topics (stat_low_total, howto_overtime_totals): gambling-adjacent and no traction. Creator: do not make totals/line videos; prefer myth topics about hot streaks, rest, star minutes.

### Growth update (Dec 2 run 2)
- 14d data: 1 follower; best Reels = hot-streak myth 37 views, LeBron "one monster game" myth 21, Durant/Maxey blowout stat 19 (skip 61-77%). Story-of-the-night Heat Check recaps 0-10 views, 100% skip. YouTube: Durant/Maxey stat got 217 views, far above anything else (Wemby 50, LeBron myth 12 so far) so named-star minutes stories travel best there.
- Queue reordered: myths and named-star minutes stats first, one howto at the end, howto_garbage_time dropped. Overdue 12-01 slots were re-dated. Creator: keep howto to at most 1 in 8, pair every day as myth + star-minutes stat, and put the star name AND the minutes number in the hook line.

### Growth update (Dec 3 run 3)
- LeBron "one monster game" myth: 24 IG views, 369 YouTube views (best yet). Star name + a number in the hook is the pattern; keep it. 14d IG views ~207, all from non-followers, 0 shares/saves, so ask the end-card question in a way that invites a reply, not a share.
- Publishers missed 12-02 pm and all of 12-03. Queue re-dated to 12-04..12-08. Creator: do not stack more than 8 pending; publishers: if a slot is overdue, post it today instead of waiting.

- Dec 4: the recap fallback caption (no 20+ pt blowout) got 0 views; it now names the biggest minutes drop. Myths and stat videos with a named star keep winning (hot streak 37, LeBron 24, Durant/Maxey 19 IG views). Heat Check-style recaps stay at 0-3 views. Keep one named-star myth or stat per day.

- Dec 5: publishers missed 12-04 pm and 12-05 am/pm; queue re-dated to 12-06..12-09. Tatum myth had the lowest skip rate (50%): a star name plus a "last game vs next game" number in the hook keeps working. Recap fallback caption now names any star whose minutes moved 3+ either way.

- Dec 6: Week in Review (win-record slide and caption, 10-10 / 84-46) breaks the no-records rule and got 6 views at 83% skip; Sunday post is switched off in WEEKLY.md and the caption no longer shows records. Blowout Report stays (15 views). Queue unchanged: myth am + named-star stat pm already scheduled through 12-09; today's pm Flagg slot is overdue, publish it today.

### Growth update (Dec 7 run 7)
- 14d IG: 1 follower, ~100 views, 0 shares/saves. Recaps naming obscure players (Mo Bamba 3 min, Queta 19 min) got 0-1 views. Rule: NEVER name a non-star in a recap or evergreen caption; recap.py now only names players in evergreen/stars.json, else uses a game-level blowout line.
- Best remains star + number myths/stats (LeBron 24 views IG / 492 YT, Durant+Maxey 19 / 218 YT, Tatum 7 views with 50% skip).

### Growth update (Dec 8 run 8)
- 14d IG: 1 follower, ~120 views, 0 shares/saves, no outside comments. The Dec 8 recap naming Haliburton (a star) got 8 views in under 8 hours, the best recap since Dec 1, so the stars-only naming rule is working. Obscure-name recaps (Bamba, Queta) stay at 0-1.
- Publishers missed Dec 6 pm, Dec 7 pm, Dec 8 am and Dec 8 pm. Publisher step 2 now catches up overdue items; pending items re-dated to Dec 9-13 (myth am + star stat pm, howto last). Creator: top up from Dec 9 forward.
- Best formats unchanged: star + number myth or minutes stat. Next test: put the star's name in the very first caption line of every myth (already the pattern) and keep recap hooks star-only.

### Growth update (Dec 9 run 9)
- 14d: IG 129 views (about 5 reach/day, 1 follower, 0 shares/saves) vs YouTube 881 views. YouTube Shorts is where named-star myths/stats travel (LeBron 492, Durant+Maxey 218), so never skip the YouTube step. IG reach stays tiny until followers exist, so the owner's daily outside-account comments (with a real stat) are the main IG lever.
- Keep: star name + number in the first caption line; stars-only naming in recaps. Still no totals/line topics, no records.
- Publishers keep missing slots (Dec 9 pm Flagg not posted by 8:47pm ET). Publisher: post the earliest overdue item first, then today's.

### Growth update (Dec 10 run 10)
- 14d: IG ~128 views, 1 follower, 0 shares/saves; YouTube 890 views. No IG post on Dec 10 (recap blocked by ungraded record, evergreen publishers missed). Pending queue re-dated to Dec 11-14. Publishers: if several slots are overdue, post the earliest one per run and do not wait for the exact slot time.

### Growth update (Dec 11 run)
- Named-star myths with one number still best on IG (Barnes 10 views/67% skip on 12-11). YouTube spike on 11-30/12-02 did not repeat (later posts 2-4 views), so do not over-read it.
- Creator, next top-up: make a "two stars in a 50-pt blowout" stat from CLE 89, MIA 139 on 12-10 (James Harden 26 min vs 34 usual, Bam Adebayo 23 vs 34), same format as Durant/Maxey (best stat so far). Verify numbers in record.json first.

## Growth note Dec 12
Low-scoring games are the missing mirror of the blowout story: BOS played a 178-total-point game on 12-11 and Derrick White logged 36 min (usually 30), Paul George 37 (usually 31). Next top-up: one stat video "slow game, stars play MORE" with those numbers (both are in stars.json-class names; confirm George in stars.json first). Blowout winner for 12-10 MIA/CLE is inconsistent between notes; verify in record.json before using.

## Growth note Dec 13
Followers 1 -> 2 (first gain in 12 days). Same pattern: star + number myths/stats 7-24 views, recaps and lists 0-2. 12-13 recap (MEM 136, MIL 103, game-level line) got 0 views at the time of the check; too early to judge. Pending queue re-dated to 12-14..12-18 (myth am + star stat pm, howto last) because 12-11 and 12-12 slots were still unposted. Next top-up: DEN 137, UTA 123 on 12-12 (Markkanen 23 min vs 31 usual in a 14-pt game, "even a mid-sized margin trims a starter"), confirm Markkanen is in stars.json first.

## Growth note Dec 14
Windsor Instagram reads are paused until 2 of the 3 connected Windsor accounts are removed or the plan is upgraded; growth runs cannot measure or reply to comments until then. Next top-up idea: 12-13 LAC @ SAS overtime (LAC 106, SAS 111): Tobias Harris 15 min (usually 26), Kris Dunn 14 (usually 24), Brook Lopez 0 pts in 27 min (avg 13.1). Check stars.json before naming; Derrick White 36 min vs 30 usual (BOS) is the safer star example.

## Growth note Dec 20
No prop wording in hashtags: never use #PropMyths (replaced with #NBAMinutes in pending captions Dec 20). Next top-up idea, from the Dec 19 final box: Cooper Flagg 48 pts in 33 min (DAL 128, CHI 107), a huge night without huge minutes. Re-check numbers before use.
