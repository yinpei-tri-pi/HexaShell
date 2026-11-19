Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `est_len` options: how long System1 took
for the step in its training, the three most probable lengths (control steps) with how often - pass
one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when
the thing is close.

| # | step | who | est_len options | check after it |
|---|---|---|---|---|
| 1 | `reach to the toast in the toaster` | System1 | 75 (50%) · 100 (23%) · 125 (19%) | the open hand is just at the toast, not touching or pushing it |
| 2 | `grasp the toast` | you |  | the fingers are closed around the toast (`state().holding`, the wrist picture) |
| 3 | `lift the toast` | System1 | 50 (53%) · 75 (23%) · 100 (11%) | the toast is clear of what it stood on, still in the fingers |
| 4 | `carry the toast to the plate on the left` | System1 | 50 (38%) · 75 (23%) · 100 (14%) | the toast is still held and near the plate on the left - not yet in place: the next step puts it there |
| 5 | `lower the toast to the plate` | System1 | 50 (90%) · 75 (10%) | the toast is down on the plate, still in the fingers |
| 6 | `release the toast on the plate` | System1 | 50 (88%) · 75 (12%) | the fingers are open and the toast stayed where it was set |
| 7 | `retract the arm from the plate` | System1 | 50 (90%) · 75 (7%) · 100 (2%) | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach to the toast in the toaster` stopped partway: `continue to reach to the toast in the toaster`
- `lift the toast` stopped partway: `continue to lift the toast`
- `carry the toast to the plate on the left` stopped partway: `continue to carry the toast to the plate on the left`
- `lower the toast to the plate` stopped partway: `continue to lower the toast to the plate`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the toast in the toaster, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach to the toast in the toaster", "code": "print(robot.s1(est_len=75))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len options, most probable first):

- reach: `reach to the toast in the toaster` (75/100/125), `reach toward the toast` (75/50), `reach to the toast` (75/50/100), `reach toward the toasted item` (50/125), `reach for the toast in the toaster` (50/75/100)
- grasp: `grasp the toast` (50/100/150), `grasp the toasted item` (50/125/75), `close the gripper on the toasted item` (50/75/100)
- lift: `lift the toast out of the toaster` (50/75), `lift the toasted item out of the toaster` (50/75), `lift the toasted item` (50), `lift the toast` (50/75/100), `lift the toasted item out of the toaster toward the plate` (50/75/100)
- carry: `carry the toast to the plate` (50/75/125), `carry the toasted item to the plate` (50/100/75), `carry the toast to the left plate` (50/75/100), `carry the toast to the blue plate` (50/75/100), `carry the toast to the right plate` (50/75/100)
- lower / release: `release the toast onto the plate` (50), `lower the toast to the plate` (50/75), `release the toast on the plate` (50/75), `release the toasted item` (50), `release the toasted item onto the plate` (50)
- retract: `retract the arm` (50/75/100), `retract the arm from the plate` (50/75/100), `retract the arm away from the plate` (50), `retract the arm from the left plate` (50/75/100), `retract the arm from the plate on the left` (50/75)
