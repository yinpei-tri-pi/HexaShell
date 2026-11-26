Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the microwave stop button` | System1 once, then you | the closed fingertips are just in front of STOP (read the label in a zoomed picture) - not a number key or START |
| 2 | `press the microwave stop button` | System1 once, then you | the fingertips touched STOP ("short of target" just before it is a touch); the display does not change - the next step tells |
| 3 | `retract the arm` | System1 | the hand is well back from the panel, straight out; the episode ends on the way if STOP took - still running: re-aim and press STOP again |

If a step goes wrong:

- `reach to the microwave stop button` went to the wrong one or did not take: do it yourself, closed and level, square to STOP, no retry with System1
- `press the microwave stop button` ended beside STOP: re-aim from a wrist picture and press it yourself, straight in, no retry with System1
- `retract the arm` stopped partway or left the hand near the panel: back it straight out yourself, well clear, before judging the press
- still running after the hand is well back: re-aim on STOP and press again, then back out again - never press START
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the microwave stop button, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the microwave stop button", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the microwave stop button`, `reach toward the microwave stop button`, `move to the microwave stop button`, `reach to the stop button on the microwave`, `reach for the microwave stop button`
- grasp: `close the gripper`
- press: `press the microwave stop button`, `press the stop button`, `press the stop button on the microwave`
- retract: `retract the arm`, `retract the arm from the microwave`
