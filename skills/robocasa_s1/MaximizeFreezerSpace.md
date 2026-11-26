Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reposition the base to align with the freezer` | System1, check closely | the base faces the open freezer compartment squarely, its opening straight ahead - not the closed fridge door; the arm clear of the open door's edge |
| 2 | `reach for the lemon` | System1 | the open hand is just at the lemon on the rack it comes from, not touching or pushing it |
| 3 | `grasp the lemon` | System1 | the fingers are closed around the lemon's body (`state().holding`, the wrist picture) |
| 4 | `lift the lemon` | System1, check closely | the lemon came up with the fingers and clear of its rack (`state().holding`, the wrist picture) - not dropped back onto the rack |
| 5 | `carry the lemon to the highest rack` | System1 | the lemon is still held at the opening of the rack the task names - not yet in place: the next step puts it there |
| 6 | `lower the lemon onto the highest rack` | System1 | the lemon is down on that rack well behind its front edge, beside the foods already there, still in the fingers |
| 7 | `release the lemon on the highest rack` | System1 | the fingers are open and the lemon rests on the rack by itself |
| 8 | `retract the arm from the highest rack` | System1, check closely | the hand is out of the freezer and the lemon is still on the rack - it did not follow the fingers |
| 9 | `reach for the broccoli` | System1 | the open hand is just at the broccoli on the rack it comes from, not touching or pushing it |
| 10 | `grasp the broccoli` | System1 | the fingers are closed around the broccoli's body (`state().holding`, the wrist picture) |
| 11 | `lift the broccoli` | System1, check closely | the broccoli came up with the fingers and clear of its rack (`state().holding`, the wrist picture) - not dropped back onto the rack |
| 12 | `carry the broccoli to the highest rack` | System1 | the broccoli is still held at the opening of the rack the task names - not yet in place: the next step puts it there |
| 13 | `lower the broccoli onto the highest rack` | System1 | the broccoli is down on that rack well behind its front edge, beside the foods already there, still in the fingers |
| 14 | `release the broccoli on the highest rack` | System1 | the fingers are open and the broccoli rests on the rack by itself |
| 15 | `retract the arm from the highest rack` | System1, check closely | the hand is out of the freezer and the broccoli is still on the rack - it did not follow the fingers |
| 16 | `reposition the base to face the freezer door` | System1, check closely | the base stands back from the fridge and past the open door's free edge, out of its swing |
| 17 | `reach to the freezer door handle` | System1 | the hand is at the open freezer door's handle or outer face - not the fridge's closed door |
| 18 | `push the freezer door closed` | System1, often needs one `continue to` | the freezer door is fully shut, no gap; the four foods still on the target rack |

If a step goes wrong:

- `reposition the base to align with the freezer` left the base at a slant or against the door: a short drive of your own
- `reach for the lemon` stopped partway: `continue to reach for the lemon`; stopped again outside the rack: finish it yourself with a short move
- `grasp the lemon` missed or slipped: open the fingers, then `grasp the lemon again`
- `lift the lemon` dropped it back on its rack: no second lift by System1; grasp it yourself (lightly, across its body, the hand in under the rack above) and draw it straight out through the middle of the opening, then give System1 the carry
- `lower the lemon onto the highest rack` stopped at the front edge: `continue to lower the lemon onto the highest rack`
- `retract the arm from the highest rack` pulled the lemon out with it: grasp it again yourself where it is, put it back by hand, open, wait, look, then retract
- `reposition the base to face the freezer door` left the base in front of the opening, in the door's swing: back it out and slide it past the door's free edge yourself
- `push the freezer door closed` stopped with a gap: `continue to push the freezer door closed`, then finish it yourself
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reposition the base to align with the freezer, by System1: <why System1>", "judge": "task_begin", "subgoal": "reposition the base to align with the freezer", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the freezer door`, `reach for the freezer door`, `reach to the freezer door handle`, `reach for the broccoli`, `reach for the orange`
- grasp: `grasp the orange`, `grasp the garlic`, `grasp the lemon`, `grasp the lemon wedge`, `grasp the broccoli`
- pull: `pull the freezer door open`, `pull the garlic clear of the rack`, `pull the steak clear of the rack`, `pull the lime out of the highest rack`, `pull the mango out of the highest rack`
- push: `push the freezer door closed`, `push the fridge door closed`, `push the freezer door wider open`, `push the freezer door the rest of the way open`, `push the freezer door partially closed with the base`
- lift: `lift the orange`, `lift the broccoli`, `lift the shrimp`, `lift the bell pepper`, `lift the squash`
- carry: `carry the orange to the second highest rack`, `carry the kiwi to the second highest rack`, `carry the eggplant to the second highest rack`, `carry the lemon to the second highest rack`, `carry the orange to the highest rack`
- lower / release: `release the lemon on the highest rack`, `release the broccoli on the second highest rack`, `release the carrot on the highest rack`, `release the orange on the highest rack`, `release the bell pepper on the highest rack`
- retract: `retract the arm from the freezer`, `retract the arm from the highest rack`, `retract the arm from the second highest rack`, `retract the arm`, `retract the arm from the fridge`
- navigate: `reposition the base to face the freezer door`, `reposition the base to align with the freezer`, `reposition the base`, `reposition the base to face the fridge door`, `go to the freezer door`
