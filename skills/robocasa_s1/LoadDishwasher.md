Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. est_len: three choices for
`robot.s1(est_len=...)` (see section 7).

| # | step | who | est_len choices | check after it |
|---|---|---|---|---|
| 1 | `reach to the red cup` | System1 | 50 / 75 / 100 | the open hand is just at the red cup, not touching or pushing it |
| 2 | `grasp the red cup` | System1, check closely | 50 / 75 / 100 | the fingers are closed around the red cup (`state().holding`, the wrist picture) |
| 3 | `carry the red cup to the dishwasher` | System1 | 50 / 75 / 100 | the red cup is still held and near the dishwasher - not yet in place: the next step puts it there |
| 4 | `lower the red cup in the dishwasher` | System1 | 50 / 75 / 100 | the red cup is down inside the dishwasher, still in the fingers |
| 5 | `release the red cup` | System1 | 50 / 75 / 100 | the fingers are open and the red cup stayed where it was set |
| 6 | `reach to the brown bowl` | System1 | 125 / 150 / 175 | the open hand is just at the brown bowl, not touching or pushing it |
| 7 | `grasp the brown bowl` | System1, check closely | 50 / 75 / 125 | the fingers are closed around the brown bowl (`state().holding`, the wrist picture) |
| 8 | `carry the brown bowl to the dishwasher` | System1 | 50 / 75 / 100 | the brown bowl is still held and near the dishwasher - not yet in place: the next step puts it there |
| 9 | `lower the brown bowl into the dishwasher` | System1 | 50 / 75 / 100 | the brown bowl is down inside the dishwasher, still in the fingers |
| 10 | `release the brown bowl` | System1 | 50 | the fingers are open and the brown bowl stayed where it was set |
| 11 | `retract the arm from the dishwasher` | System1 | 50 / 75 / 125 | the hand is clear of the fixture, nothing came with it |
| 12 | `reach to the dishwasher door handle` | System1 | 75 / 100 / 125 | the open hand is just at the dishwasher door handle, not touching or pushing it |
| 13 | `push the dishwasher door closed` | you |  | the dishwasher door is fully shut, no gap |

If a step goes wrong:

- `reach to the red cup` stopped partway: `continue to reach to the red cup`
- `grasp the red cup` missed or slipped: open the fingers, then `grasp the red cup again`
- `carry the red cup to the dishwasher` stopped partway: `continue to carry the red cup to the dishwasher`
- `lower the red cup in the dishwasher` stopped partway: `continue to lower the red cup in the dishwasher`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the red cup, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach to the red cup", "code": "print(robot.s1(est_len=75))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len choices):

- reach: `reach to the dishwasher door handle` (75 / 100 / 125), `reach for the bowl` (50 / 75 / 125), `reach for the cup` (125 / 175 / 200), `reach for the dishwasher door handle` (75 / 100 / 150), `reach to the cup` (125 / 175 / 200)
- grasp: `grasp the cup` (50 / 75 / 100), `grasp the bowl` (50 / 75 / 100), `grasp the green cup` (50 / 75 / 100), `grasp the yellow cup` (50 / 75 / 100), `grasp the white bowl` (50 / 75 / 125)
- push: `push the dishwasher door closed` (50 / 75 / 100), `press the door firmly closed` (50)
- lift: `lift the cup` (50 / 75 / 100), `lift the bowl` (50 / 75 / 100)
- carry: `carry the cup to the dishwasher` (75 / 100 / 125), `carry the bowl to the dishwasher` (50 / 75 / 100), `carry the bowl to the cup in the dishwasher` (50 / 75 / 125), `carry the cup to the dishwasher rack` (75 / 100 / 125), `carry the bowl to the dishwasher rack` (50 / 75 / 100)
- lower / release: `release the cup in the dishwasher` (50), `release the cup in the dishwasher rack` (50), `lower the cup into the dishwasher` (50 / 75), `release the bowl in the dishwasher rack` (50), `release the bowl in the dishwasher` (50)
- retract: `retract the arm from the dishwasher` (50 / 75 / 125), `retract the arm from the dishwasher rack` (50 / 75 / 125), `retract the arm from the bowl` (50 / 75 / 100), `retract the arm from the cup` (50 / 75 / 100), `retract from the dishwasher` (50 / 150)
