System1 has not done this task as a whole; it knows each of its steps from other tasks.

Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `est_len` options: how long System1 took
for the step in its training, the three most probable lengths (control steps) with how often - pass
one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when
the thing is close.

| # | step | who | est_len options | check after it |
|---|---|---|---|---|
| 1 | `reach to the microwave door handle` | System1 | 75 (25%) · 100 (22%) · 50 (21%) | the open hand is just at the microwave door handle, not touching or pushing it |
| 2 | `grasp the microwave door handle` | System1 | 50 (74%) · 75 (10%) · 100 (6%) | the fingers are closed around the microwave door handle (`state().holding`, the wrist picture) |
| 3 | `pull the microwave door open` | System1 | 175 (18%) · 200 (18%) · 150 (16%) | the microwave door is open wide |
| 4 | `reach to the bowl with the waffle` | System1 | 75 (19%) · 50 (18%) · 100 (18%) | the open hand is just at the bowl, not touching or pushing it |
| 5 | `grasp the bowl` | System1 | 50 (91%) · 75 (7%) · 100 (1%) | the fingers are closed around the bowl (`state().holding`, the wrist picture) |
| 6 | `lift the bowl` | System1 | 50 (64%) · 75 (22%) · 100 (10%) | the bowl is clear of what it stood on, still in the fingers |
| 7 | `carry the bowl to the microwave` | System1 | 50 (58%) · 75 (33%) · 100 (8%) | the bowl is still held and near the microwave - not yet in place: the next step puts it there |
| 8 | `lower the bowl into the microwave` | System1 | 50 (68%) · 75 (22%) · 100 (6%) | the bowl is down inside the microwave, still in the fingers |
| 9 | `release the bowl` | System1 | 50 (94%) · 75 (5%) · 100 (1%) | the fingers are open and the bowl stayed where it was set |
| 10 | `retract the arm from the microwave` | System1 | 50 (57%) · 75 (20%) · 100 (7%) | the hand is clear of the fixture, nothing came with it |
| 11 | `reach to the microwave door` | System1 | 50 (38%) · 75 (22%) · 100 (17%) | the open hand is just at the microwave door, not touching or pushing it |
| 12 | `push the microwave door closed` | System1 | 75 (40%) · 100 (22%) · 50 (14%) | the microwave door is fully shut, no gap |
| 13 | `retract the arm from the microwave door` | System1 | 50 (77%) · 75 (14%) · 100 (6%) | the hand is clear of the fixture, nothing came with it |
| 14 | `reach to the microwave start button` | System1 once, then you | 50 (34%) · 75 (25%) · 100 (17%) | the hand is at the microwave start button, the one the task names - not a neighbouring one |
| 15 | `press the microwave start button` | you |  | the one the task names changed: the pointer turned, the light or display changed, or water runs |

If a step goes wrong:

- `reach to the microwave door handle` stopped partway: `continue to reach to the microwave door handle`
- `grasp the microwave door handle` missed or slipped: open the fingers, then `grasp the microwave door handle again`
- `pull the microwave door open` stopped partway: `continue to pull the microwave door open`
- `lift the bowl` stopped partway: `continue to lift the bowl`
- `carry the bowl to the microwave` stopped partway: `continue to carry the bowl to the microwave`
- `lower the bowl into the microwave` stopped partway: `continue to lower the bowl into the microwave`
- `push the microwave door closed` left a gap (the door not latched): one System1 try with `press the microwave door firmly closed`, then finish it yourself
- `reach to the microwave start button` went to the wrong one or did not take: do it yourself, no retry with System1
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the microwave door handle, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach to the microwave door handle", "code": "print(robot.s1(est_len=75))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len options, most probable first):

- reach: `reach to the microwave start button` (50/75/100), `reach for the bowl` (50/75/125), `reach to the microwave door` (50/75/100), `reach to the bowl` (50/75/100), `reach to the microwave door handle` (75/100/50)
- grasp: `grasp the bowl` (50/75/100), `grasp the bowl on the left` (50/75/100), `grasp the bowl on the right` (50/75/100), `grasp the microwave door handle` (50/75/100), `grasp the bowl with cake` (50/75/100)
- pull: `pull the microwave door open` (175/200/150), `pull the bowl out of the cabinet` (50/100/75), `pull the bowl out of the microwave` (50/75/100), `pull the cup of tea out of the microwave` (50/75/100), `pull the potato out of the microwave` (100/125/150)
- push: `push the microwave door closed` (75/100/50), `push the microwave door the rest of the way open` (50/75/100), `press the microwave door firmly closed` (50), `press the microwave door firmly shut` (50), `push the microwave door fully closed` (50/75)
- lift: `lift the bowl` (50/75/100), `lift the bowl off the counter` (50/75/100), `lift the bowl out of the cabinet` (50/75/100), `lift the cup of tea out of the microwave` (50/100/75), `lift the potato out of the microwave` (100/75/50)
- carry: `carry the bowl to the counter` (75/100/50), `carry the bowl into the fridge` (50/75/100), `carry the bowl into the microwave` (50/75/100), `carry the bowl to the sink` (50/75/250), `carry the tupperware into the microwave` (50/75/100)
- lower / release: `release the bowl` (50/75/100), `release the bowl in the sink` (50/75/100), `release the bowl on the counter` (50/75/100), `lower the bowl into the sink` (50/75/100), `release the bowl in the open cabinet` (50/75/100)
- turn: `turn to the bowl on the counter` (50/75/100), `turn back to the bowl on the counter` (50/75/100), `turn to face the microwave` (50/75/100), `turn to the bowl on the counter for the last time` (50/75/100), `rotate the bowl upright` (50/75/100)
- press: `press the microwave start button` (50/75/100), `press the microwave stop button` (50/75/100), `press the start button on the microwave` (50/75/100), `press the stop button on the microwave` (50/75/100), `press the sponge against the bowl` (50/75/100)
- retract: `retract the arm from the bowl` (50/75/100), `retract the arm from the microwave` (50/75/100), `retract the arm from the microwave door` (50/75/100), `retract the arm from the bowl on the right` (50/75), `retract the arm from the bowl on the left` (50/75/100)
- navigate: `go to the microwave` (50/75/100), `go to the bowl on the counter` (50/75/100), `search for the microwave` (50/75/100), `search for the bowl on the counter` (50/75/100), `go to the bowl on the dining counter` (50/75/100)
