Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. est_len: three choices for
`robot.s1(est_len=...)` (see section 7).

| # | step | who | est_len choices | check after it |
|---|---|---|---|---|
| 1 | `reach for the mug` | System1 | 50 / 75 / 125 | the open hand is just at the mug, not touching or pushing it |
| 2 | `grasp the mug` | System1 | 50 / 75 / 100 | the fingers are closed around the mug (`state().holding`, the wrist picture) |
| 3 | `lift the mug` | System1 | 50 / 75 / 100 | the mug is clear of what it stood on, still in the fingers |
| 4 | `carry the mug to the coffee machine dispenser` | System1, often needs one `continue to` | 50 / 200 / 250 | the mug is still held and near the coffee machine dispenser - not yet in place: the next step puts it there |
| 5 | `lower the mug under the coffee machine dispenser` | you |  | the mug is down under the coffee machine dispenser, still in the fingers |
| 6 | `release the mug` | System1 | 50 / 75 / 100 | the fingers are open and the mug stayed where it was set |
| 7 | `retract the arm` | System1 | 50 / 75 / 100 | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach for the mug` stopped partway: `continue to reach for the mug`
- `grasp the mug` missed or slipped: open the fingers, then `grasp the mug again`
- `lift the mug` stopped partway: `continue to lift the mug`
- `carry the mug to the coffee machine dispenser` stopped partway: `continue to carry the mug to the coffee machine dispenser`
- `retract the arm` stopped partway: finish it yourself (System1 seldom finishes it from there)
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the mug, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach for the mug", "code": "print(robot.s1(est_len=125))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len choices):

- reach: `reach for the mug` (50 / 75 / 125), `reach toward the mug` (50 / 75 / 125), `reach to the mug` (100 / 125 / 150), `reach for the red mug` (50 / 75 / 125), `reach toward the red mug` (50 / 75)
- grasp: `grasp the mug` (50 / 75 / 100), `grasp the red mug` (50 / 75 / 100), `grasp the green mug` (50 / 75 / 100), `grasp the yellow mug` (50 / 100 / 175), `close the gripper on the mug` (50 / 100 / 125)
- pull: `pull the coffee machine lever up` (50 / 75 / 125)
- push: `push the coffee machine lever up` (50 / 75 / 100), `push the coffee machine lever` (50 / 75 / 100)
- lift: `lift the mug` (50 / 75 / 100), `lift the red mug` (50 / 75 / 100), `lift the yellow mug` (50 / 75 / 100)
- carry: `carry the mug to the coffee machine dispenser` (50 / 200 / 250), `carry the yellow mug to the coffee machine dispenser` (50 / 75 / 175), `carry the red mug to the coffee machine dispenser` (50 / 200 / 250), `carry the mug under the coffee machine dispenser` (50 / 175 / 200), `carry the green mug to the coffee machine dispenser` (50 / 75 / 100)
- lower / release: `release the mug under the coffee machine dispenser` (50 / 75 / 200), `release the red mug under the coffee machine dispenser` (50), `release the yellow mug under the coffee machine dispenser` (50 / 75 / 100), `release the coffee machine lever` (50 / 75 / 100), `release the mug under the dispenser` (50 / 100)
- press: `press the coffee machine button` (50 / 75 / 200)
- retract: `retract the arm` (50 / 75 / 100), `retract the arm from the coffee machine` (50 / 75), `retract the arm from the coffee machine dispenser` (50), `retract the arm from the mug` (50 / 75 / 125), `retract the arm away from the coffee machine dispenser` (50 / 75 / 100)
