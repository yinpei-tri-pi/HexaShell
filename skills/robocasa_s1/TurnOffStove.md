Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `est_len` options: how long System1 took
for the step in its training, the three most probable lengths (control steps) with how often - pass
one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when
the thing is close.

| # | step | who | est_len options | check after it |
|---|---|---|---|---|
| 1 | `reach to the stove rear-right knob` | System1 once, then you | 150 (18%) · 200 (16%) · 250 (14%) | the hand is at the stove rear-right knob, the one the task names - not a neighbouring one |
| 2 | `grasp the stove rear-right knob` | System1 once, then you | 50 (77%) · 75 (8%) · 100 (6%) | the fingers are on the stove rear-right knob, the one the task names |
| 3 | `turn the stove rear-right knob clockwise` | System1 once, then you | 50 (53%) · 75 (12%) · 150 (12%) | the one the task names changed: the pointer turned, the light or display changed, or water runs |

If a step goes wrong:

- `reach to the stove rear-right knob` went to the wrong one or did not take: do it yourself, no retry with System1
- `grasp the stove rear-right knob` went to the wrong one or did not take: do it yourself, no retry with System1
- `turn the stove rear-right knob clockwise` went to the wrong one or did not take: do it yourself, no retry with System1
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the stove rear-right knob, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach to the stove rear-right knob", "code": "print(robot.s1(est_len=150))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len options, most probable first):

- reach: `reach to the stove front-left knob` (200/150/175), `reach to the stove front-right knob` (200/125/150), `reach to the stove rear-left knob` (200/250/150), `reach to the stove rear-right knob` (150/200/250), `reach for the stove rear-right knob` (200/250/175)
- grasp: `grasp the stove front-left knob` (50/75/100), `grasp the stove rear-right knob` (50/75/100), `grasp the stove front-right knob` (50/75/100), `grasp the stove rear-left knob` (50/100/75), `grasp the front-left knob` (50/100/75)
- turn: `turn off the stove front-left knob clockwise` (75/50/100), `turn off the knob clockwise` (100/50/75), `turn off the stove rear-right knob clockwise` (50/75/200), `turn off the stove rear-left knob clockwise` (75/50/125), `turn off the stove front-right knob clockwise` (75/50/125)
- retract: `retract the arm from the knob` (50/75/125)
