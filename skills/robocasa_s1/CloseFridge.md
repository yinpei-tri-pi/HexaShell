Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `est_len` options: how long System1 took
for the step in its training, the three most probable lengths (control steps) with how often - pass
one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when
the thing is close.

| # | step | who | est_len options | check after it |
|---|---|---|---|---|
| 1 | `reach to the fridge door handle` | System1 | 75 (24%) · 100 (24%) · 125 (19%) | the open hand is just at the fridge door handle, not touching or pushing it |
| 2 | `push the fridge door closed` | System1 | 75 (39%) · 50 (24%) · 100 (24%) | the fridge door is fully shut, no gap |

If a step goes wrong:

- `reach to the fridge door handle` stopped partway: `continue to reach to the fridge door handle`
- `push the fridge door closed` left a gap (the door not latched): one System1 try with `press the fridge door firmly closed`, then finish it yourself
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the fridge door handle, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach to the fridge door handle", "code": "print(robot.s1(est_len=75))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len options, most probable first):

- reach: `reach to the left fridge door` (75/100/50), `reach to the right fridge door` (75/100/50), `reach to the fridge door` (50/100/75), `reach to the right fridge door handle` (50/75/100), `reach to the fridge door handle` (75/100/125)
- grasp: `grasp the right fridge door handle` (50/75/100), `grasp the left fridge door handle` (50/75/100)
- push: `push the right fridge door closed` (50/75/100), `push the left fridge door closed` (75/50/100), `push the fridge door closed` (75/50/100), `press the door firmly closed` (50), `press the fridge door firmly closed` (50)
- retract: `retract the arm from the right fridge door` (50), `retract the arm from the right door` (50/75/100), `retract from the right fridge door` (50/75), `retract the arm from the left door` (50/75/100), `retract the arm from the left fridge door` (50/100)
- navigate: `reposition the base` (50/75/100), `reposition the base to the right fridge door` (50/75/100), `reposition the base to align with the door` (100/50), `reposition the base to prepare to close the door` (75/50/100)
