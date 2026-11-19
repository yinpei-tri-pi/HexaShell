Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. est_len: three choices for
`robot.s1(est_len=...)` (see section 7).

| # | step | who | est_len choices | check after it |
|---|---|---|---|---|
| 1 | `reach to the kettle` | System1 | 100 / 125 / 150 | the open hand is just at the kettle, not touching or pushing it |
| 2 | `grasp the kettle` | System1, check closely | 50 / 75 / 100 | the fingers are closed around the kettle (`state().holding`, the wrist picture) |
| 3 | `lift the kettle` | System1, check closely | 50 / 75 / 100 | the kettle is clear of what it stood on, still in the fingers |
| 4 | `carry the kettle to the front-left stove burner` | System1, check closely | 50 / 100 / 125 | the kettle is still held and near the front-left stove burner - not yet in place: the next step puts it there |
| 5 | `lower the kettle onto the front-left stove burner` | System1 | 50 / 75 / 100 | the kettle is down on the front-left stove burner, still in the fingers |
| 6 | `release the kettle` | System1 | 50 / 75 / 100 | the fingers are open and the kettle stayed where it was set |
| 7 | `reach to the stove front-left knob` | System1 once, then you | 150 / 175 / 200 | the hand is at the stove front-left knob, the one the task names - not a neighbouring one |
| 8 | `grasp the stove front-left knob` | System1 once, then you | 50 / 75 / 100 | the fingers are on the stove front-left knob, the one the task names |
| 9 | `turn the stove front-left knob counterclockwise` | System1 once, then you | 50 | the one the task names changed: the pointer turned, the light or display changed, or water runs |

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
{"thought": "next, reach to the kettle, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach to the kettle", "code": "print(robot.s1(est_len=125))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len choices):

- reach: `reach to the kettle` (100 / 125 / 150), `reach to the stove front-left knob` (150 / 175 / 200), `reach for the kettle` (100 / 125 / 175), `reach to the stove front-right knob` (125 / 150 / 200), `reach for the stove front-left knob` (125 / 150 / 175)
- grasp: `grasp the kettle` (50 / 75 / 100), `grasp the stove front-left knob` (50 / 75 / 100), `grasp the stove front-right knob` (50 / 75 / 100), `grasp the kettle handle` (50), `grasp the front-left stove knob` (50 / 75)
- lift: `lift the kettle` (50 / 75 / 100)
- carry: `carry the kettle to the stove burner` (50 / 150 / 250), `carry the kettle to the stove front-right burner` (50 / 100 / 125), `carry the kettle to the front-left stove burner` (50 / 100 / 125), `carry the kettle to the stove front-left burner` (50 / 75 / 150), `carry the kettle to the front-right stove burner` (50 / 100 / 150)
- lower / release: `release the kettle` (50 / 75 / 100), `lower the kettle onto the front-left stove burner` (50 / 75 / 100), `lower the kettle onto the stove burner` (50 / 75 / 175), `lower the kettle onto the front-left burner` (50 / 75 / 100), `lower the kettle onto the stove front-right burner` (50 / 75 / 125)
- turn: `turn on the stove front-left knob counterclockwise` (50 / 75 / 100), `turn on the stove front-right knob counterclockwise` (50 / 75 / 100), `turn on the front-left stove knob counterclockwise` (50 / 75), `turn on the front-left knob counterclockwise` (50 / 75 / 150), `turn on the front-right knob counterclockwise` (50 / 75 / 125)
- retract: `retract the arm from the kettle` (50 / 75 / 125), `retract the arm` (50 / 75 / 100), `retract the arm from the knob` (50 / 75 / 125), `retract the arm from the stove knob` (50 / 75 / 150), `retract the arm from the stove front-left knob` (50)
- navigate: `search for the kettle on the counter` (75 / 100 / 125), `go to the kettle on the counter` (50 / 75 / 175), `search for the stove burner` (50 / 75 / 100), `go to the stove burner` (50 / 75 / 100), `search for the stove` (50 / 75 / 125)
