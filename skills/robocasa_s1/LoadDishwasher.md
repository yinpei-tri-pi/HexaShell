Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the red cup` | System1 | the open hand is just at the red cup, not touching or pushing it |
| 2 | `grasp the red cup` | System1, check closely | the fingers are closed around the red cup (`state().holding`, the wrist picture) |
| 3 | `carry the red cup to the dishwasher` | System1 | the red cup is still held and near the dishwasher - not yet in place: the next step puts it there |
| 4 | `lower the red cup in the dishwasher` | System1 | the red cup is down inside the dishwasher, still in the fingers |
| 5 | `release the red cup` | System1 | the fingers are open and the red cup stayed where it was set |
| 6 | `reach to the brown bowl` | System1 | the open hand is just at the brown bowl, not touching or pushing it |
| 7 | `grasp the brown bowl` | System1, check closely | the fingers are closed around the brown bowl (`state().holding`, the wrist picture) |
| 8 | `carry the brown bowl to the dishwasher` | System1 | the brown bowl is still held and near the dishwasher - not yet in place: the next step puts it there |
| 9 | `lower the brown bowl into the dishwasher` | System1 | the brown bowl is down inside the dishwasher, still in the fingers |
| 10 | `release the brown bowl` | System1 | the fingers are open and the brown bowl stayed where it was set |
| 11 | `retract the arm from the dishwasher` | System1 | the hand is clear of the fixture, nothing came with it |
| 12 | `reach to the dishwasher door handle` | System1 | the open hand is just at the dishwasher door handle, not touching or pushing it |
| 13 | `push the dishwasher door closed` | you | the dishwasher door is fully shut, no gap |

If a step goes wrong:

- `reach to the red cup` stopped partway: `continue to reach to the red cup`
- `grasp the red cup` missed or slipped: open the fingers, then `grasp the red cup again`
- `carry the red cup to the dishwasher` stopped partway: `continue to carry the red cup to the dishwasher`
- `lower the red cup in the dishwasher` stopped partway: `continue to lower the red cup in the dishwasher`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the red cup, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the red cup", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the dishwasher door handle`, `reach for the bowl`, `reach for the cup`, `reach for the dishwasher door handle`, `reach to the cup`
- grasp: `grasp the cup`, `grasp the bowl`, `grasp the green cup`, `grasp the yellow cup`, `grasp the white bowl`
- push: `push the dishwasher door closed`, `press the door firmly closed`
- lift: `lift the cup`, `lift the bowl`
- carry: `carry the cup to the dishwasher`, `carry the bowl to the dishwasher`, `carry the bowl to the cup in the dishwasher`, `carry the cup to the dishwasher rack`, `carry the bowl to the dishwasher rack`
- lower / release: `release the cup in the dishwasher`, `release the cup in the dishwasher rack`, `lower the cup into the dishwasher`, `release the bowl in the dishwasher rack`, `release the bowl in the dishwasher`
- retract: `retract the arm from the dishwasher`, `retract the arm from the dishwasher rack`, `retract the arm from the bowl`, `retract the arm from the cup`, `retract from the dishwasher`
