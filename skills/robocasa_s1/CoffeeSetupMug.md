Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach for the mug` | System1 | the open hand is just at the mug, not touching or pushing it |
| 2 | `grasp the mug` | System1 | the fingers are closed around the mug (`state().holding`, the wrist picture) |
| 3 | `lift the mug` | System1 | the mug is clear of what it stood on, still in the fingers |
| 4 | `carry the mug to the coffee machine dispenser` | System1, often needs one `continue to` | the mug is still held and near the coffee machine dispenser - not yet in place: the next step puts it there |
| 5 | `lower the mug under the coffee machine dispenser` | you | the mug is down under the coffee machine dispenser, still in the fingers |
| 6 | `release the mug` | System1 | the fingers are open and the mug stayed where it was set |
| 7 | `retract the arm` | System1 | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach for the mug` stopped partway: `continue to reach for the mug`
- `grasp the mug` missed or slipped: open the fingers, then `grasp the mug again`
- `lift the mug` stopped partway: `continue to lift the mug`
- `carry the mug to the coffee machine dispenser` stopped partway: `continue to carry the mug to the coffee machine dispenser`
- `retract the arm` stopped partway: finish it yourself (System1 seldom finishes it from there)
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the mug, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach for the mug", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach for the mug`, `reach toward the mug`, `reach to the mug`, `reach for the red mug`, `reach toward the red mug`
- grasp: `grasp the mug`, `grasp the red mug`, `grasp the green mug`, `grasp the yellow mug`, `close the gripper on the mug`
- pull: `pull the coffee machine lever up`
- push: `push the coffee machine lever up`, `push the coffee machine lever`
- lift: `lift the mug`, `lift the red mug`, `lift the yellow mug`
- carry: `carry the mug to the coffee machine dispenser`, `carry the yellow mug to the coffee machine dispenser`, `carry the red mug to the coffee machine dispenser`, `carry the mug under the coffee machine dispenser`, `carry the green mug to the coffee machine dispenser`
- lower / release: `release the mug under the coffee machine dispenser`, `release the red mug under the coffee machine dispenser`, `release the yellow mug under the coffee machine dispenser`, `release the coffee machine lever`, `release the mug under the dispenser`
- press: `press the coffee machine button`
- retract: `retract the arm`, `retract the arm from the coffee machine`, `retract the arm from the coffee machine dispenser`, `retract the arm from the mug`, `retract the arm away from the coffee machine dispenser`
