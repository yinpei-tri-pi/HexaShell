Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. est_len: three choices for
`robot.s1(est_len=...)` (see section 7).

| # | step | who | est_len choices | check after it |
|---|---|---|---|---|
| 1 | `reach to the microwave start button` | System1 once, then you | 50 / 75 / 100 | the hand is at the microwave start button, the one the task names - not a neighbouring one |
| 2 | `press the start button` | System1 once, then you | 50 / 75 / 100 | the one the task names changed: the pointer turned, the light or display changed, or water runs |
| 3 | `retract the arm` | System1 | 50 / 75 / 100 | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach to the microwave start button` went to the wrong one or did not take: do it yourself, no retry with System1
- `press the start button` went to the wrong one or did not take: do it yourself, no retry with System1
- `retract the arm` stopped partway: finish it yourself (System1 seldom finishes it from there)
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the microwave start button, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach to the microwave start button", "code": "print(robot.s1(est_len=50))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len choices):

- reach: `reach to the microwave start button` (50 / 75 / 100), `reach for the microwave start button` (50 / 75 / 100), `reach toward the microwave start button` (50 / 75 / 150), `reach to the start button` (50 / 75 / 125), `move to the microwave start button` (50 / 75 / 100)
- grasp: `close the gripper` (50 / 100)
- push: `push the start button` (50 / 75 / 100)
- press: `press the microwave start button` (50 / 75 / 100), `press the start button` (50 / 75 / 100), `press the start button on the microwave` (50 / 75 / 100), `press microwave start button` (50 / 75 / 100), `press the start button on the coffee machine` (50 / 75 / 100)
- retract: `retract the arm` (50 / 75 / 100), `retract the arm from the microwave` (50 / 75 / 100)
