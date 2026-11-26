Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the stove front-left knob` | System1 once, then you | the hand is at the knob of the burner the instruction names (say it: `rear-left`, `front-center` ...), counted from the row's outer ends, the oven's numbered dials left out; the burner diagram printed by it agrees |
| 2 | `grasp the stove front-left knob` | System1 once, then you | the fingers hold that knob (`state().holding`), on the knob, not on the panel |
| 3 | `turn on the stove front-left knob counterclockwise` | System1 once, then you | the named burner shows a flame or glows, and its knob's bar turned counter-clockwise from upright |

If a step goes wrong:

- `reach to the stove front-left knob` went to another knob: move the hand along the row to the right one yourself (back a few cm first, the same angles), no retry with System1
- `grasp the stove front-left knob` closed on nothing or on the panel: grasp it yourself, no retry with System1
- `turn on the stove front-left knob counterclockwise` did not light it: turn it yourself at once, no retry with System1
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the stove front-left knob, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the stove front-left knob", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the stove front-left knob`, `reach to the stove rear-left knob`, `reach for the stove front-left knob`, `reach toward the stove front-left knob`, `reach toward the stove front-right knob`
- grasp: `grasp the stove front-right knob`, `grasp the stove front-left knob`, `grasp the front-left knob`, `grasp the stove rear-right knob`, `grasp the front right knob`
- turn: `turn on the knob counterclockwise`, `turn on the stove front-left knob counterclockwise`, `turn on the stove rear-left knob counterclockwise`, `turn on the stove rear-right knob counterclockwise`, `turn on the rear-left knob counterclockwise`
- navigate: `reposition the base to align with the knob`, `reposition the base to align with the stove knobs`, `reposition the base to align with the front-center knob`, `reposition the base to the right`, `reposition the base left to align with the knob`
