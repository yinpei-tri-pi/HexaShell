Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `est_len` options: how long System1 took
for the step in its training, the three most probable lengths (control steps) with how often - pass
one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when
the thing is close.

| # | step | who | est_len options | check after it |
|---|---|---|---|---|
| 1 | `reach to the microwave start button` | System1 once, then you | 50 (34%) · 75 (25%) · 100 (17%) | the hand is at the microwave start button, the one the task names - not a neighbouring one |
| 2 | `press the start button` | System1 once, then you | 50 (89%) · 75 (9%) · 100 (2%) | the one the task names changed: the pointer turned, the light or display changed, or water runs |
| 3 | `retract the arm` | System1 | 50 (82%) · 75 (12%) · 100 (4%) | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach to the microwave start button` went to the wrong one or did not take: do it yourself, no retry with System1
- `press the start button` went to the wrong one or did not take: do it yourself, no retry with System1
- `retract the arm` stopped partway: finish it yourself (System1 seldom finishes it from there)
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the microwave start button, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach to the microwave start button", "code": "print(robot.s1(est_len=50))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len options, most probable first):

- reach: `reach to the microwave start button` (50/75/100), `reach for the microwave start button` (50/100/75), `reach toward the microwave start button` (50/75/150), `reach to the start button` (50/75/125), `move to the microwave start button` (100/50/75)
- grasp: `close the gripper` (50/100)
- push: `push the start button` (50/75/100)
- press: `press the microwave start button` (50/75/100), `press the start button` (50/75/100), `press the start button on the microwave` (50/75/100), `press microwave start button` (50/75/100), `press the start button on the coffee machine` (50/75/100)
- retract: `retract the arm` (50/75/100), `retract the arm from the microwave` (50/75/100)
