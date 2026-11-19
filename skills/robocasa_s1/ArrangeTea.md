System1 has not done this task as a whole; it knows each of its steps from other tasks.

Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. est_len: three choices for
`robot.s1(est_len=...)` (see section 7).

| # | step | who | est_len choices | check after it |
|---|---|---|---|---|
| 1 | `reach to the kettle` | System1 | 100 / 125 / 150 | the open hand is just at the kettle, not touching or pushing it |
| 2 | `grasp the kettle` | System1 | 50 / 75 / 100 | the fingers are closed around the kettle (`state().holding`, the wrist picture) |
| 3 | `lift the kettle` | System1 | 50 / 75 / 100 | the kettle is clear of what it stood on, still in the fingers |
| 4 | `carry the kettle to the tray` | System1 | 50 / 75 / 100 | the kettle is still held and near the tray - not yet in place: the next step puts it there |
| 5 | `lower the kettle onto the tray` | System1 | 50 / 75 / 100 | the kettle is down on the tray, still in the fingers |
| 6 | `release the kettle` | System1 | 50 / 75 / 100 | the fingers are open and the kettle stayed where it was set |
| 7 | `reach to the mug in the cabinet` | System1 | 125 / 150 / 175 | the open hand is just at the mug, not touching or pushing it |
| 8 | `grasp the mug` | System1 | 50 / 75 / 100 | the fingers are closed around the mug (`state().holding`, the wrist picture) |
| 9 | `pull the mug out of the cabinet` | System1 | 50 / 75 / 100 | the mug came out |
| 10 | `carry the mug to the tray` | System1 | 75 / 100 / 125 | the mug is still held and near the tray - not yet in place: the next step puts it there |
| 11 | `lower the mug onto the tray` | System1 | 50 / 75 / 100 | the mug is down on the tray, still in the fingers |
| 12 | `release the mug` | System1 | 50 / 75 / 100 | the fingers are open and the mug stayed where it was set |
| 13 | `reach to the left cabinet door` | System1 | 75 / 100 / 125 | the open hand is just at the left cabinet door, not touching or pushing it |
| 14 | `push the left cabinet door closed` | System1 | 50 / 75 / 100 | the left cabinet door is fully shut, no gap |
| 15 | `retract the arm from the left cabinet door` | System1 | 50 / 75 / 100 | the hand is clear of the fixture, nothing came with it |
| 16 | `reach to the right cabinet door` | System1 | 75 / 100 / 125 | the open hand is just at the right cabinet door, not touching or pushing it |
| 17 | `push the right cabinet door closed` | you |  | the right cabinet door is fully shut, no gap |

If a step goes wrong:

- `reach to the kettle` stopped partway: `continue to reach to the kettle`
- `grasp the kettle` missed or slipped: open the fingers, then `grasp the kettle again`
- `lift the kettle` stopped partway: `continue to lift the kettle`
- `carry the kettle to the tray` stopped partway: `continue to carry the kettle to the tray`
- `lower the kettle onto the tray` stopped partway: `continue to lower the kettle onto the tray`
- `pull the mug out of the cabinet` stopped partway: `continue to pull the mug out of the cabinet`
- `push the left cabinet door closed` left a gap (the door not latched): one System1 try with `press the left cabinet door firmly closed`, then finish it yourself
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the kettle, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach to the kettle", "code": "print(robot.s1(est_len=125))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len choices):

- reach: `reach to the right cabinet door handle` (75 / 100 / 125), `reach to the left cabinet door handle` (75 / 100 / 125), `reach to the left cabinet door` (75 / 100 / 125), `reach to the right cabinet door` (75 / 100 / 125), `reach to the cabinet door handle` (75 / 100 / 125)
- grasp: `grasp the kettle` (50 / 75 / 100), `grasp the right cabinet door handle` (50 / 75 / 100), `grasp the left cabinet door handle` (50 / 75 / 100), `grasp the cabinet door handle` (50 / 100 / 125), `grasp the kettle non electric` (50 / 75 / 100)
- pull: `pull the right cabinet door open` (125 / 150 / 200), `pull the left cabinet door open` (150 / 175 / 200), `pull the cabinet door open` (150 / 175 / 200), `pull the pan out of the cabinet` (75 / 100 / 200), `pull the shaker out of the cabinet` (50 / 75 / 100)
- push: `push the left cabinet door closed` (50 / 75 / 100), `push the right cabinet door closed` (50 / 75 / 100), `push the cabinet door closed` (75 / 100 / 125), `push the kettle lid closed` (50 / 75 / 100), `push the left cabinet door the rest of the way open` (50 / 75 / 100)
- lift: `lift the kettle` (50 / 75 / 100), `lift the bowl out of the cabinet` (50 / 75 / 100), `lift the shaker out of the cabinet` (50 / 75 / 100), `lift the kettle non electric` (50 / 75 / 100), `lift the kettle out of the cabinet` (75 / 100 / 150)
- carry: `carry the bowl to the tray` (50 / 75 / 125), `carry the milk to the tray` (50 / 75 / 100), `carry the carrot to the tray` (50 / 75 / 100), `carry the pitcher to the tray` (50 / 100 / 125), `carry the cupcake to the tray` (50 / 75 / 100)
- lower / release: `release the kettle` (50 / 75 / 100), `release the shaker in the cabinet` (50 / 75), `release the kettle in the sink` (50 / 75 / 100), `lower the kettle to the dining table` (50 / 75 / 125), `release the bowl in the cabinet` (50 / 75 / 100)
- turn: `rotate the mug in the cabinet so the handle faces right` (50 / 75 / 100), `turn to face the cabinet` (50 / 75 / 100)
- press: `press the kettle button` (50 / 75), `press the kettle switch` (50 / 75 / 125), `press the kettle switch down` (50 / 75 / 100), `press the kettle lever down` (50 / 75 / 100), `press down the kettle switch` (50 / 75 / 125)
- retract: `retract the arm from the cabinet` (50 / 75 / 100), `retract the arm from the tray` (50 / 75 / 100), `retract the arm from the kettle` (50 / 75 / 125), `retract the arm from the right cabinet door` (50 / 75 / 100), `retract the arm from the left cabinet door` (50 / 75 / 100)
- navigate: `search for the cabinet` (50 / 75 / 100), `go to the tray on the dining counter` (50 / 75 / 100), `go to the cabinet` (50 / 75 / 100), `search for the tray on the dining counter` (125 / 150 / 200), `go back to the cabinet` (50 / 75 / 100)
