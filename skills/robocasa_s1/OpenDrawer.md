Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `est_len` options: how long System1 took
for the step in its training, the three most probable lengths (control steps) with how often - pass
one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when
the thing is close.

| # | step | who | est_len options | check after it |
|---|---|---|---|---|
| 1 | `reach to the right drawer handle` | System1 | 100 (25%) · 125 (23%) · 250 (16%) | the open hand is just at the right drawer handle, not touching or pushing it |
| 2 | `grasp the right drawer handle` | System1, check closely | 50 (50%) · 100 (18%) · 125 (14%) | the fingers are closed around the right drawer handle (`state().holding`, the wrist picture) |
| 3 | `pull the right drawer open` | System1 | 50 (57%) · 100 (15%) · 125 (15%) | the right drawer is open wide |

If a step goes wrong:

- `reach to the right drawer handle` stopped partway: `continue to reach to the right drawer handle`
- `grasp the right drawer handle` missed or slipped: open the fingers, then `grasp the right drawer handle again`
- `pull the right drawer open` stopped partway: `continue to pull the right drawer open`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the right drawer handle, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach to the right drawer handle", "code": "print(robot.s1(est_len=100))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len options, most probable first):

- reach: `reach to the right drawer handle` (100/125/250), `reach to the left drawer handle` (100/125/75), `reach to the right drawer` (125/100/75), `reach for the right drawer handle` (125/100/175), `reach for the left drawer handle` (125/100/150)
- grasp: `grasp the right drawer handle` (50/100/125), `grasp the left drawer handle` (50/100/150), `grasp the handle` (50/100/150), `grasp the drawer handle` (50/75/100), `close the gripper on the handle` (50/75/150)
- pull: `pull the right drawer open` (50/100/125), `pull the left drawer open` (50/125/75), `pull the drawer open` (50/75/100), `pull the right drawer further open` (50/100), `pull the right drawer wider` (50/75/125)
- push: `push the right drawer closed` (50/75/150)
- lift: `lift the straw out of the right drawer` (50/75)
- lower / release: `release the right drawer handle` (50/75/100)
- navigate: `reposition the base to align with the right drawer` (100/75/125), `go to the right drawer` (50/75/100), `rotate the base to align with the right drawer` (50/75/100)
