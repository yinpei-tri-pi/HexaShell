Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `est_len` options: how long System1 took
for the step in its training, the three most probable lengths (control steps) with how often - pass
one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when
the thing is close.

| # | step | who | est_len options | check after it |
|---|---|---|---|---|
| 1 | `reach to the cabinet door handle` | System1 | 75 (19%) · 125 (16%) · 100 (16%) | the open hand is just at the cabinet door handle, not touching or pushing it |
| 2 | `grasp the cabinet door handle` | System1, check closely | 50 (83%) · 100 (6%) · 125 (4%) | the fingers are closed around the cabinet door handle (`state().holding`, the wrist picture) |
| 3 | `pull the cabinet door open` | System1 | 200 (16%) · 150 (16%) · 175 (15%) | the cabinet door is open wide |

If a step goes wrong:

- `reach to the cabinet door handle` stopped partway: `continue to reach to the cabinet door handle`
- `grasp the cabinet door handle` missed or slipped: open the fingers, then `grasp the cabinet door handle again`
- `pull the cabinet door open` stopped partway: `continue to pull the cabinet door open`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the cabinet door handle, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach to the cabinet door handle", "code": "print(robot.s1(est_len=75))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len options, most probable first):

- reach: `reach to the left cabinet door handle` (100/125/75), `reach to the right cabinet door handle` (100/125/75), `reach to the cabinet door handle` (75/125/100), `reach for the cabinet door handle` (50/75/100), `reach for the left cabinet door handle` (100/125/75)
- grasp: `grasp the right cabinet door handle` (50/75/100), `grasp the left cabinet door handle` (50/75/100), `grasp the cabinet door handle` (50/100/125), `grasp the handle` (50/100/150)
- pull: `pull the right cabinet door open` (200/150/125), `pull the left cabinet door open` (200/150/175), `pull the cabinet door open` (200/150/175), `pull the cabinet right door open` (200/100/150)
- push: `push the left cabinet door the rest of the way open` (50/75/100), `push the right cabinet door the rest of the way open` (50/75/100), `push the cabinet door the rest of the way open` (50/75/125)
- retract: `retract the arm slightly` (50/100/75)
- navigate: `back up the base` (50/75/100)
