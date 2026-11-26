Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach for the kiwi on the fridge shelf` | System1 | the open hand is just at the kiwi, the fingers either side of it, not touching or pushing it |
| 2 | `grasp the kiwi` | System1, check closely | the fingers are closed around the kiwi (`state().holding`, the wrist picture); a small or thin one is missed most: closed fully with it still on the shelf is a miss |
| 3 | `lift the kiwi off the shelf` | System1 | the kiwi is clear of the shelf and drawn out in front of it, still in the fingers (a thin one can read as empty: look at the fingertips) |
| 4 | `carry the kiwi to the fridge drawer` | System1 | the kiwi is held over the middle of the open drawer, below the shelf's front - nothing to do here when the lift already left it there |
| 5 | `lower the kiwi into the fridge drawer` | System1 | the kiwi is down inside the drawer, below its rim and clear of its walls, still in the fingers |
| 6 | `release the kiwi` | System1 | the fingers are open and the kiwi lies inside the drawer, not on its rim |
| 7 | `retract the arm from the fridge drawer` | System1 | the hand is up out of the drawer and away from the kiwi; the doors still stand open |

If a step goes wrong:

- `reach for the kiwi on the fridge shelf` stopped partway: `continue to reach for the kiwi on the fridge shelf`
- `grasp the kiwi` missed or slipped: open the fingers, then `grasp the kiwi again`; a small one missed again: move the open hand to its measured centre and close, by hand
- `lift the kiwi off the shelf` stopped partway: `continue to lift the kiwi off the shelf`
- `carry the kiwi to the fridge drawer` stopped partway: `continue to carry the kiwi to the fridge drawer`
- `lower the kiwi into the fridge drawer` stopped partway: `continue to lower the kiwi into the fridge drawer`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the kiwi on the fridge shelf, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach for the kiwi on the fridge shelf", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the tangerine`, `reach toward the lime`, `reach toward the sweet potato`, `reach for the squash`, `reach for the onion on the fridge shelf`
- grasp: `grasp the lime`, `grasp the kiwi`, `grasp the tangerine`, `grasp the sweet potato`, `grasp the squash`
- pull: `pull the drawer open`, `pull the apple off the shelf`, `pull the mango out of the fridge shelf`, `pull the mango clear of the shelf`, `pull the lime out of the shelf`
- push: `push the drawer further open`, `push the drawer open`
- lift: `lift the lemon wedge off the shelf`, `lift the kiwi off the shelf`, `lift the squash off the shelf`, `lift the sweet potato off the shelf`, `lift the mushroom off the shelf`
- carry: `carry the lime to the fridge drawer`, `carry the tangerine to the fridge drawer`, `carry the kiwi to the fridge drawer`, `carry the mango to the fridge drawer`, `carry the squash to the fridge drawer`
- lower / release: `lower the orange into the fridge drawer`, `lower the lime into the drawer`, `lower the peach into the fridge drawer`, `lower the onion into the fridge drawer`, `release the mango into the fridge drawer`
- retract: `retract the arm from the fridge drawer`, `retract the arm`, `retract the arm from the drawer`, `retract the arm from the fridge`
