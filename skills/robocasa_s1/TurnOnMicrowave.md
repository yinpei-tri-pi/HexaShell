Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the microwave start button` | System1 once, then you | the hand is at the microwave start button, the one the task names - not a neighbouring one |
| 2 | `press the start button` | System1 once, then you | the one the task names changed: the pointer turned, the light or display changed, or water runs |
| 3 | `retract the arm` | System1 | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach to the microwave start button` went to the wrong one or did not take: do it yourself, no retry with System1
- `press the start button` went to the wrong one or did not take: do it yourself, no retry with System1
- `retract the arm` stopped partway: finish it yourself (System1 seldom finishes it from there)
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the microwave start button, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the microwave start button", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the microwave start button`, `reach for the microwave start button`, `reach toward the microwave start button`, `reach to the start button`, `move to the microwave start button`
- grasp: `close the gripper`
- push: `push the start button`
- press: `press the microwave start button`, `press the start button`, `press the start button on the microwave`, `press microwave start button`, `press the start button on the coffee machine`
- retract: `retract the arm`, `retract the arm from the microwave`
