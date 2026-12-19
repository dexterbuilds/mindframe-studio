# कहानी पिटारा: living strategy notes (views + money)

Owner's goal (2026-12-10): the most views and monetization as fast as possible, and every piece of content monetized.
Claude's daily study task (05:30 IST) researches and updates this file; the writer task and the 8 AM report read it.
Rules that never bend: made-for-kids stays on (COPPA), AI rules in GROWTH_PLAYBOOK.md section 11 (re-checked 2026-12-12), no misleading
content. Facts marked (verify) still need a primary source.

## Money map (where each view can earn)

| Platform | How it pays | Gate | Status |
|---|---|---|---|
| YouTube Shorts | Shorts Creator Pool ad share (non-personalized on made-for-kids; kids RPM is the lowest niche, ~$0.33 worldwide, vendor figure) | Applicants from 1 Feb 2027: 1,000 subs + 20M qualified Shorts-feed views in 90 days; members also need a rolling 10M in 90 days to keep the Shorts share ([YouTube](https://support.google.com/youtube/answer/12843009)) | far: feed share 0% |
| YouTube long-form | Watch-page ads; mid-rolls on 8+ min videos (no made-for-kids exception stated, [YouTube](https://support.google.com/youtube/answer/6175006); confirm in the Monetization tab once in YPP) | Applicants from 1 Feb 2027: 1,000 subs + 8,000 public long-form watch hours in 365 days ([YouTube](https://support.google.com/youtube/answer/12843009)); Shorts-feed views never count. That is ~1,315 watch minutes a day for a year. The 500-sub fan-funding tier is useless to us: memberships, Super Thanks, Super Chat are off for made-for-kids | **first compilation 2026-12-13 (1 view): the only YouTube gate in reach** |
| Facebook | Content Monetization: pays per qualified view on reels, stories, photos, text ([Meta](https://creators.facebook.com/tools/facebook-content-monetization?locale=en_US)) | Invite-only; ask via Professional dashboard > Monetization. No public follower threshold. Qualified view = content 10 s+, watched 5 s+ ([Meta, Mar 2026](https://creators.facebook.com/blog/new-tips-to-help-you-earn-on-facebook-content-monetization)). Stars are closed to child-focused accounts ([Meta](https://www.facebook.com/business/help/300444652164185)); the Content Monetization page states no such rule (research/2026-12-16.md). Non-public videos do not earn; mixed-language reels may not | **blocked: our 23 videos do not show to the public (idea 1)**; interest form not yet sent (owner) |
| Instagram | Brand deals via Creator Marketplace. Gifts and subscriptions are open in India but **closed to accounts that primarily post content focused on children** ([gifts](https://help.instagram.com/738469380549477), [subscriptions](https://help.instagram.com/478012211024479)). Bonuses invite-only; no official page offers India a reel-ads share | Marketplace: 1,000 followers, 18+, public professional account ([Instagram](https://help.instagram.com/1389278101788752)) | join at 1,000 followers (owner) |
| Off-platform | Kids-safe brand deals (books, learning toys, apps), storybook e-books, licensing to kids apps | audience size | later |

## Ideas ranked by speed to money

1. **Facebook: post through Buffer's free plan, then ask for monetization (owner's OK: account + code).** Our Meta app is in
   Development mode, so its posts are visible only to people with a role on it
   ([Meta](https://developers.facebook.com/docs/development/build-and-test/app-modes)); views are stuck at 16 since Dec 10.
   Going Live is blocked until Business Verification, which needs a registered business (owner, 2026-12-17). Buffer's
   [free API](https://buffer.com/api) posts Facebook reels through its own app: test one reel by hand, open it in a private
   window, then switch the bot over. Once visible: send the Content Monetization interest form and read Business Suite >
   Monetisation > View Page eligibility. Steps: research/2026-12-17.md. Creator Fast Track is closed to us (20K followers
   elsewhere, [Meta](https://creators.facebook.com/creator-fast-track)).
2. **Follow up the breakouts (owner's OK: queue order).** "मैडम ने जानबूझकर ग़लती क्यों की?" (Tue 09:00, 1,208 Instagram
   views) and "बिना ढूँढे बीरबल ने चोर कैसे पकड़ा? 👑" (Wed 19:00, 1,116, skip 32%) against a median of ~145: both "why/how"
   puzzles, one per slot, so the time is not the lever. Five undated school stories sit in an 88-video queue: give three
   of them 19:00 slots by Dec 22. Re-check both Sun 2026-12-20. (research/2026-12-16.md, 2026-12-18.md)
3. **Rewatch hooks (writer, live from 2026-12-13).** Instagram tests each reel on ~110-160 accounts, then stops; the
   one reel that grew on day 2 (मूँछ, 155 -> 274) was rewatched (81.4 s average on 58.7 s). Watch time and sends are
   what Instagram ranks on; our sends are 0. See Writer rules. (research/2026-12-13.md)
4. **Instagram pass, built 2026-12-13 (owner: "do your best to increase views on Instagram").** Caption "send to a
   parent" line removed (share bait), queued captions refreshed; end card 4 s -> 2.5 s for new renders; script prompt
   asks for a puzzle hook, an early fair clue and a loop ending; analytics pulls `reels_skip_rate` and learnings.md
   lists the reels people stayed with longest
   ([Meta](https://developers.facebook.com/documentation/instagram-platform/reference/instagram-media/insights)).
   Judge on 2026-12-20: Instagram watch %, skip rate and day-2 growth against week 1.
   **Built 2026-12-18 (owner OK):** grid cover = the 1.0 s frame with the hook card (`cover_ms: 1000`, `thumb_offset`,
   [Meta](https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-user/media)). Frame 0 had no card. (research/2026-12-18.md)
5. **Long-form compilations on YouTube (first one posted 2026-12-13: "9 नई हिंदी कहानियाँ", 1 view).** One series per
   video, 10-15 min, a fresh narrated intro, title card and one-line link between stories, own chapter titles (YPP
   reused-content rule; [Shorts originality change ~1 Oct 2026](https://9to5google.com/2026/10/02/youtube-wont-recommend-unoriginal-shorts/)).
   Hindi Fairy Tales (12.3M subs) posts only 10-17 min videos. Judge on watch hours, not views. (research/2026-12-11.md, 2026-12-14.md)
   **Owner's OK needed (2026-12-15):** v2 Shorts are 30-40 s, so channel.yaml's 8-12 parts now make ~5-8 min, under
   the 8-min mid-roll line. Build by length (`min_seconds: 540`, ~15-18 parts), and add a 2nd weekly compilation once
   15+ parts are left over. (research/2026-12-15.md)
   **Thumbnails built 2026-12-18 (owner OK):** 8 drawn 16:9 scenes with a big Devanagari title (2 per series + mix,
   tools/make_thumbs.py, channels/kids_stories/thumbs/), taken in turn; was a pillarboxed 9:16 frame. A 2nd weekly
   compilation, when added, goes out ~12:00 (owner OK). No A/B testing on made-for-kids
   ([YouTube](https://support.google.com/youtube/answer/16391400)). (research/2026-12-18.md)
6. **Twist-tease titles on every Short (writer, live now).** In our genre the Shorts with 0.5M-1.4M views ask a
   question or state the surprise; a tiny channel's Khichdi Short asked one and reached 1.26M by Dec 18 (58K on Dec 11). See
   Writer rules.
7. **YouTube Shorts get no feed tests (Shorts feed 0%, Studio 2026-12-11).** Views count the moment a Short starts
   ([YouTube](https://support.google.com/youtube/answer/12220281)), so 0-6 views = not shown, not swiped away; hooks
   cannot fix it yet. Owner, read-only, ~5 min: Studio > Analytics > Shorts for the 5 newest: feed share, "Stayed to
   watch". Still 0% on 2026-12-28 (~45 Shorts): owner decides on a 2-week clean-channel test that takes the new Shorts
   instead of this repurposed one (never both channels: repetitive-content risk). Blog-level evidence only.
8. **Series playlists** (बीरबल फ़ाइल्स, सच्चे हीरो, तेनाली राम, दादी की कहानियाँ): binge sessions raise watch time and
   subscribers. YouTube Studio, one-time setup, then the bot adds each new video (needs the youtube scope; verify).
9. **Shorts gate (20M feed views in 90 days for us, since we apply after 1 Feb 2027):** 3-4 a day x 90 days =
   270-360 Shorts, so 56K-74K feed views per Short. Not reachable while feed share is 0%. Sequel winners within 7 days (playbook
   rule 5), re-hook flops after 30 days.
10. **Brand deals:** children's books, learning toys, school supplies. Start at 1,000 Instagram followers (Creator
   Marketplace), not 50K subs. Made-for-kids paid promotions have extra rules (verify before any deal).

## Writer rules from the study (applied automatically)
- **Instagram test now:** does a surprise in line 1 (both halves of something that doesn't fit) beat a scene-setting line 1
  ("एक दिन...")? Uses reels already made, so no script has to change; result 2026-12-28. Details: research/instagram-lab.md (daily
  `ig-reach` run; it keeps this line current).
- Instagram AI label `is_ai_generated=true` on every post (live since 2026-12-12; Meta drops unlabelled realistic AI,
  "realistic-sounding audio" included, from recommendations). YouTube stays `synthetic_media: false` (animation is
  exempt, [YouTube](https://support.google.com/youtube/answer/14328491)). (research/2026-12-12.md)
- **Hook = a puzzle the child judges** (an accusation or "क्या सज़ा मिले?"), stated in line 1 and visible in frame 1
  (45% of Instagram viewers leave in 3 s; YouTube: "the first seconds decide",
  [YouTube](https://support.google.com/youtube/answer/16559650)), one fair clue shown early that the ending
  pays off, end on the reveal with no lingering (the last line may lead back into the first): rewatches count in
  watch time, our only reel that grew had them.
- **Mistake on purpose (our best reel, 2026-12-15):** line 1 shows something wrong the viewer can catch ("नौ दस
  इक्यानवे"), a wise person did it deliberately, a short pause asks why, the reveal is a lesson adults feel too. At most
  two a week, new setting and new kind of mistake each time, never a copy of मैडम's table. (research/2026-12-16.md)
- **End on something a parent wants to forward** (a riddle to ask Dadi, a one-line bedtime moral, a real hero's fact).
  Never ask for shares ("share karo", "भेजिए"), **captions included; this overrides NICHE.md
  story craft 7** (10 inbox scripts still have it; cleaning them needs the owner's OK): Meta demotes share bait
  ([Meta](https://transparency.meta.com/en-gb/features/approach-to-ranking/content-distribution-guidelines/engagement-bait)).
- No "end tak dekho" / "watch till the end" in narration or captions: Meta counts it as engagement bait. Comment
  questions through the parent ("बच्चे से पूछिए...") stay.
- Every video stays over 10 s with the hook in the first 2 s (Facebook only pays for views of 5 s+). On-screen text stays
  Hindi, no English sentences: mixed-language reels may not earn ([Meta](https://www.facebook.com/business/help/267128784014981)).
- **Title = the twist, as a question or a surprising fact the story truly answers**, not the story's traditional
  name: "खिचड़ी छह फ़ुट ऊपर क्यों टाँगी? 🍲", not "बीरबल की खिचड़ी 🍲". One emoji. Never promise what the story does not
  deliver (YouTube's kids rules list "sensational or misleading" as low quality).
- Every part of a series stands alone and opens with its own new question, not a recap (शाही हार part 3: 95 views,
  6.6 s average watch; part 2 drew the most comments, 14). Context in one line so a first-time viewer follows it
  ([YouTube's made-for-kids Shorts guide](https://services.google.com/fh/files/helpcenter/best_practices_for_made_for_kids_youtube_shorts.pdf)).
- Two contrast-pair stories a week ("मेहनती बहन, आलसी बहन", "ईमानदार लकड़हारा, लालची पड़ोसी"), kind ending, our own
  folk characters.
- Calm pace: the picture tells the story without the text, key line repeated once, no rapid cuts (same guide).
- **No template feel** (YouTube's YPP rule names "templated storylines" and mass-produced AI content,
  [YouTube](https://support.google.com/youtube/answer/1311392)): across a day's 4 scripts no two share the opening
  move (question / sound / dialogue / place / number) or the ending move, no series twice in a row, and each script
  has one detail only our telling has (a named village, a fresh Birbal line, Dadi's own small moral).
- Never the same story twice under a new title (Kahaniyaan: 2.1M, then 651K, 494K, 122K for one story).
- **Fill one series a week for compilations:** lean the week's single stories toward अकबर-बीरबल (our best label, 58
  views a day) so a series compilation ("अकबर बीरबल की 15 मज़ेदार कहानियाँ") fills every 1-2 weeks; series parts
  (serials) don't count, and the day's no-two-alike rule still holds. (research/2026-12-15.md)

## Open questions for the study task
- YouTube Shorts feed share still 0%? Needs the owner's Studio read (idea 7); decide the channel test on 2026-12-28. No primary source on
  dormant/repurposed channels or first feed tests for made-for-kids Shorts (research/2026-12-14.md).
- Does a made-for-kids Short's "related video" link (playbook section 4) work, to send Shorts viewers to the
  compilation? No YouTube page found; the owner can see it in the Short's edit screen in Studio.
- Compilation watch hours and average view duration, first 3 compilations (Sun 2026-12-27).
- Is a Facebook reel posted through Buffer public? (test one, open it logged out; until then ignore Facebook numbers)
- Does a children rule cover Facebook Content Monetization? Not on its public page; the owner's View Page eligibility screen answers it (idea 1).
- Does मैडम keep growing after day 1, and do the next reels start higher? (Sun 2026-12-20)
- Facebook India earnings per 1,000 qualified views: only blog guesses (₹0.50-3); wait for our own earnings rate.
- Does Meta's realistic-audio rule cover an AI narrator over cartoon visuals? No Meta page says; watch for a Meta notice on any reel. Facebook reels have the same
  `is_ai_generated` field ([Meta](https://developers.facebook.com/docs/graph-api/reference/page/video_reels)); sending it needs the owner's OK.
- When will YouTube Kids' promised AI labels arrive, and does YouTube act on Fairplay's ask to bar AI "made for kids" content? (Sat, quarterly)
- Does short-form v2 (30-40 s, since 2026-12-12) lift Instagram watch % above week 1's 14-29% and day-2 growth? (Sun 2026-12-20)
- Instagram follower count: trial reels (API `trial_params`, auto-graduation) need 200 followers on a professional
  account ([Instagram](https://help.instagram.com/1013292530224018)); useful only if follower-first posting looks weaker.
- Our own best hours: Instagram "Most active times" and YouTube "When your viewers are on YouTube" once 14 days of data
  exist (owner reads, from 2026-12-23). Leaders' times and thumbnails: done (research/2026-12-18.md).
- Roman-script Hinglish titles (Funtun: 1.26M, 2.16M; likely not made-for-kids) vs our Devanagari: worth a test?
