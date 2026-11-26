Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach for the sweet potato` | System1 | the open hand is just at the sweet potato in the sink, not touching or pushing it |
| 2 | `grasp the sweet potato` | System1 | the fingers are closed around the sweet potato (`state().holding`, the wrist picture) |
| 3 | `lift the sweet potato` | System1 | the sweet potato is up above the sink's rim, still in the fingers |
| 4 | `go to the cutting board` | you | only when the board is beyond easy reach from the sink: the base slid along the counter, the board in easy reach ahead |
| 5 | `carry the sweet potato to the cutting board` | System1 | the sweet potato is still held, over the board toward its middle - not over the sink's edge, not yet lowered |
| 6 | `lower the sweet potato onto the cutting board` | System1 | the sweet potato is just above or on the board, still in the fingers |
| 7 | `release the sweet potato` | System1 | the fingers are open and the sweet potato rests on the board, not on its edge |
| 8 | `retract the arm from the cutting board` | System1 | the hand is up and clear of the board, nothing came with it |
| 9 | `go to the eggplant in the sink` | you | only if you drove to the board: the base back in front of the sink, the eggplant in easy reach |
| 10 | `reach for the eggplant` | System1 | the open hand is just at the eggplant in the sink, not touching or pushing it |
| 11 | `grasp the eggplant` | System1 | the fingers are closed around the eggplant (`state().holding`, the wrist picture) |
| 12 | `lift the eggplant` | System1 | the eggplant is up above the sink's rim, still in the fingers |
| 13 | `go to the cutting board` | you | only when the board is beyond easy reach from the sink, as before |
| 14 | `carry the eggplant to the cutting board` | System1 | the eggplant is still held, over a free part of the board beside the sweet potato, not yet lowered |
| 15 | `lower the eggplant onto the cutting board` | System1 | the eggplant is just above or on the board, clear of the sweet potato, still in the fingers |
| 16 | `release the eggplant` | System1 | the fingers are open and both vegetables rest on the board, apart, neither on the other |
| 17 | `retract the arm from the cutting board` | System1 | the hand is up and well away from both vegetables, nothing came with it; the episode should end here |

If a step goes wrong:

- `reach for the sweet potato` stopped partway: `continue to reach for the sweet potato`
- `grasp the sweet potato` missed or slipped: open the fingers, then `grasp the sweet potato again`
- `lift the sweet potato` stopped partway: `continue to lift the sweet potato`
- `carry the sweet potato to the cutting board` stopped partway or over the sink's edge: `continue to carry the sweet potato to the cutting board`
- `lower the sweet potato onto the cutting board` stopped high: `continue to lower the sweet potato onto the cutting board`
- a vegetable fell back into the sink: lift the empty hand clear, then `reach for the sweet potato` again; anywhere else, grasp it yourself
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the sweet potato, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach for the sweet potato", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach for the lemon`, `reach for the lime`, `reach for the potato`, `reach for the bell pepper in the sink`, `reach for the broccoli in the sink`
- grasp: `grasp the lemon`, `grasp the sweet potato`, `grasp the lime`, `grasp the potato`, `grasp the tomato`
- lift: `lift the eggplant`, `lift the squash`, `lift the onion`, `lift the lime`, `lift the potato out of the sink`
- carry: `carry the potato to the cutting board`, `carry the onion to the cutting board`, `carry the broccoli to the cutting board`, `carry the eggplant to the cutting board`, `carry the bell pepper to the cutting board`
- lower / release: `release the potato on the cutting board`, `release the bell pepper on the cutting board`, `lower the eggplant onto the cutting board`, `lower the lemon to the cutting board`, `lower the potato to the cutting board`
- retract: `retract the arm`, `retract the arm from the cutting board`, `retract the arm away from the cutting board`, `retract the arm from the potato`, `retract the arm from the broccoli`
