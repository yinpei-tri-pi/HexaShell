Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `est_len` options: how long System1 took
for the step in its training, the three most probable lengths (control steps) with how often - pass
one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when
the thing is close.

| # | step | who | est_len options | check after it |
|---|---|---|---|---|
| 1 | `reach to the pan` | System1, check closely | 125 (24%) · 100 (21%) · 175 (13%) | the open hand is just at the pan, not touching or pushing it |
| 2 | `grasp the pan` | System1 | 50 (88%) · 75 (11%) · 100 (1%) | the fingers are closed around the pan (`state().holding`, the wrist picture) |
| 3 | `pull the pan out of the cabinet` | System1 | 75 (28%) · 100 (17%) · 200 (11%) | the pan came out |
| 4 | `search for the stove` | System1 | 50 (18%) · 75 (17%) · 125 (14%) | the stove is ahead of the base, in view of the cameras |
| 5 | `go to the stove` | System1, check closely | 50 (48%) · 75 (19%) · 100 (12%) | the stove is ahead of the base, in view of the cameras |
| 6 | `carry the pan to the front right burner` | System1 | 150 (30%) · 100 (17%) · 75 (13%) | the pan is still held and near the front right burner - not yet in place: the next step puts it there |
| 7 | `lower the pan onto the burner` | System1 | 125 (33%) · 75 (33%) · 50 (33%) | the pan is down on the burner, still in the fingers |
| 8 | `release the pan` | System1 | 50 (94%) · 75 (5%) · 100 (1%) | the fingers are open and the pan stayed where it was set |
| 9 | `reach to the shrimp on the plate` | System1 | 125 (33%) · 175 (20%) · 150 (13%) | the open hand is just at the shrimp, not touching or pushing it |
| 10 | `grasp the shrimp` | System1 | 50 (91%) · 75 (6%) · 100 (2%) | the fingers are closed around the shrimp (`state().holding`, the wrist picture) |
| 11 | `lift the shrimp` | System1 | 50 (69%) · 75 (24%) · 100 (6%) | the shrimp is clear of what it stood on, still in the fingers |
| 12 | `carry the shrimp to the pan` | System1, check closely | 150 (21%) · 100 (14%) · 50 (14%) | the shrimp is still held and near the pan - not yet in place: the next step puts it there |
| 13 | `lower the shrimp onto the pan` | System1 | 50 (68%) · 75 (22%) · 100 (6%) | the shrimp is down on the pan, still in the fingers |
| 14 | `release the shrimp` | System1 | 50 (86%) · 75 (14%) | the fingers are open and the shrimp stayed where it was set |
| 15 | `retract the arm from the pan` | System1 | 50 (66%) · 75 (19%) · 100 (9%) | the hand is clear of the fixture, nothing came with it |
| 16 | `reach for the stove front-right knob` | System1 once, then you | 175 (17%) · 150 (15%) · 125 (14%) | the hand is at the stove front-right knob, the one the task names - not a neighbouring one |
| 17 | `grasp the stove front-right knob` | System1 once, then you | 50 (70%) · 75 (9%) · 100 (8%) | the fingers are on the stove front-right knob, the one the task names |
| 18 | `turn on the stove front-right knob counterclockwise` | System1 once, then you | 50 (62%) · 75 (24%) · 100 (7%) | the one the task names changed: the pointer turned, the light or display changed, or water runs |

If a step goes wrong:

- `reach to the pan` stopped partway: `continue to reach to the pan`
- `grasp the pan` missed or slipped: open the fingers, then `grasp the pan again`
- `pull the pan out of the cabinet` stopped partway: `continue to pull the pan out of the cabinet`
- `search for the stove` stopped partway: `continue to search for the stove`
- `go to the stove` stopped partway: `continue to go to the stove`
- `carry the pan to the front right burner` stopped partway: `continue to carry the pan to the front right burner`
- `lower the pan onto the burner` stopped partway: `continue to lower the pan onto the burner`
- `lift the shrimp` stopped partway: `continue to lift the shrimp`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the pan, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach to the pan", "code": "print(robot.s1(est_len=125))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len options, most probable first):

- reach: `reach to the pan` (125/100/175), `reach for the pan` (150/125/175), `reach to the pan in the cabinet` (150/175/125), `reach for the pan in the cabinet` (250/300/200), `reach to the stove rear-right knob` (150/200/250)
- grasp: `grasp the pan` (50/75/100), `grasp the fish` (50/75/100), `grasp the chicken drumstick` (50/75/100), `grasp the steak` (50/75/100), `grasp the shrimp` (50/75/100)
- pull: `pull the pan out of the cabinet` (75/100/200), `pull the pan out of the shelf` (50/75/125), `pull the pan out of the cabinet toward the rear right burner` (50/75/125), `pull the pan from the shelf` (50/75/125), `pull the pan from the cabinet shelf` (50/75/125)
- lift: `lift the chicken drumstick` (50/75/100), `lift the fish` (50/75/100), `lift the steak` (50/75/100), `lift the fish off the plate` (50/75/100), `lift the shrimp` (50/75/100)
- carry: `carry the chicken drumstick to the pan` (175/75/125), `carry the pan to the rear right burner` (125/200/100), `carry the steak to the pan` (50/100/125), `carry the pan to the rear left burner` (50/125/150), `carry the shrimp to the pan` (150/100/50)
- lower / release: `release the pan` (50/75/100), `release the pan onto the burner` (50/75/100), `release the chicken drumstick onto the pan` (50/75), `release the fish onto the pan` (50/75), `release the steak onto the pan` (50)
- turn: `turn on the stove front-left knob counterclockwise` (50/75/100), `turn on the stove rear-right knob counterclockwise` (50/75/100), `turn on the stove rear-left knob counterclockwise` (50/75/100), `turn on the stove front-right knob counterclockwise` (50/75/100), `turn on the knob counterclockwise` (50/75/100)
- retract: `retract the arm from the pan` (50/75/100), `retract the arm` (50/75/100), `retract the pan from the cabinet` (50/75/125), `retract the arm with the pan` (100/250/150), `retract the arm from the stove` (50/75/100)
- navigate: `go to the stove` (50/75/100), `search for the stove` (50/75/125), `go to the rear right burner on the stove` (50/200), `search for the rear right burner on the stove` (50/75/150), `search for the fish on the counter` (125/50/100)
