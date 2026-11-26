Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the oven temperature knob` | System1 once, then you | the open hand is at the knob labelled for temperature (degree marks, read from a zoomed picture) - not the timer knob at the panel's other end |
| 2 | `grasp the oven temperature knob` | System1 once, then you | the fingers are closed on that knob's grip (holding), not beside it |
| 3 | `turn the oven temperature knob clockwise` | System1 once, then you | the pointer turned clockwise a good way onto the degree marks (the episode ends then); a gap that collapsed in the turn means the fingers slid off |

If a step goes wrong:

- `reach to the oven temperature knob` went to the wrong one or did not take: do it yourself, no retry with System1
- `grasp the oven temperature knob` missed or closed beside the grip: do it yourself, no retry with System1
- `turn the oven temperature knob clockwise` slipped off or stopped too soon: regrasp level yourself (back the base off if the elbow is too bent) and turn it with the wrist, no retry with System1
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the oven temperature knob, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the oven temperature knob", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the oven temperature knob`, `reach for the oven temperature knob`, `reach toward the oven temperature knob`, `reach towards the oven temperature knob`, `reach the oven temperature knob`
- grasp: `grasp the oven temperature knob`, `grasp the knob`, `close the gripper on the oven temperature knob`, `close the gripper on the knob`
- turn: `turn the oven temperature knob clockwise`, `turn the knob clockwise`, `turn the oven temperature knob`, `turn the temperature knob`, `turn the knob`
- retract: `retract the arm`
