Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the kettle` | System1 | the open hand is just at the kettle, not touching or pushing it |
| 2 | `grasp the kettle` | System1, check closely | the fingers are closed around the kettle (`state().holding`, the wrist picture) |
| 3 | `lift the kettle` | System1, check closely | the kettle is clear of what it stood on, still in the fingers |
| 4 | `carry the kettle to the front-left stove burner` | System1, check closely | the kettle is still held and near the front-left stove burner - not yet in place: the next step puts it there |
| 5 | `lower the kettle onto the front-left stove burner` | System1 | the kettle is down on the front-left stove burner, still in the fingers |
| 6 | `release the kettle` | System1 | the fingers are open and the kettle stayed where it was set |
| 7 | `reach to the stove front-left knob` | System1 once, then you | the hand is at the stove front-left knob, the one the task names - not a neighbouring one |
| 8 | `grasp the stove front-left knob` | System1 once, then you | the fingers are on the stove front-left knob, the one the task names |
| 9 | `turn the stove front-left knob counterclockwise` | System1 once, then you | the one the task names changed: the pointer turned, the light or display changed, or water runs |

If a step goes wrong:

- `reach to the kettle` stopped partway: `continue to reach to the kettle`
- `grasp the kettle` missed or slipped: open the fingers, then `grasp the kettle again`
- `lift the kettle` stopped partway: `continue to lift the kettle`
- `carry the kettle to the front-left stove burner` stopped partway: `continue to carry the kettle to the front-left stove burner`
- `lower the kettle onto the front-left stove burner` stopped partway: `continue to lower the kettle onto the front-left stove burner`
- `reach to the stove front-left knob` went to the wrong one or did not take: do it yourself, no retry with System1
- `grasp the stove front-left knob` went to the wrong one or did not take: do it yourself, no retry with System1
- `turn the stove front-left knob counterclockwise` went to the wrong one or did not take: do it yourself, no retry with System1
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the kettle, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the kettle", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the kettle`, `reach to the stove front-left knob`, `reach for the kettle`, `reach to the stove front-right knob`, `reach for the stove front-left knob`
- grasp: `grasp the kettle`, `grasp the stove front-left knob`, `grasp the stove front-right knob`, `grasp the kettle handle`, `grasp the front-left stove knob`
- lift: `lift the kettle`
- carry: `carry the kettle to the stove burner`, `carry the kettle to the stove front-right burner`, `carry the kettle to the front-left stove burner`, `carry the kettle to the stove front-left burner`, `carry the kettle to the front-right stove burner`
- lower / release: `release the kettle`, `lower the kettle onto the front-left stove burner`, `lower the kettle onto the stove burner`, `lower the kettle onto the front-left burner`, `lower the kettle onto the stove front-right burner`
- turn: `turn on the stove front-left knob counterclockwise`, `turn on the stove front-right knob counterclockwise`, `turn on the front-left stove knob counterclockwise`, `turn on the front-left knob counterclockwise`, `turn on the front-right knob counterclockwise`
- retract: `retract the arm from the kettle`, `retract the arm`, `retract the arm from the knob`, `retract the arm from the stove knob`, `retract the arm from the stove front-left knob`
- navigate: `search for the kettle on the counter`, `go to the kettle on the counter`, `search for the stove burner`, `go to the stove burner`, `search for the stove`
