Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. est_len: three choices for
`robot.s1(est_len=...)` (see section 7).

| # | step | who | est_len choices | check after it |
|---|---|---|---|---|
| 1 | `reach to the kettle switch` | System1 once, then you | 50 / 75 / 100 | the hand is at the kettle switch, the one the task names - not a neighbouring one |
| 2 | `press the kettle switch down` | System1 once, then you | 50 / 75 / 100 | the one the task names changed: the pointer turned, the light or display changed, or water runs |

If a step goes wrong:

- `reach to the kettle switch` went to the wrong one or did not take: do it yourself, no retry with System1
- `press the kettle switch down` went to the wrong one or did not take: do it yourself, no retry with System1
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the kettle switch, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach to the kettle switch", "code": "print(robot.s1(est_len=75))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len choices):

- reach: `reach to the kettle switch` (50 / 75 / 100), `reach to the kettle lever` (50 / 75 / 100), `move to the kettle switch` (100 / 150 / 200), `reach toward the kettle switch` (50 / 200), `reach toward the kettle` (50 / 75 / 100)
- grasp: `close the gripper` (50 / 100), `grasp the kettle switch` (50 / 75 / 100)
- push: `push the kettle switch down` (50 / 75 / 125), `push down the kettle switch` (50 / 75 / 100), `push the kettle lever down` (50 / 75 / 100)
- press: `press the kettle switch down` (50 / 75 / 100), `press the kettle switch` (50 / 75 / 125), `press the kettle lever down` (50 / 75 / 100), `press down the kettle switch` (50 / 75 / 125), `press the switch down` (50)
- retract: `retract the arm from the kettle` (50 / 75 / 125), `retract from the kettle lever` (50 / 75 / 100), `retract the arm` (50 / 75 / 100)
