System1 has not done this task as a whole; it knows each of its steps from other tasks.

Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. est_len: three choices for
`robot.s1(est_len=...)` (see section 7).

| # | step | who | est_len choices | check after it |
|---|---|---|---|---|
| 1 | `reach for the shaker` | System1 | 100 / 125 / 150 | the open hand is just at the shaker, not touching or pushing it |
| 2 | `grasp the shaker` | System1 | 50 / 75 / 100 | the fingers are closed around the shaker (`state().holding`, the wrist picture) |
| 3 | `lift the shaker` | System1 | 50 / 75 / 100 | the shaker is clear of what it stood on, still in the fingers |
| 4 | `carry the shaker to the white shaker in the cabinet` | System1 | 50 / 75 / 100 | the shaker is still held and near the white shaker in the cabinet - not yet in place: the next step puts it there |
| 5 | `release the shaker next to the white shaker` | System1 | 50 / 75 / 100 | the fingers are open and the shaker next stayed where it was set |
| 6 | `reach for the condiment bottle` | System1 | 50 / 100 / 125 | the open hand is just at the condiment bottle, not touching or pushing it |
| 7 | `grasp the condiment bottle` | System1 | 50 / 75 / 100 | the fingers are closed around the condiment bottle (`state().holding`, the wrist picture) |
| 8 | `lift the condiment bottle` | System1 | 50 / 75 / 100 | the condiment bottle is clear of what it stood on, still in the fingers |
| 9 | `carry the condiment bottle to the red condiment bottle in the cabinet` | System1 | 50 / 75 / 100 | the condiment bottle is still held and near the red condiment bottle in the cabinet - not yet in place: the next step puts it there |
| 10 | `release the condiment bottle next to the red condiment bottle` | System1 | 50 / 75 / 100 | the fingers are open and the condiment bottle next stayed where it was set |
| 11 | `retract the arm` | System1, check closely | 50 / 75 / 100 | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach for the shaker` stopped partway: `continue to reach for the shaker`
- `grasp the shaker` missed or slipped: open the fingers, then `grasp the shaker again`
- `lift the shaker` stopped partway: `continue to lift the shaker`
- `carry the shaker to the white shaker in the cabinet` stopped partway: `continue to carry the shaker to the white shaker in the cabinet`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the shaker, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach for the shaker", "code": "print(robot.s1(est_len=100))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len choices):

- reach: `reach to the cabinet door handle` (75 / 100 / 125), `reach to the cabinet door` (75 / 100 / 125), `reach to the shaker` (100 / 125 / 175), `reach for the condiment bottle` (50 / 100 / 125), `reach for the shaker` (100 / 125 / 150)
- grasp: `grasp the shaker` (50 / 75 / 100), `grasp the condiment bottle` (50 / 75 / 100), `grasp the cabinet door handle` (50 / 100 / 125), `grasp the shaker on the right` (50 / 75), `grasp the shaker on the left` (50 / 125)
- pull: `pull the cabinet door open` (150 / 175 / 200), `pull the pan out of the cabinet` (75 / 100 / 200), `pull the shaker out of the cabinet` (50 / 75 / 100), `pull the bowl out of the cabinet` (50 / 75 / 100), `pull the kettle out of the cabinet` (100 / 125 / 150)
- push: `push the cabinet door closed` (75 / 100 / 125), `push the cabinet right door closed` (75 / 100 / 150), `push the cabinet left door closed` (50 / 75 / 100), `push the cabinet door the rest of the way open` (50 / 75 / 125), `close the cabinet door` (75 / 125 / 175)
- lift: `lift the condiment bottle` (50 / 75 / 100), `lift the bowl out of the cabinet` (50 / 75 / 100), `lift the shaker` (50 / 75 / 100), `lift the shaker out of the cabinet` (50 / 75 / 100), `lift the kettle out of the cabinet` (75 / 100 / 150)
- carry: `carry the shaker to the counter next to the stove` (50 / 75 / 100), `carry the condiment bottle next to the cutting board` (175 / 250 / 300), `carry the bar soap into the cabinet` (75 / 100 / 125), `carry the condiment bottle to the counter next to the cutting board` (200 / 250 / 350), `carry the shaker to the counter next to the mixing bowl` (100 / 125 / 200)
- lower / release: `release the shaker` (50 / 75), `release the condiment bottle` (50 / 75 / 125), `release the condiment bottle next to the cutting board` (50 / 75 / 100), `release the shaker in the cabinet` (50 / 75), `release the bowl in the cabinet` (50 / 75 / 100)
- turn: `rotate the mug in the cabinet so the handle faces right` (50 / 75 / 100), `turn to face the cabinet` (50 / 75 / 100)
- press: `press against the cabinet doors` (50 / 75 / 100)
- retract: `retract the arm from the cabinet` (50 / 75 / 100), `retract the arm from the shaker` (50 / 75 / 100), `retract the arm from the condiment bottle` (50 / 75 / 100), `retract the arm from the cabinet door` (50 / 100 / 125), `retract the arm with the shaker` (50 / 75)
- navigate: `search for the cabinet` (50 / 75 / 100), `go to the cabinet` (50 / 75 / 100), `go back to the cabinet` (50 / 75 / 100), `go to the glass cup in the cabinet` (50 / 75 / 150), `search for the glass cup in the cabinet` (100 / 125 / 150)
