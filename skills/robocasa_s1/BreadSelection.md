System1 has not done this task as a whole; it knows each of its steps from other tasks.

Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. est_len: three choices for
`robot.s1(est_len=...)` (see section 7).

| # | step | who | est_len choices | check after it |
|---|---|---|---|---|
| 1 | `reach to the croissant` | System1 | 50 / 75 / 100 | the open hand is just at the croissant, not touching or pushing it |
| 2 | `grasp the croissant` | System1 | 50 / 75 / 100 | the fingers are closed around the croissant (`state().holding`, the wrist picture) |
| 3 | `lift the croissant` | System1 | 50 / 75 / 125 | the croissant is clear of what it stood on, still in the fingers |
| 4 | `carry the croissant to the cutting board` | System1 | 50 / 75 / 100 | the croissant is still held and near the cutting board - not yet in place: the next step puts it there |
| 5 | `lower the croissant onto the cutting board` | System1 | 50 / 75 / 100 | the croissant is down on the cutting board, still in the fingers |
| 6 | `release the croissant` | System1 | 50 / 75 / 100 | the fingers are open and the croissant stayed where it was set |
| 7 | `reach for the jar of jam in the cabinet` | System1, check closely | 50 / 75 / 100 | the open hand is just at the jar of jam, not touching or pushing it |
| 8 | `grasp the jar of jam` | System1 | 50 / 75 / 100 | the fingers are closed around the jar of jam (`state().holding`, the wrist picture) |
| 9 | `carry the jar of jam to the cutting board` | System1 | 50 / 75 / 100 | the jar of jam is still held and near the cutting board - not yet in place: the next step puts it there |
| 10 | `release the jar of jam on the cutting board` | System1 | 50 / 75 / 100 | the fingers are open and the jar of jam stayed where it was set |
| 11 | `retract the arm` | System1 | 50 / 75 / 100 | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach to the croissant` stopped partway: `continue to reach to the croissant`
- `grasp the croissant` missed or slipped: open the fingers, then `grasp the croissant again`
- `lift the croissant` stopped partway: `continue to lift the croissant`
- `carry the croissant to the cutting board` stopped partway: `continue to carry the croissant to the cutting board`
- `lower the croissant onto the cutting board` stopped partway: `continue to lower the croissant onto the cutting board`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the croissant, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach to the croissant", "code": "print(robot.s1(est_len=50))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len choices):

- reach: `reach to the cabinet door handle` (75 / 100 / 125), `reach to the cabinet door` (75 / 100 / 125), `reach to the croissant` (50 / 75 / 100), `reach for the croissant` (50 / 100 / 125), `reach to the bowl in the cabinet` (100 / 150 / 175)
- grasp: `grasp the croissant` (50 / 75 / 100), `grasp the cabinet door handle` (50 / 100 / 125), `grasp the cutting board` (50 / 75 / 100), `grasp the croissant on the right` (50), `grasp the cabinet right door handle` (50 / 75)
- pull: `pull the cabinet door open` (150 / 175 / 200), `pull the pan out of the cabinet` (75 / 100 / 200), `pull the shaker out of the cabinet` (50 / 75 / 100), `pull the bowl out of the cabinet` (50 / 75 / 100), `pull the kettle out of the cabinet` (100 / 125 / 150)
- push: `push the cabinet door closed` (75 / 100 / 125), `push the cabinet right door closed` (75 / 100 / 150), `push the cabinet left door closed` (50 / 75 / 100), `push the cabinet door the rest of the way open` (50 / 75 / 125), `close the cabinet door` (75 / 125 / 175)
- lift: `lift the cutting board` (50 / 75 / 100), `lift the bowl out of the cabinet` (50 / 75 / 100), `lift the croissant` (50 / 75 / 125), `lift the shaker out of the cabinet` (50 / 75 / 100), `lift the kettle out of the cabinet` (75 / 100 / 150)
- carry: `carry the bread to the cutting board` (50 / 75 / 175), `carry the cheese to the cutting board` (50 / 75 / 100), `carry the knife to the cutting board` (50 / 75 / 125), `carry the potato to the cutting board` (50 / 75 / 100), `carry the croissant to the plate` (50 / 75 / 100)
- lower / release: `release the cutting board` (50 / 75 / 100), `release the bread on the cutting board` (50 / 75 / 125), `lower the cutting board into the sink` (75 / 100 / 125), `release the condiment bottle next to the cutting board` (50 / 75 / 100), `release the shaker in the cabinet` (50 / 75)
- turn: `turn to the cutting board on the counter` (50 / 75 / 100), `rotate the mug in the cabinet so the handle faces right` (50 / 75 / 100), `turn to face the cabinet` (50 / 75 / 100)
- press: `press the sponge against the cutting board` (50 / 75), `press against the cabinet doors` (50 / 75 / 100)
- retract: `retract the arm from the cabinet` (50 / 75 / 100), `retract the arm from the cutting board` (50 / 75 / 100), `retract the arm from the cabinet door` (50 / 100 / 125), `retract the cinnamon bottle from the cabinet` (50 / 75 / 100), `retract the arm away from the cutting board` (50 / 75)
- navigate: `search for the cabinet` (50 / 75 / 100), `go to the cabinet` (50 / 75 / 100), `go to the cutting board on the counter` (50 / 75 / 100), `search for the cutting board on the counter` (50 / 75 / 100), `go back to the cabinet` (50 / 75 / 100)
