Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the kettle switch` | System1 once, then you | the hand is at the kettle switch, the one the task names - not a neighbouring one |
| 2 | `press the kettle switch down` | System1 once, then you | the one the task names changed: the pointer turned, the light or display changed, or water runs |

If a step goes wrong:

- `reach to the kettle switch` went to the wrong one or did not take: do it yourself, no retry with System1
- `press the kettle switch down` went to the wrong one or did not take: do it yourself, no retry with System1
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the kettle switch, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the kettle switch", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the kettle switch`, `reach to the kettle lever`, `move to the kettle switch`, `reach toward the kettle switch`, `reach toward the kettle`
- grasp: `close the gripper`, `grasp the kettle switch`
- push: `push the kettle switch down`, `push down the kettle switch`, `push the kettle lever down`
- press: `press the kettle switch down`, `press the kettle switch`, `press the kettle lever down`, `press down the kettle switch`, `press the switch down`
- retract: `retract the arm from the kettle`, `retract from the kettle lever`, `retract the arm`
