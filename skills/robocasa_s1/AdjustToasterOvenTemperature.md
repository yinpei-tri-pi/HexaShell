Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the toaster oven temperature knob` | System1 once, then you | the open fingers are astride the temperature dial's grip (Warm and degree numbers on its scale, read from a zoomed picture) - not the function, doneness or timer knob beside it |
| 2 | `grasp the toaster oven temperature knob` | System1 once, then you | the fingers are closed on that dial's grip (holding), not on the panel beside it |
| 3 | `turn the toaster oven temperature knob clockwise` ("Increase"), `turn the toaster oven temperature knob counterclockwise` ("Decrease") | System1 once, then you | the pointer moved a good way along the scale the way the instruction says; the episode ends when it has gone far enough |

If a step goes wrong:

- `reach to the toaster oven temperature knob` went to the wrong one or stopped short at a slant: do it yourself, level and square to the dial, no retry with System1
- `grasp the toaster oven temperature knob` missed or closed beside the grip: do it yourself, no retry with System1
- the turn went the wrong way, slipped or stopped too soon: turn it yourself about the dial's axis, no retry with System1
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the toaster oven temperature knob, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the toaster oven temperature knob", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the toaster oven temperature knob`, `reach for the toaster oven temperature knob`, `reach toward the toaster oven temperature knob`, `reach toward the toaster oven`, `reach toward the toaster oven knob`
- grasp: `grasp the toaster oven temperature knob`, `grasp the temperature knob`, `grasp the knob`, `close the gripper on the knob`, `close the gripper on the toaster oven temperature knob`
- turn: `turn the toaster oven temperature knob counterclockwise`, `turn the toaster oven temperature knob clockwise`, `turn the knob counterclockwise`, `turn the temperature knob clockwise`, `turn the temperature knob counterclockwise`
- retract: `retract the arm from the toaster oven`
