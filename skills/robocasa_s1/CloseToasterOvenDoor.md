Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `est_len` options: how long System1 took
for the step in its training, the three most probable lengths (control steps) with how often - pass
one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when
the thing is close.

| # | step | who | est_len options | check after it |
|---|---|---|---|---|
| 1 | `reach to the toaster oven door handle` | System1 | 50 (34%) · 75 (24%) · 100 (13%) | the open hand is just at the toaster oven door handle, not touching or pushing it |
| 2 | `push the toaster oven door closed` | you |  | the toaster oven door is fully shut, no gap |

If a step goes wrong:

- `reach to the toaster oven door handle` stopped partway: `continue to reach to the toaster oven door handle`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the toaster oven door handle, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach to the toaster oven door handle", "code": "print(robot.s1(est_len=50))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len options, most probable first):

- reach: `reach to the toaster oven door handle` (50/75/100), `reach to the toaster oven door` (75/50/100), `reach for the toaster oven door handle` (50/75/125), `reach toward the toaster oven door handle` (50), `reach for the toaster oven door` (75/150/125)
- grasp: `grasp the toaster oven door handle` (50/100/125), `grasp the toaster oven door` (50/75/100), `grasp the bagel on the toaster oven door` (50/75/100)
- pull: `pull the toaster oven door open` (75/50/125), `open the toaster oven door` (50)
- push: `push the toaster oven door closed` (75/100/50), `close the toaster oven door` (50/75/100), `push the toaster oven door the rest of the way open` (50/100/75), `push the toaster oven door fully closed` (50/75/250), `press the door firmly closed` (50)
- lift: `lift the toaster oven door` (50/75/100), `lift the toaster oven door partially closed` (50/75/100)
- retract: `retract the arm from the toaster oven door` (50/75/125), `retract from the toaster oven door` (50/100/75)
