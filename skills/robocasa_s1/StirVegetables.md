Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach for the corn` | System1 | the open hand is just at the corn, not touching or pushing it |
| 2 | `grasp the corn` | System1 | the fingers are closed around the corn (`state().holding`, the wrist picture) |
| 3 | `carry the corn to the pot` | System1 | the corn is still held and near the pot - not yet in place: the next step puts it there |
| 4 | `lower the corn into the pot` | System1 | the corn is down inside the pot, still in the fingers |
| 5 | `release the corn` | System1 | the fingers are open and the corn stayed where it was set |
| 6 | `reach for the tomato` | System1 | the open hand is just at the tomato, not touching or pushing it |
| 7 | `grasp the tomato` | System1 | the fingers are closed around the tomato (`state().holding`, the wrist picture) |
| 8 | `carry the tomato to the pot` | System1 | the tomato is still held and near the pot - not yet in place: the next step puts it there |
| 9 | `lower the tomato into the pot` | System1 | the tomato is down inside the pot, still in the fingers |
| 10 | `release the tomato` | System1 | the fingers are open and the tomato stayed where it was set |
| 11 | `reach for the spatula` | System1 | the open hand is just at the spatula, not touching or pushing it |
| 12 | `grasp the spatula` | System1 | the fingers are closed around the spatula (`state().holding`, the wrist picture) |
| 13 | `carry the spatula to the pot` | System1 | the spatula is still held and near the pot - not yet in place: the next step puts it there |
| 14 | `lower the spatula into the pot` | System1 | the spatula is down inside the pot, still in the fingers |
| 15 | `stir the vegetables in the pot` | you | it did what the words say |

If a step goes wrong:

- `reach for the corn` stopped partway: `continue to reach for the corn`
- `grasp the corn` missed or slipped: open the fingers, then `grasp the corn again`
- `carry the corn to the pot` stopped partway: `continue to carry the corn to the pot`
- `lower the corn into the pot` stopped partway: `continue to lower the corn into the pot`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the corn, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach for the corn", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach for the spatula`, `reach to the spatula`, `reach for the broccoli`, `reach for the cucumber`, `reach for the garlic`
- grasp: `grasp the spatula`, `grasp the broccoli`, `grasp the cucumber`, `grasp the sweet potato`, `grasp the lime`
- lift: `lift the spatula`, `lift the onion`, `lift the lemon wedge`, `lift the corn`, `lift the lemon`
- carry: `carry the spatula to the pot`, `carry the cucumber to the pot`, `carry the broccoli to the pot`, `carry the sweet potato to the pot`, `carry the lime to the pot`
- lower / release: `lower the spatula into the pot`, `lower the potato into the pot`, `lower the sweet potato into the pot`, `release the potato into the pot`, `release the lemon wedge into the pot`
- retract: `retract the arm from the pot`, `retract the arm`, `retract the arm with the spatula`, `retract the spatula`, `retract the arm to prepare to move the base`
- navigate: `go to the spatula on the counter`, `go to the pot on the stove`, `go back to the pot on the stove`, `search for the spatula on the counter`, `search for the pot on the stove`
