System1 has not done this task as a whole; it knows each of its steps from other tasks.

Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `est_len` options: how long System1 took
for the step in its training, the three most probable lengths (control steps) with how often - pass
one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when
the thing is close.

| # | step | who | est_len options | check after it |
|---|---|---|---|---|
| 1 | `reach to the kebab skewer` | System1 | 75 (32%) · 100 (24%) · 50 (20%) | the open hand is just at the kebab skewer, not touching or pushing it |
| 2 | `grasp the kebab skewer` | System1 | 50 (90%) · 100 (5%) · 75 (4%) | the fingers are closed around the kebab skewer (`state().holding`, the wrist picture) |
| 3 | `lift the kebab skewer` | System1 | 50 (36%) · 100 (30%) · 75 (20%) | the kebab skewer is clear of what it stood on, still in the fingers |
| 4 | `carry the kebab skewer to the toaster oven` | System1 | 50 (38%) · 75 (23%) · 100 (14%) | the kebab skewer is still held and near the toaster oven - not yet in place: the next step puts it there |
| 5 | `lower the kebab skewer into the toaster oven` | you |  | the kebab skewer is down inside the toaster oven, still in the fingers |
| 6 | `release the kebab skewer` | System1 | 50 (100%) | the fingers are open and the kebab skewer stayed where it was set |
| 7 | `reach to the baguette bread` | you |  | the open hand is just at the baguette bread, not touching or pushing it |
| 8 | `grasp the baguette bread` | System1 | 50 (80%) · 75 (12%) · 100 (4%) | the fingers are closed around the baguette bread (`state().holding`, the wrist picture) |
| 9 | `lift the baguette bread` | System1 | 50 (53%) · 75 (23%) · 100 (11%) | the baguette bread is clear of what it stood on, still in the fingers |
| 10 | `carry the baguette bread to the toaster oven` | System1 | 50 (38%) · 75 (23%) · 100 (14%) | the baguette bread is still held and near the toaster oven - not yet in place: the next step puts it there |
| 11 | `lower the baguette bread into the toaster oven` | you |  | the baguette bread is down inside the toaster oven, still in the fingers |
| 12 | `release the baguette bread` | System1 | 50 (87%) · 75 (11%) · 100 (2%) | the fingers are open and the baguette bread stayed where it was set |
| 13 | `reach to the toaster oven door handle` | you |  | the open hand is just at the toaster oven door handle, not touching or pushing it |
| 14 | `push the toaster oven door closed` | you |  | the toaster oven door is fully shut, no gap |
| 15 | `reach to the toaster oven timer knob` | System1 once, then you | 125 (18%) · 75 (16%) · 100 (15%) | the hand is at the toaster oven timer knob, the one the task names - not a neighbouring one |
| 16 | `turn on the toaster oven timer knob` | you |  | the one the task names changed: the pointer turned, the light or display changed, or water runs |

If a step goes wrong:

- `reach to the kebab skewer` stopped partway: `continue to reach to the kebab skewer`
- `grasp the kebab skewer` missed or slipped: open the fingers, then `grasp the kebab skewer again`
- `lift the kebab skewer` stopped partway: `continue to lift the kebab skewer`
- `carry the kebab skewer to the toaster oven` stopped partway: `continue to carry the kebab skewer to the toaster oven`
- `reach to the toaster oven timer knob` went to the wrong one or did not take: do it yourself, no retry with System1
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the kebab skewer, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach to the kebab skewer", "code": "print(robot.s1(est_len=75))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len options, most probable first):

- reach: `reach to the toaster oven rack` (50/75/100), `reach to the toaster oven door handle` (50/75/100), `reach to the toaster oven door` (75/50/100), `reach to the toaster oven timer knob` (125/75/100), `reach to the toaster oven temperature knob` (125/75/100)
- grasp: `grasp the kebab skewer` (50/100/75), `grasp the toaster oven door handle` (50/100/125), `grasp the toaster oven rack` (50/75/100), `grasp the toaster oven temperature knob` (50/75/150), `grasp the toaster oven timer knob` (50/100/125)
- pull: `pull the toaster oven door open` (75/50/125), `pull the toaster oven rack out` (50/75/150), `pull the toaster oven rack outwards` (50/75/100), `pull the toaster oven rack` (50/75), `pull the toaster oven bottom rack out` (50/75/125)
- push: `push the toaster oven door closed` (75/100/50), `push the toaster oven rack in` (50/75), `push the toaster oven rack inwards` (50/75/100), `push the rack into the toaster oven` (50/75/125), `close the toaster oven door` (50/75/100)
- lift: `lift the kebab skewer` (50/100/75), `lift the croissant out of the toaster oven` (50), `lift the bread out of the toaster oven` (50), `lift the kebab skewer off the counter` (50/75/100), `lift the kebab skewer off the stove` (50/75/100)
- carry: `carry the bagel to the toaster oven rack` (75/50/125), `carry the baguette to the toaster oven rack` (75/50/100), `carry the kebab skewer into the freezer` (100/75/125), `carry the kebab skewer to the tupperware on the right` (50/75/100), `carry the kebab skewer to the right tupperware` (50/75)
- lower / release: `release the toaster oven rack` (50/75/100), `release the kebab skewer in the freezer` (50/75), `release the kebab skewer` (50), `release the baguette onto the toaster oven rack` (50), `release the baguette on the toaster oven rack` (50/75)
- turn: `turn on the toaster oven timer knob clockwise` (50/75/100), `turn on the toaster oven temperature knob counterclockwise` (50/100/75), `turn the toaster oven temperature knob counterclockwise` (50/100/125), `turn on the toaster oven timer knob` (50/75/125), `turn the toaster oven temperature knob clockwise` (50/100/75)
- press: `press the timer on the toaster oven` (50/75/100)
- retract: `retract the arm from the toaster oven` (50/75/150), `retract the arm from the toaster oven rack` (50/75/100), `retract the arm with the kebab skewer` (50/75/100), `retract the arm from the toaster oven door` (50/75/125), `retract from the toaster oven rack` (50/100/125)
- navigate: `go to the toaster oven on the counter` (50/75/125), `go to the kebab skewer on the stove` (50/75/100), `search for the kebab skewer on the stove` (150/100/200), `search for the kebab skewer in the stove area` (125/75/100), `go to the kebab skewer in the stove area` (50/75)
