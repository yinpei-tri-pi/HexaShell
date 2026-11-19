System1 has not done this task as a whole; it knows each of its steps from other tasks.

Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `est_len` options: how long System1 took
for the step in its training, the three most probable lengths (control steps) with how often - pass
one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when
the thing is close.

| # | step | who | est_len options | check after it |
|---|---|---|---|---|
| 1 | `reach for the dark bottle` | System1 | 75 (19%) · 50 (18%) · 100 (18%) | the open hand is just at the dark bottle, not touching or pushing it |
| 2 | `grasp the dark bottle` | System1 | 50 (80%) · 75 (12%) · 100 (4%) | the fingers are closed around the dark bottle (`state().holding`, the wrist picture) |
| 3 | `carry the dark bottle to the plastics group` | System1 | 50 (38%) · 75 (23%) · 100 (14%) | the dark bottle is still held and near the plastics group - not yet in place: the next step puts it there |
| 4 | `lower the dark bottle` | System1 | 50 (68%) · 75 (22%) · 100 (6%) | the dark bottle is down |
| 5 | `release the dark bottle` | System1 | 50 (87%) · 75 (11%) · 100 (2%) | the fingers are open and the dark bottle stayed where it was set |
| 6 | `reach for the tall bottle on the right` | System1 | 75 (19%) · 50 (18%) · 100 (18%) | the open hand is just at the tall bottle, not touching or pushing it |
| 7 | `grasp the tall bottle` | System1 | 50 (80%) · 75 (12%) · 100 (4%) | the fingers are closed around the tall bottle (`state().holding`, the wrist picture) |
| 8 | `lift the tall bottle` | System1 | 50 (53%) · 75 (23%) · 100 (11%) | the tall bottle is clear of what it stood on, still in the fingers |
| 9 | `carry the tall bottle to the glass group` | System1 | 50 (38%) · 75 (23%) · 100 (14%) | the tall bottle is still held and near the glass group - not yet in place: the next step puts it there |
| 10 | `lower the tall bottle` | System1 | 50 (68%) · 75 (22%) · 100 (6%) | the tall bottle is down |
| 11 | `release the tall bottle` | System1 | 50 (87%) · 75 (11%) · 100 (2%) | the fingers are open and the tall bottle stayed where it was set |
| 12 | `retract the arm` | System1 | 50 (82%) · 75 (12%) · 100 (4%) | the hand is clear of the fixture, nothing came with it |
| 13 | `reach for the leftmost bottle` | System1 | 75 (19%) · 50 (18%) · 100 (18%) | the open hand is just at the leftmost bottle, not touching or pushing it |
| 14 | `grasp the leftmost bottle` | System1 | 50 (80%) · 75 (12%) · 100 (4%) | the fingers are closed around the leftmost bottle (`state().holding`, the wrist picture) |
| 15 | `lift the leftmost bottle` | System1 | 50 (53%) · 75 (23%) · 100 (11%) | the leftmost bottle is clear of what it stood on, still in the fingers |
| 16 | `carry the leftmost bottle to the glass group` | System1 | 50 (38%) · 75 (23%) · 100 (14%) | the leftmost bottle is still held and near the glass group - not yet in place: the next step puts it there |
| 17 | `lower the leftmost bottle to the glass group` | System1 | 50 (68%) · 75 (22%) · 100 (6%) | the leftmost bottle is down on the glass group, still in the fingers |
| 18 | `release the leftmost bottle` | System1 | 50 (87%) · 75 (11%) · 100 (2%) | the fingers are open and the leftmost bottle stayed where it was set |
| 19 | `retract the arm` | System1 | 50 (82%) · 75 (12%) · 100 (4%) | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach for the dark bottle` stopped partway: `continue to reach for the dark bottle`
- `grasp the dark bottle` missed or slipped: open the fingers, then `grasp the dark bottle again`
- `carry the dark bottle to the plastics group` stopped partway: `continue to carry the dark bottle to the plastics group`
- `lower the dark bottle` stopped partway: `continue to lower the dark bottle`
- `lift the tall bottle` stopped partway: `continue to lift the tall bottle`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the dark bottle, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach for the dark bottle", "code": "print(robot.s1(est_len=75))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len options, most probable first):

- reach: `reach to the right cabinet door handle` (100/125/75), `reach to the right cabinet door` (100/75/125), `reach to the right fridge door handle` (50/75/100), `reach to the bowl on the right` (125/175/200), `reach to the right fridge door` (75/100/50)
- grasp: `grasp the right cabinet door handle` (50/75/100), `grasp the bowl on the right` (50/75/100), `grasp the right fridge door handle` (50/75/100), `grasp the right drawer handle` (50/100/125), `grasp the pan on the right` (50/75/125)
- pull: `pull the right cabinet door open` (200/150/125), `pull the right fridge door open` (125/150/175), `pull the right drawer open` (50/100/125), `pull the right drawer further open` (50/100), `pull the sink spout to the right` (75/50/100)
- push: `push the right cabinet door closed` (75/100/50), `push the right fridge door closed` (50/75/100), `push the right cabinet door the rest of the way open` (50/75/100), `push the sink spout to the right` (50/75/100), `push the right drawer closed` (50/75/150)
- lift: `lift the right tupperware` (75/50/100), `lift the egg on the right` (50/75), `lift the right bowl` (50/75), `lift the bowl on the right` (50/75/100), `lift the wine glass on the right` (50)
- carry: `carry the wine glass to the plate on the right` (75/50/100), `carry the spoon to the right side of the plate` (50/75/100), `carry the bowl to the plate on the right` (125/100/50), `carry the pan to the right burner` (50/75/100), `carry the hot dog to the right tupperware container` (50/75/100)
- lower / release: `release the hot dog into the right tupperware container` (50/75), `release the dumpling into the right tupperware` (50/75), `release the right bowl` (50), `place the dumpling into the right tupperware` (75/50/100), `release the right tupperware in the fridge` (50/75)
- turn: `turn the sink faucet handle to the right` (50/75/100), `turn the sink spout to the right` (50), `turn the faucet handle to the right` (50/75), `rotate the pan to the right` (50/75/100), `turn off the right sink faucet handle` (50/75/100)
- press: `press the kiwi against the right reamer` (50/75/100)
- retract: `retract the arm from the right cabinet door` (50/75/100), `retract the arm from the right door` (50/75/100), `retract the arm from the right plate` (50/75/100), `retract the arm from the right tupperware` (50/75), `retract the arm from the right cabinet` (50/75/100)
- navigate: `reposition the base to the right` (50/75/100), `go to the right cabinet` (75/50/100), `search for the right cabinet` (75/100/50), `go to the right plate on the counter` (50/75/100), `go to the plate on the right` (50/100/75)
