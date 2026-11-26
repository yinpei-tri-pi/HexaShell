Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the corn in the freezer` | System1, check closely | the open hand is just at the corn - not at the other vegetable on another shelf - not touching or pushing it |
| 2 | `grasp the corn` | System1 | the fingers are closed around the corn (`state().holding`, the wrist picture) |
| 3 | `lift the corn out of the freezer` | System1 | the corn is out of the freezer opening, still in the fingers |
| 4 | `go to the tupperware on the counter` | System1 | the base faces the tupperware within reach, round the open freezer door, the corn still held |
| 5 | `carry the corn to the tupperware on the counter` | System1 | the corn is still held, above the tupperware - not yet in place: the next step puts it there |
| 6 | `lower the corn into the tupperware on the counter` | System1 | the corn is down inside the tupperware's walls, still in the fingers |
| 7 | `release the corn` | System1 | the fingers are open and the corn lies inside the tupperware |
| 8 | `retract the arm from the tupperware` | System1 | the hand is clear of the tupperware, nothing came with it |
| 9 | `go back to the freezer` | System1 | the base stands square in front of the freezer opening, the eggplant ahead |
| 10 | `reach to the eggplant` | System1, check closely | the open hand is just at the eggplant, not touching or pushing it |
| 11 | `grasp the eggplant` | System1 | the fingers are closed around the eggplant (`state().holding`, the wrist picture) |
| 12 | `lift the eggplant out of the freezer` | System1 | the eggplant is out of the freezer opening, still in the fingers |
| 13 | `go back to the tupperware on the counter` | System1 | the base faces the tupperware within reach, the eggplant still held |
| 14 | `carry the eggplant to the tupperware on the counter` | System1 | the eggplant is still held, above the tupperware - not yet in place: the next step puts it there |
| 15 | `lower the eggplant into the tupperware on the counter` | System1 | the eggplant is down inside the tupperware beside the corn, still in the fingers |
| 16 | `release the eggplant` | System1 | the fingers are open and both vegetables lie inside the tupperware |
| 17 | `retract the arm from the tupperware` | System1 | the hand is clear of the tupperware, nothing came with it |
| 18 | `reach to the tupperware` | you | the open hand points straight down over the middle of a short wall of the tupperware, the fingers either side of that wall |
| 19 | `grasp the tupperware` | System1, check closely | the fingers are closed on the wall (`state().holding`), not on a vegetable |
| 20 | `lift the tupperware` | System1, check closely | the tupperware is up off the counter with both vegetables inside, the gap about what it was when it closed |
| 21 | `go back to the freezer` | you | the base is square in front of the freezer opening, still well back, the tupperware held and untouched |
| 22 | `carry the tupperware into the freezer` | you | the tupperware is in the freezer just before the shelf's front edge, still held, both vegetables inside |
| 23 | `lower the tupperware onto the freezer shelf` | you | the tupperware sits on the shelf, wholly on it, still in the fingers |
| 24 | `release the tupperware` | System1 | the fingers are open and the tupperware stayed on the shelf with both vegetables in it |
| 25 | `retract the arm from the freezer` | System1 | the hand is out of the freezer, well away from the tupperware |

If a step goes wrong:

- `reach to the corn in the freezer` went to the other vegetable: take that one first (`grasp the eggplant`), the order does not matter
- `grasp the corn` missed or slipped: open the fingers, then `grasp the corn again`
- `lift the corn out of the freezer` stopped with the hand still in the opening: back the hand out yourself along its pointing direction - never drive or home with it in the opening
- `go to the tupperware on the counter` stopped partway or touched the door: drive yourself (back, sideways, forward), then give System1 the carry
- `lower the corn into the tupperware on the counter` stopped partway: `continue to lower the corn into the tupperware on the counter`
- `grasp the tupperware` closed on the rim's edge or on a vegetable: open, set the hand over the short wall again yourself, then `grasp the tupperware again`
- `lift the tupperware` narrowed the gap: set it back down and grasp it again before carrying
- a gap-change note while you carry the tupperware: stop, back off a little, look before going on
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the corn in the freezer, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the corn in the freezer", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach for the tupperware`, `reach to the tupperware`, `reach to the bell pepper`, `reach for the carrot`, `reach for the squash`
- grasp: `grasp the tupperware`, `grasp the bell pepper`, `grasp the avocado`, `grasp the potato`, `grasp the eggplant`
- pull: `pull the corn out of the freezer`, `pull the eggplant out of the freezer`, `pull the freezer door open`, `pull the lime out of the freezer`, `pull the bell pepper out of the freezer`
- push: `push the freezer door wider open`
- lift: `lift the tupperware`, `lift the tupperware off the counter`, `lift the lemon`, `lift the tupperware container`, `lift the avocado out of the freezer`
- carry: `carry the tupperware into the freezer`, `carry the tupperware to the freezer`, `carry the potato to the tupperware`, `carry the bell pepper to the tupperware on the counter`, `carry the lemon to the tupperware`
- lower / release: `release the tupperware in the freezer`, `release the tupperware`, `release the bell pepper into the tupperware`, `release the lemon into the tupperware`, `release the garlic`
- turn: `turn to the tupperware on the counter`, `turn back to the freezer`, `turn to the freezer`
- retract: `retract the arm`, `retract the arm from the tupperware`, `retract the arm from the freezer`, `retract the arm from the tupperware on the counter`, `retract the arm from the tupperware container`
- navigate: `go to the tupperware on the counter`, `search for the tupperware on the counter`, `search for the freezer`, `go to the freezer`, `go back to the freezer`
