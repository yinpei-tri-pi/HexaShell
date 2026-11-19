Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `est_len` options: how long System1 took
for the step in its training, the three most probable lengths (control steps) with how often - pass
one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when
the thing is close.

| # | step | who | est_len options | check after it |
|---|---|---|---|---|
| 1 | `reach to the kettle` | System1 | 125 (18%) · 150 (18%) · 100 (13%) | the open hand is just at the kettle, not touching or pushing it |
| 2 | `grasp the kettle` | System1, check closely | 50 (85%) · 75 (10%) · 100 (4%) | the fingers are closed around the kettle (`state().holding`, the wrist picture) |
| 3 | `lift the kettle` | System1, check closely | 50 (46%) · 75 (29%) · 100 (15%) | the kettle is clear of what it stood on, still in the fingers |
| 4 | `carry the kettle to the front-left stove burner` | System1, check closely | 100 (38%) · 50 (25%) · 125 (25%) | the kettle is still held and near the front-left stove burner - not yet in place: the next step puts it there |
| 5 | `lower the kettle onto the front-left stove burner` | System1 | 50 (55%) · 100 (18%) · 75 (18%) | the kettle is down on the front-left stove burner, still in the fingers |
| 6 | `release the kettle` | System1 | 50 (80%) · 75 (15%) · 100 (4%) | the fingers are open and the kettle stayed where it was set |
| 7 | `reach to the stove front-left knob` | System1 once, then you | 200 (17%) · 150 (17%) · 175 (14%) | the hand is at the stove front-left knob, the one the task names - not a neighbouring one |
| 8 | `grasp the stove front-left knob` | System1 once, then you | 50 (73%) · 75 (10%) · 100 (7%) | the fingers are on the stove front-left knob, the one the task names |
| 9 | `turn the stove front-left knob counterclockwise` | System1 once, then you | 50 (100%) | the one the task names changed: the pointer turned, the light or display changed, or water runs |

If a step goes wrong:

- `reach to the kettle` stopped partway: `continue to reach to the kettle`
- `grasp the kettle` missed or slipped: open the fingers, then `grasp the kettle again`
- `lift the kettle` stopped partway: `continue to lift the kettle`
- `carry the kettle to the front-left stove burner` stopped partway: `continue to carry the kettle to the front-left stove burner`
- `lower the kettle onto the front-left stove burner` stopped partway: `continue to lower the kettle onto the front-left stove burner`
- `reach to the stove front-left knob` went to the wrong one or did not take: do it yourself, no retry with System1
- `grasp the stove front-left knob` went to the wrong one or did not take: do it yourself, no retry with System1
- `turn the stove front-left knob counterclockwise` went to the wrong one or did not take: do it yourself, no retry with System1
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the kettle, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach to the kettle", "code": "print(robot.s1(est_len=125))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len options, most probable first):

- reach: `reach to the kettle` (125/150/100), `reach to the stove front-left knob` (200/150/175), `reach for the kettle` (100/175/125), `reach to the stove front-right knob` (200/125/150), `reach for the stove front-left knob` (150/175/125)
- grasp: `grasp the kettle` (50/75/100), `grasp the stove front-left knob` (50/75/100), `grasp the stove front-right knob` (50/75/100), `grasp the kettle handle` (50), `grasp the front-left stove knob` (50/75)
- lift: `lift the kettle` (50/75/100)
- carry: `carry the kettle to the stove burner` (250/50/150), `carry the kettle to the stove front-right burner` (50/125/100), `carry the kettle to the front-left stove burner` (100/50/125), `carry the kettle to the stove front-left burner` (75/50/150), `carry the kettle to the front-right stove burner` (50/100/150)
- lower / release: `release the kettle` (50/75/100), `lower the kettle onto the front-left stove burner` (50/100/75), `lower the kettle onto the stove burner` (50/75/175), `lower the kettle onto the front-left burner` (50/75/100), `lower the kettle onto the stove front-right burner` (50/75/125)
- turn: `turn on the stove front-left knob counterclockwise` (50/75/100), `turn on the stove front-right knob counterclockwise` (50/75/100), `turn on the front-left stove knob counterclockwise` (50/75), `turn on the front-left knob counterclockwise` (50/75/150), `turn on the front-right knob counterclockwise` (50/75/125)
- retract: `retract the arm from the kettle` (50/125/75), `retract the arm` (50/75/100), `retract the arm from the knob` (50/75/125), `retract the arm from the stove knob` (50/75/150), `retract the arm from the stove front-left knob` (50)
- navigate: `search for the kettle on the counter` (125/75/100), `go to the kettle on the counter` (50/75/175), `search for the stove burner` (50/75/100), `go to the stove burner` (50/75/100), `search for the stove` (50/75/125)
