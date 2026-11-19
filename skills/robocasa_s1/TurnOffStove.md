Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the stove rear-right knob` | System1 once, then you | the hand is at the stove rear-right knob, the one the task names - not a neighbouring one |
| 2 | `grasp the stove rear-right knob` | System1 once, then you | the fingers are on the stove rear-right knob, the one the task names |
| 3 | `turn the stove rear-right knob clockwise` | System1 once, then you | the one the task names changed: the pointer turned, the light or display changed, or water runs |

If a step goes wrong:

- `reach to the stove rear-right knob` went to the wrong one or did not take: do it yourself, no retry with System1
- `grasp the stove rear-right knob` went to the wrong one or did not take: do it yourself, no retry with System1
- `turn the stove rear-right knob clockwise` went to the wrong one or did not take: do it yourself, no retry with System1
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the stove rear-right knob, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the stove rear-right knob", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the stove front-left knob`, `reach to the stove front-right knob`, `reach to the stove rear-left knob`, `reach to the stove rear-right knob`, `reach for the stove rear-right knob`
- grasp: `grasp the stove front-left knob`, `grasp the stove rear-right knob`, `grasp the stove front-right knob`, `grasp the stove rear-left knob`, `grasp the front-left knob`
- turn: `turn off the stove front-left knob clockwise`, `turn off the knob clockwise`, `turn off the stove rear-right knob clockwise`, `turn off the stove rear-left knob clockwise`, `turn off the stove front-right knob clockwise`
- retract: `retract the arm from the knob`
