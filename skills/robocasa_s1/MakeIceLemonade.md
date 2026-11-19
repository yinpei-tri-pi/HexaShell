System1 has not done this task as a whole; it knows each of its steps from other tasks.

Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. est_len: three choices for
`robot.s1(est_len=...)` (see section 7).

| # | step | who | est_len choices | check after it |
|---|---|---|---|---|
| 1 | `back the base up slightly` | System1 | 50 / 75 / 100 | the hand is clear of the fixture, nothing came with it |
| 2 | `reach to the fridge door handle` | System1 | 75 / 100 / 125 | the open hand is just at the fridge door handle, not touching or pushing it |
| 3 | `grasp the fridge door handle` | System1 | 50 / 75 / 100 | the fingers are closed around the fridge door handle (`state().holding`, the wrist picture) |
| 4 | `pull the fridge door open` | System1, check closely | 150 / 175 / 200 | the fridge door is open wide |
| 5 | `move the base forward` | System1 | 50 / 75 / 100 | the open hand is just at the base forward, not touching or pushing it |
| 6 | `reach to the lemon wedge` | System1 | 75 / 100 / 125 | the open hand is just at the lemon wedge, not touching or pushing it |
| 7 | `grasp the lemon wedge` | System1 | 50 / 75 / 100 | the fingers are closed around the lemon wedge (`state().holding`, the wrist picture) |
| 8 | `lift the lemon wedge` | System1 | 50 / 75 / 125 | the lemon wedge is clear of what it stood on, still in the fingers |
| 9 | `retract the lemon wedge` | you |  | the hand is clear of the fixture, nothing came with it |
| 10 | `search for the glass of lemonade on the counter` | System1 | 50 / 75 / 100 | the glass of lemonade is ahead of the base, in view of the cameras |
| 11 | `go to the glass of lemonade on the counter` | System1 | 50 / 75 / 100 | the glass of lemonade is ahead of the base, in view of the cameras |
| 12 | `carry the lemon wedge to the glass of lemonade` | System1 | 50 / 75 / 100 | the lemon wedge is still held and near the glass of lemonade - not yet in place: the next step puts it there |
| 13 | `lower the lemon wedge into the glass` | you |  | the lemon wedge is down inside the glass, still in the fingers |
| 14 | `release the lemon wedge` | System1 | 50 | the fingers are open and the lemon wedge stayed where it was set |
| 15 | `retract the arm from the glass` | System1 | 50 | the hand is clear of the fixture, nothing came with it |
| 16 | `reposition the base to the ice bowl` | System1 | 50 / 75 / 100 | it did what the words say |
| 17 | `reach to an ice cube` | you |  | the open hand is just at it, not touching or pushing it |
| 18 | `grasp the ice cube` | System1 | 50 / 100 / 125 | the fingers are closed around the ice cube (`state().holding`, the wrist picture) |
| 19 | `lift the ice cube` | System1 | 50 / 75 | the ice cube is clear of what it stood on, still in the fingers |
| 20 | `carry the ice cube to the glass of lemonade` | System1 | 50 / 75 / 100 | the ice cube is still held and near the glass of lemonade - not yet in place: the next step puts it there |
| 21 | `lower the ice cube into the glass` | you |  | the ice cube is down inside the glass, still in the fingers |
| 22 | `release the ice cube` | System1 | 50 | the fingers are open and the ice cube stayed where it was set |
| 23 | `retract the arm` | System1 | 50 / 75 / 100 | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach to the fridge door handle` stopped partway: `continue to reach to the fridge door handle`
- `grasp the fridge door handle` missed or slipped: open the fingers, then `grasp the fridge door handle again`
- `pull the fridge door open` stopped partway: `continue to pull the fridge door open`
- `lift the lemon wedge` stopped partway: `continue to lift the lemon wedge`
- `search for the glass of lemonade on the counter` stopped partway: `continue to search for the glass of lemonade on the counter`
- `go to the glass of lemonade on the counter` stopped partway: `continue to go to the glass of lemonade on the counter`
- `carry the lemon wedge to the glass of lemonade` stopped partway: `continue to carry the lemon wedge to the glass of lemonade`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, back the base up slightly, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "back the base up slightly", "code": "print(robot.s1(est_len=50))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len choices):

- reach: `reach to the fridge door handle` (75 / 100 / 125), `reach to the lemon wedge` (75 / 100 / 125), `reach to the fridge door` (50 / 75 / 100), `reach for the lemon wedge` (100 / 125 / 175), `reach for the glass cup` (75 / 100 / 125)
- grasp: `grasp the lemon wedge` (50 / 75 / 100), `grasp the glass cup` (50 / 75 / 100), `grasp the ice cube tray` (50 / 75 / 100), `grasp the ice cube` (50 / 100 / 125), `grasp the fridge door handle` (50 / 75 / 100)
- pull: `pull the fridge door open` (150 / 175 / 200), `pull the ice cube tray out of the freezer` (50 / 75 / 100), `pull the lemon wedge out of the fridge` (50), `pull the glass cup out of the cabinet` (50), `pull the lemon wedge out of the freezer` (50 / 75 / 125)
- push: `push the fridge door closed` (50 / 75 / 100), `push the fridge door the rest of the way open` (50 / 75 / 125), `press the fridge door firmly closed` (50), `press the fridge door firmly shut` (50), `close the fridge door` (75)
- lift: `lift the ice cube tray` (50 / 75 / 100), `lift the glass cup` (50 / 75 / 100), `lift the lemon wedge` (50 / 75 / 125), `lift the bowl off the counter` (50 / 75 / 100), `lift the tupperware off the counter` (50 / 75 / 125)
- carry: `carry the bowl to the counter` (50 / 75 / 100), `carry the jam to the counter` (150 / 200 / 250), `carry the yogurt to the counter` (75 / 100 / 125), `carry the honey bottle to the counter next to the mug` (125 / 150 / 175), `carry the bowl to the counter next to the milk` (50 / 75 / 100)
- lower / release: `release the bowl on the counter` (50 / 75 / 100), `release the ice cube tray` (50 / 75), `lower the bowl to the counter` (50 / 75 / 100), `release the jam on the counter` (50 / 75 / 100), `lower the cup to the counter next to the sink` (50 / 75 / 100)
- turn: `turn to the counter` (50), `turn to the tupperware on the counter` (50), `turn to the bowl on the counter` (50 / 75 / 100), `turn back to the bowl on the counter` (50 / 75 / 100), `turn back to the counter` (50 / 75 / 100)
- retract: `back the base up slightly` (50 / 75 / 100), `back the base up` (50 / 75 / 100), `retract the arm from the counter` (50 / 75 / 100), `retract the arm from the glass cup` (50 / 75 / 100), `retract the arm with the lemon wedge` (50 / 75 / 125)
- navigate: `go to the bowl on the counter` (50 / 75 / 100), `search for the bowl on the counter` (50 / 75 / 100), `go to the counter` (50 / 75 / 100), `go to the cutting board on the counter` (50 / 75 / 100), `go to the plate on the counter` (50 / 75 / 100)
