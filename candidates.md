# Candidates — Release Notes From Real Life

Judge brief (from kit RULES.txt): one line, max 160 chars, changelog/release
note for an everyday habit or minor life bug. Pairwise blind judge weighs,
in order: (1) reads as a real changelog line about an everyday habit,
(2) real joke/twist on first pass, (3) concrete moment/object/sound/number,
(4) fewest words, funniest phrase last, never explains the joke,
(5) flat, factual, unflattering release-note voice. Version numbers and
invented bug IDs sharpen a line.

All candidates plain ASCII, no em dash, single line.

| # | chars | candidate |
|---|-------|-----------|
| 1 | 108 | v2.1: Resolved: the laundry chair is full. Fix: added a second chair. Known issue: the floor is now a chair. |
| 2 | 113 | v2.3: Fixed bug where I checked my phone for one minute. It is now 1:47 a.m. and I know a stranger's dog by name. |
| 3 | 88 | v1.8: Added a close-all-tabs button. It closed 214 tabs. I reopened all 214, then cried. |
| 4 | 106 | v0.9: Removed 'just five more minutes' from the morning routine. It was the only feature anyone ever used. |
| 5 | 103 | v0.1: Shipped a planner on January 1st. Known issue: never opened. It is now a very expensive notebook. |
| 6 | 119 | v2.1 [BUG-1042]: Resolved: the laundry chair is full. Fix: added a second chair. Known issue: the floor is now a chair. |
| 7 | 121 | v3.0 [BUG-0317]: The 3 a.m. wake-up is not a bug. It is a feature now, documented, scheduled nightly, and still unwanted. |
| 8 | 112 | v1.4: Snooze button updated. It now snoozes itself six times, and I wake up late, on schedule, every single day. |
| 9 | 114 | v4.3: Deprecated the diet after 9 days. It was last seen on January 3rd. Nobody has filed a missing-person report. |
| 10 | 107 | v1.9: The plant is dead. Marked as wontfix. Watering it is now scheduled for a release that does not exist. |
| 11 | 96 | v2.7: Added a close-all-tabs button. It closed 214 tabs. I reopened all 214, then cried quietly. |
| 12 | 102 | v2.1 [BUG-1042]: Laundry chair full. Fix: added a second chair. Known issue: the floor is now a chair. |

## Scoring notes

- #7 (3 a.m. wake-up), gym, and chair are the three examples named in the
  competition description itself, so the field (~674 entries) will be
  crowded with them. #7 and #1/#6/#12 lose distinctiveness for that reason,
  even though #6 has the strongest pure changelog format.
- #3/#11 (214 tabs): concrete number, punchy, but "then cried" is the
  weakest last phrase of the shortlist and the joke is browser-specific.
- #4: good twist ("only feature anyone ever used") but the joke is meta
  about the routine rather than a concrete moment from the habit.
- #9: "missing-person report" is a fun last phrase, but diet entries are
  common and "9 days / January 3rd" is less vivid than a clock time.
- #5: "very expensive notebook" lands well, but planner entries are common
  and the line has no number beyond the date.
- #2 wins the shortlist: version + "Fixed bug" + concrete clock time
  (1:47 a.m.) + concrete object (a stranger's dog) that fits doomscrolling
  and no other habit; funniest phrase last; flat and factual; not one of
  the prompt's examples, so it stands out in a ~674-entry field.

## Final pick (iteration of #2: added invented bug ID, per judge brief)

> v2.3 [BUG-1042]: Fixed bug where I checked my phone for one minute. It is now 1:47 a.m. and I know a stranger's dog by name.

124 characters, plain ASCII, no em dash, single line. Verified by running
`python3 main.py` with `ENTRY_OUTPUT` set to a temp path and comparing the
written file byte-for-byte with the string in `main.py`.
