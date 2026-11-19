Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the mug in the cabinet` | System1 | the open hand is just at the mug, not touching or pushing it |
| 2 | `grasp the mug` | System1, check closely | the fingers are closed around the mug (`state().holding`, the wrist picture) |
| 3 | `pull the mug out of the cabinet` | System1 | the mug came out |
| 4 | `carry the mug to the coffee machine dispenser` | System1 | the mug is still held and near the coffee machine dispenser - not yet in place: the next step puts it there |
| 5 | `release the mug under the dispenser` | System1 | the fingers are open and the mug stayed where it was set |
| 6 | `reach to the coffee machine start button` | System1 once, then you | the hand is at the coffee machine start button, the one the task names - not a neighbouring one |
| 7 | `press the start button` | System1 once, then you | the one the task names changed: the pointer turned, the light or display changed, or water runs |
| 8 | `retract the arm` | System1, check closely | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach to the mug in the cabinet` stopped partway: `continue to reach to the mug in the cabinet`
- `grasp the mug` missed or slipped: open the fingers, then `grasp the mug again`
- `pull the mug out of the cabinet` stopped partway: `continue to pull the mug out of the cabinet`
- `carry the mug to the coffee machine dispenser` stopped partway: `continue to carry the mug to the coffee machine dispenser`
- `reach to the coffee machine start button` went to the wrong one or did not take: do it yourself, no retry with System1
- `press the start button` went to the wrong one or did not take: do it yourself, no retry with System1
- `retract the arm` stopped partway: finish it yourself (System1 seldom finishes it from there)
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the mug in the cabinet, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the mug in the cabinet", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the coffee machine start button`, `reach to the mug in the cabinet`, `reach for the coffee machine start button`, `reach for the mug in the cabinet`, `reach to the mug`
- grasp: `grasp the mug`, `grasp the red mug`, `grasp the green mug`
- pull: `pull the mug out of the cabinet`, `pull the mug off the shelf`, `pull the mug back from the shelf`, `pull the red mug out of the cabinet`
- push: `push the start button`
- lift: `lift the mug out of the cabinet`, `lift the mug off the shelf`, `lift the mug clear of the cabinet`, `lift the red mug off the shelf`, `lift the mug`
- carry: `carry the mug to the coffee machine dispenser`, `carry the mug under the coffee machine dispenser`, `carry the mug to the coffee machine`, `carry the red mug to the coffee machine dispenser`, `carry the mug down toward the coffee machine dispenser`
- lower / release: `release the mug under the coffee machine dispenser`, `release the mug`, `release the mug under the dispenser`, `lower the mug under the coffee machine dispenser`, `release the red mug under the dispenser`
- press: `press the coffee machine start button`, `press the start button`, `press the start button on the coffee machine`
- retract: `retract the arm`, `retract the arm from the coffee machine`, `retract the arm from the mug`, `retract the arm from the coffee machine start button`, `retract the arm from the green mug under the coffee machine dispenser`
- navigate: `search for the coffee machine on the counter`, `go to the coffee machine on the counter`, `go to the coffee machine`
