System1 has not done this task as a whole; it knows each of its steps from other tasks.

Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `est_len` options: how long System1 took
for the step in its training, the three most probable lengths (control steps) with how often - pass
one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when
the thing is close.

| # | step | who | est_len options | check after it |
|---|---|---|---|---|
| 1 | `reach to the kettle` | System1 | 125 (18%) · 150 (18%) · 100 (13%) | the open hand is just at the kettle, not touching or pushing it |
| 2 | `grasp the kettle` | System1 | 50 (85%) · 75 (10%) · 100 (4%) | the fingers are closed around the kettle (`state().holding`, the wrist picture) |
| 3 | `lift the kettle` | System1 | 50 (46%) · 75 (29%) · 100 (15%) | the kettle is clear of what it stood on, still in the fingers |
| 4 | `carry the kettle to the tray` | System1 | 50 (38%) · 75 (23%) · 100 (14%) | the kettle is still held and near the tray - not yet in place: the next step puts it there |
| 5 | `lower the kettle onto the tray` | System1 | 50 (68%) · 75 (22%) · 100 (6%) | the kettle is down on the tray, still in the fingers |
| 6 | `release the kettle` | System1 | 50 (80%) · 75 (15%) · 100 (4%) | the fingers are open and the kettle stayed where it was set |
| 7 | `reach to the mug in the cabinet` | System1 | 150 (32%) · 175 (30%) · 125 (16%) | the open hand is just at the mug, not touching or pushing it |
| 8 | `grasp the mug` | System1 | 50 (74%) · 75 (9%) · 100 (7%) | the fingers are closed around the mug (`state().holding`, the wrist picture) |
| 9 | `pull the mug out of the cabinet` | System1 | 50 (37%) · 75 (37%) · 100 (11%) | the mug came out |
| 10 | `carry the mug to the tray` | System1 | 75 (42%) · 125 (27%) · 100 (12%) | the mug is still held and near the tray - not yet in place: the next step puts it there |
| 11 | `lower the mug onto the tray` | System1 | 50 (68%) · 75 (22%) · 100 (6%) | the mug is down on the tray, still in the fingers |
| 12 | `release the mug` | System1 | 50 (91%) · 75 (8%) · 100 (1%) | the fingers are open and the mug stayed where it was set |
| 13 | `reach to the left cabinet door` | System1 | 100 (19%) · 75 (17%) · 125 (15%) | the open hand is just at the left cabinet door, not touching or pushing it |
| 14 | `push the left cabinet door closed` | System1 | 75 (34%) · 50 (26%) · 100 (18%) | the left cabinet door is fully shut, no gap |
| 15 | `retract the arm from the left cabinet door` | System1 | 50 (41%) · 75 (30%) · 100 (19%) | the hand is clear of the fixture, nothing came with it |
| 16 | `reach to the right cabinet door` | System1 | 100 (20%) · 75 (17%) · 125 (14%) | the open hand is just at the right cabinet door, not touching or pushing it |
| 17 | `push the right cabinet door closed` | you |  | the right cabinet door is fully shut, no gap |

If a step goes wrong:

- `reach to the kettle` stopped partway: `continue to reach to the kettle`
- `grasp the kettle` missed or slipped: open the fingers, then `grasp the kettle again`
- `lift the kettle` stopped partway: `continue to lift the kettle`
- `carry the kettle to the tray` stopped partway: `continue to carry the kettle to the tray`
- `lower the kettle onto the tray` stopped partway: `continue to lower the kettle onto the tray`
- `pull the mug out of the cabinet` stopped partway: `continue to pull the mug out of the cabinet`
- `push the left cabinet door closed` left a gap (the door not latched): one System1 try with `press the left cabinet door firmly closed`, then finish it yourself
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the kettle, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach to the kettle", "code": "print(robot.s1(est_len=125))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len options, most probable first):

- reach: `reach to the right cabinet door handle` (100/125/75), `reach to the left cabinet door handle` (100/125/75), `reach to the left cabinet door` (100/75/125), `reach to the right cabinet door` (100/75/125), `reach to the cabinet door handle` (75/125/100)
- grasp: `grasp the kettle` (50/75/100), `grasp the right cabinet door handle` (50/75/100), `grasp the left cabinet door handle` (50/75/100), `grasp the cabinet door handle` (50/100/125), `grasp the kettle non electric` (50/75/100)
- pull: `pull the right cabinet door open` (200/150/125), `pull the left cabinet door open` (200/150/175), `pull the cabinet door open` (200/150/175), `pull the pan out of the cabinet` (75/100/200), `pull the shaker out of the cabinet` (75/50/100)
- push: `push the left cabinet door closed` (75/50/100), `push the right cabinet door closed` (75/100/50), `push the cabinet door closed` (100/75/125), `push the kettle lid closed` (50/75/100), `push the left cabinet door the rest of the way open` (50/75/100)
- lift: `lift the kettle` (50/75/100), `lift the bowl out of the cabinet` (50/75/100), `lift the shaker out of the cabinet` (50/75/100), `lift the kettle non electric` (50/100/75), `lift the kettle out of the cabinet` (100/75/150)
- carry: `carry the bowl to the tray` (50/75/125), `carry the milk to the tray` (50/100/75), `carry the carrot to the tray` (50/75/100), `carry the pitcher to the tray` (50/125/100), `carry the cupcake to the tray` (50/75/100)
- lower / release: `release the kettle` (50/75/100), `release the shaker in the cabinet` (50/75), `release the kettle in the sink` (50/75/100), `lower the kettle to the dining table` (50/75/125), `release the bowl in the cabinet` (50/100/75)
- turn: `rotate the mug in the cabinet so the handle faces right` (50/75/100), `turn to face the cabinet` (50/75/100)
- press: `press the kettle button` (50/75), `press the kettle switch` (50/75/125), `press the kettle switch down` (50/75/100), `press the kettle lever down` (50/75/100), `press down the kettle switch` (50/75/125)
- retract: `retract the arm from the cabinet` (50/75/100), `retract the arm from the tray` (50/75/100), `retract the arm from the kettle` (50/125/75), `retract the arm from the right cabinet door` (50/75/100), `retract the arm from the left cabinet door` (50/75/100)
- navigate: `search for the cabinet` (75/100/50), `go to the tray on the dining counter` (50/75/100), `go to the cabinet` (50/75/100), `search for the tray on the dining counter` (125/150/200), `go back to the cabinet` (50/75/100)
