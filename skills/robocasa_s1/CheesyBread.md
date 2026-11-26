Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach for the wedge of cheese` | System1 | the open hand is just above the wedge of cheese, the fingers either side of it, not touching or pushing it |
| 2 | `grasp the wedge of cheese` | System1 | the fingers are closed around the wedge of cheese (`state().holding`, the wrist picture) |
| 3 | `lift the wedge of cheese` | System1 | the wedge of cheese is clear of the counter, still in the fingers |
| 4 | `carry the wedge of cheese to the slice of bread` | System1 | the wedge of cheese is still held, above the middle of the slice of bread on the cutting board - not yet down |
| 5 | `lower the wedge of cheese onto the slice of bread` | System1 | the wedge of cheese is just over or on the bread itself, not over the bare board beside it, still in the fingers; the bread has not moved on the board |
| 6 | `release the wedge of cheese` | System1 | the fingers are open and the wedge of cheese lies on the bread, the bread still on the cutting board |
| 7 | `retract the arm from the slice of bread` | System1 | the hand is well away from the cheese, nothing came with it |

If a step goes wrong:

- `reach for the wedge of cheese` stopped partway: `continue to reach for the wedge of cheese`
- `grasp the wedge of cheese` missed or slipped: open the fingers, then `grasp the wedge of cheese again`
- `lift the wedge of cheese` stopped partway: `continue to lift the wedge of cheese`
- `carry the wedge of cheese to the slice of bread` stopped partway: `continue to carry the wedge of cheese to the slice of bread`
- `lower the wedge of cheese onto the slice of bread` stopped partway: `continue to lower the wedge of cheese onto the slice of bread`
- the cheese slid off the bread onto the board, or the bread was pushed off the board: grasp it again and set it right, by hand
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the wedge of cheese, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach for the wedge of cheese", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach for the wedge of cheese`, `reach toward the wedge of cheese`, `reach to the wedge of cheese`, `reach towards the wedge of cheese`, `reach for the wedge of cheese on the right`
- grasp: `grasp the wedge of cheese`, `close the gripper on the wedge of cheese`
- lift: `lift the wedge of cheese`
- carry: `carry the wedge of cheese to the slice of bread`, `carry the wedge of cheese to the slice of bread on the left`, `carry the cheese to the slice of bread`, `carry the wedge of cheese to the slice of bread on the right`, `carry the wedge of cheese to the slice of bread on the cutting board`
- lower / release: `lower the wedge of cheese onto the slice of bread`, `release the wedge of cheese`, `lower the cheese onto the slice of bread`, `release the wedge of cheese onto the slice of bread`, `release the cheese`
- retract: `retract the arm`, `retract the arm from the slice of bread`, `retract the arm from the bread`, `retract the arm away from the slice of bread`, `retract the arm from the cutting board`
