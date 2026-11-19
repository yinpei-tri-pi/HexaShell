Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `est_len` options: how long System1 took
for the step in its training, the three most probable lengths (control steps) with how often - pass
one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when
the thing is close.

| # | step | who | est_len options | check after it |
|---|---|---|---|---|
| 1 | `reach to the toaster lever` | System1 once, then you | 50 (36%) · 75 (19%) · 100 (12%) | the hand is at the toaster lever, the one the task names - not a neighbouring one |
| 2 | `push the toaster lever down` | System1 once, then you | 50 (75%) · 75 (15%) · 100 (6%) | the one the task names changed: the pointer turned, the light or display changed, or water runs |
| 3 | `retract the arm from the toaster lever` | System1 | 50 (43%) · 100 (21%) · 75 (14%) | the hand is clear of the fixture, nothing came with it |
| 4 | `move over the toaster` | System1 | 50 (52%) · 75 (20%) · 100 (12%) | the open hand is just at the toaster, not touching or pushing it |
| 5 | `wait for the bread` | you |  | what you wait for happened (look between `robot.wait(n)` calls of 50-100 steps) |
| 6 | `reach to the bread` | System1 | 50 (21%) · 75 (20%) · 100 (10%) | the open hand is just at the bread, not touching or pushing it |
| 7 | `grasp the bread` | System1 | 50 (75%) · 75 (14%) · 100 (6%) | the fingers are closed around the bread (`state().holding`, the wrist picture) |
| 8 | `lift the bread` | System1 | 50 (100%) | the bread is clear of what it stood on, still in the fingers |
| 9 | `search for the plate on the dining counter` | System1, often needs one `continue to` | 100 (16%) · 125 (16%) · 175 (15%) | the plate is ahead of the base, in view of the cameras |
| 10 | `go to the plate on the dining counter` | System1, often needs one `continue to` | 50 (67%) · 75 (19%) · 100 (8%) | the plate is ahead of the base, in view of the cameras |
| 11 | `carry the bread to the plate` | System1 | 50 (61%) · 75 (18%) · 100 (12%) | the bread is still held and near the plate - not yet in place: the next step puts it there |
| 12 | `lower the bread onto the plate` | you |  | the bread is down on the plate, still in the fingers |
| 13 | `release the bread` | System1 | 50 (89%) · 75 (11%) | the fingers are open and the bread stayed where it was set |
| 14 | `retract the arm` | System1 | 50 (82%) · 75 (12%) · 100 (4%) | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach to the toaster lever` went to the wrong one or did not take: do it yourself, no retry with System1
- `push the toaster lever down` went to the wrong one or did not take: do it yourself, no retry with System1
- `reach to the bread` stopped partway: `continue to reach to the bread`
- `grasp the bread` missed or slipped: open the fingers, then `grasp the bread again`
- `lift the bread` stopped partway: `continue to lift the bread`
- `search for the plate on the dining counter` stopped partway: `continue to search for the plate on the dining counter`
- `go to the plate on the dining counter` stopped partway: `continue to go to the plate on the dining counter`
- `carry the bread to the plate` stopped partway: `continue to carry the bread to the plate`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the toaster lever, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach to the toaster lever", "code": "print(robot.s1(est_len=50))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len options, most probable first):

- reach: `reach to the toaster lever` (50/75/100), `reach to the sandwich bread` (75/50/150), `reach for the toaster lever` (50/75/125), `reach for the sandwich bread` (50/100/150), `reach to the toaster slot` (250/75/200)
- grasp: `grasp the sandwich bread` (50/75/100), `grasp the bread` (50/75/100), `grasp the toasted bread` (50/75/100)
- pull: `pull the sandwich bread out of the toaster` (50/75/125)
- push: `push the toaster lever down` (50/75/100), `push the lever down` (50/75/125), `push the toaster lever` (50/75/100)
- lift: `lift the sandwich bread` (75/100/125), `lift the sandwich bread out of the toaster` (125/100/75), `lift the bread out of the toaster` (125/75/100), `lift the bread` (50)
- carry: `carry the sandwich bread to the plate` (50/75/100), `carry the sandwich bread to the plate on the dining counter` (75/50/100), `carry the bread to the plate` (50/75/100), `carry the bread to the plate on the dining counter` (50/75/100), `carry the bread over the plate` (50/75/100)
- lower / release: `release the sandwich bread onto the plate` (50/75), `release the bread onto the plate` (50/75), `release the sandwich bread onto the plate on the dining counter` (50/75/100), `place the sandwich bread on the plate` (50/75/100), `release the sandwich bread` (50/75/100)
- press: `press the toaster lever down` (50/75/100), `press the toaster lever` (50/75)
- retract: `retract the arm` (50/75/100), `retract the arm from the plate` (50/75/100), `retract the arm from the toaster` (50/100/125), `retract the arm from the toaster lever` (50/100/75), `retract the arm from the lever` (50/75/175)
- navigate: `go to the plate on the dining counter` (50/75/100), `search for the plate on the dining counter` (100/125/175), `search for a plate on the dining counter` (175/125/200)
