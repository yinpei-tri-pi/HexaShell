Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the toaster oven timer knob` | you | the open fingers are astride the timer knob's grip (minutes on its scale, pointer at OFF), the hand level and square to the front - not another knob |
| 2 | `grasp the toaster oven timer knob` | System1 once, then you | the fingers are closed on the timer knob's grip (holding), not on the panel beside it |
| 3 | `turn on the toaster oven timer knob clockwise` | System1 once, then you | the pointer turned clockwise off OFF a good way onto the minutes (the episode ends then); a gap that shrank in the turn means the knob slipped |

If a step goes wrong:

- your `reach to the toaster oven timer knob` stopped a little short: a little further toward the measured knob, keeping the angles
- `grasp the toaster oven timer knob` missed or closed beside the grip: do it yourself, no retry with System1
- `turn on the toaster oven timer knob clockwise` slipped or stopped too soon: turn it on yourself about the knob's axis, no retry with System1
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 2):

```json
{"thought": "<what the last step did>; next, grasp the toaster oven timer knob, by System1: <why System1>", "judge": "subgoal_complete", "subgoal": "grasp the toaster oven timer knob", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the toaster oven timer knob`, `reach for the toaster oven timer knob`, `reach toward the toaster oven timer knob`, `reach towards the toaster oven timer knob`, `move to the toaster oven timer knob`
- grasp: `grasp the toaster oven timer knob`, `grasp the timer knob`, `close the gripper on the timer knob`
- turn: `turn on the toaster oven timer knob clockwise`, `turn on the timer knob clockwise`, `turn on the toaster oven timer knob`, `turn on the timer knob`, `turn on the knob clockwise`
- retract: `retract the arm from the toaster oven`
