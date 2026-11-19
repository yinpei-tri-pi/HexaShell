System1 has not done this task as a whole; it knows each of its steps from other tasks.

Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `est_len` options: how long System1 took
for the step in its training, the three most probable lengths (control steps) with how often - pass
one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when
the thing is close.

| # | step | who | est_len options | check after it |
|---|---|---|---|---|
| 1 | `reach for the pan` | System1 | 150 (19%) · 125 (17%) · 175 (16%) | the open hand is just at the pan, not touching or pushing it |
| 2 | `grasp the pan` | System1 | 50 (88%) · 75 (11%) · 100 (1%) | the fingers are closed around the pan (`state().holding`, the wrist picture) |
| 3 | `lift the pan` | System1 | 50 (61%) · 75 (33%) · 100 (4%) | the pan is clear of what it stood on, still in the fingers |
| 4 | `carry the pan to the plate` | System1 | 50 (38%) · 75 (23%) · 100 (14%) | the pan is still held and near the plate - not yet in place: the next step puts it there |
| 5 | `dump the vegetables onto the plate` | System1 | 50 (100%) | it did what the words say |
| 6 | `lift the pan` | System1 | 50 (61%) · 75 (33%) · 100 (4%) | the pan is clear of what it stood on, still in the fingers |
| 7 | `carry the pan to the stove` | System1 | 125 (24%) · 150 (16%) · 100 (14%) | the pan is still held and near the stove - not yet in place: the next step puts it there |
| 8 | `lower the pan onto the stove` | System1 | 50 (92%) · 200 (3%) · 100 (3%) | the pan is down on the stove, still in the fingers |
| 9 | `release the pan` | System1 | 50 (94%) · 75 (5%) · 100 (1%) | the fingers are open and the pan stayed where it was set |
| 10 | `retract the arm` | System1, check closely | 50 (82%) · 75 (12%) · 100 (4%) | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach for the pan` stopped partway: `continue to reach for the pan`
- `grasp the pan` missed or slipped: open the fingers, then `grasp the pan again`
- `lift the pan` stopped partway: `continue to lift the pan`
- `carry the pan to the plate` stopped partway: `continue to carry the pan to the plate`
- `lower the pan onto the stove` stopped partway: `continue to lower the pan onto the stove`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the pan, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach for the pan", "code": "print(robot.s1(est_len=150))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len options, most probable first):

- reach: `reach to the stove front-left knob` (200/150/175), `reach to the stove front-right knob` (200/125/150), `reach to the stove rear-left knob` (200/250/150), `reach to the stove rear-right knob` (150/200/250), `reach for the stove front-left knob` (150/175/125)
- grasp: `grasp the stove front-left knob` (50/75/100), `grasp the stove front-right knob` (50/75/100), `grasp the stove rear-right knob` (50/75/100), `grasp the stove rear-left knob` (50/100/75), `grasp the stove rear-center knob` (50/150/75)
- pull: `pull the plate out of the fridge` (50/75/125), `pull the ketchup out of the cabinet toward the counter next to the stove` (50/75/125), `pull the pan out of the cabinet, carrying it toward the stove` (50/75/125)
- push: `push the cabinet door above the stove closed` (50/125/75), `push the right cabinet door above the stove closed` (50/75/100), `push the left cabinet door above the stove closed` (50/75/100), `push the right door of the cabinet above the stove closed` (50/75/100), `push the left door of the cabinet above the stove closed` (50/75/100)
- lift: `lift the meat off the plate` (50/75), `lift the fish off the plate` (50/75/100), `lift the kettle off the stove` (75/125/50), `lift the pan off the stove` (50), `lift the steak off the plate` (75/50)
- carry: `carry the steak to the plate` (50/75/100), `carry the wine glass to the plate on the left` (50/75/100), `carry the wine glass to the plate on the right` (75/50/100), `carry the croissant to the plate` (75/50/100), `carry the spoon to the right side of the plate` (50/75/100)
- lower / release: `release the pan on the stove` (50/75), `lower the pan onto the stove` (50/200/100), `release the fish onto the plate` (50), `release the chicken drumstick onto the plate` (50/75), `release the steak onto the plate` (50/75)
- turn: `turn on the stove front-left knob counterclockwise` (50/75/100), `turn on the stove front-right knob counterclockwise` (50/75/100), `turn on the stove rear-right knob counterclockwise` (50/75/100), `turn on the stove rear-left knob counterclockwise` (50/75/100), `turn off the stove rear-right knob clockwise` (50/75/200)
- retract: `retract the arm from the plate` (50/75/100), `retract the arm from the plate on the left` (50/75), `retract the arm from the plate on the counter` (50), `retract the arm from the plate on the right` (50/75/100), `retract the arm from the stove` (50/75/100)
- navigate: `go to the plate on the dining counter` (50/75/100), `search for the plate on the dining counter` (100/125/175), `go to the plate on the counter` (50/75/100), `go to the plate on the dining table` (50/75/100), `go to the stove` (50/75/100)
