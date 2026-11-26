Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the stove front-left knob` | System1 once, then you | the hand is at the knob of the burner under the kettle (the one bar turned away from upright; say its place: `rear-right` ...), not a neighbour; it often stops a few cm off it |
| 2 | `grasp the stove front-left knob` | System1 once, then you | the fingers hold that knob (`state().holding`) |
| 3 | `turn the stove front-left knob clockwise` | you | the bar turned clockwise, back toward off, in small steps, and the burner still burns; the episode ends when it counts - never counter-clockwise toward the printed small flame, never all the way to off |

If a step goes wrong:

- `reach to the stove front-left knob` stopped beside, above or below the knob: move the open hand onto it yourself, a short move at the same angles, no retry with System1
- `grasp the stove front-left knob` closed on nothing: grasp the knob's bar yourself, no retry with System1
- `turn the stove front-left knob clockwise` by your own calls stalled, BLOCKED or was refused: open, regrasp the bar with the roll half a turn round, and go on clockwise
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the stove front-left knob, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the stove front-left knob", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the stove front-left knob`, `reach for the stove rear-right knob`, `reach to the stove front-right knob`, `reach to the stove rear-left knob`, `reach to the stove rear-center knob`
- grasp: `grasp the stove rear-right knob`, `grasp the stove front-left knob`, `grasp the stove front-right knob`, `grasp the stove rear-left knob`, `grasp the knob`
- push: `push the knob clockwise`
- turn: `turn the knob clockwise`, `turn the stove front-left knob clockwise`, `turn the stove rear-right knob clockwise`, `turn the stove rear-left knob clockwise`, `turn the stove rear-center knob clockwise`
- navigate: `reposition the base to align with the knob`, `reposition the base to align with the stove knobs`, `reposition the base to align with the stove rear-left knob`, `reposition the base to align with the center knob`, `reposition the base to align with the stove rear-right knob`
