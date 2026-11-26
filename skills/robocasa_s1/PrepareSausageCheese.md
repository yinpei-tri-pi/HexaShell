Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the left fridge door handle` | System1 | the open hand is just at the left fridge door handle, not touching or pushing it |
| 2 | `grasp the left fridge door handle` | System1 | the fingers are closed around the left fridge door handle (`state().holding`, the wrist picture) |
| 3 | `pull the left fridge door open` | System1 | the left fridge door is open wide and the hand has let go of it |
| 4 | `reach to the right fridge door handle` | System1 | the open hand is just at the right fridge door handle, not touching or pushing it |
| 5 | `grasp the right fridge door handle` | System1 | the fingers are closed around the right fridge door handle (`state().holding`, the wrist picture) |
| 6 | `pull the right fridge door open` | System1 | the right fridge door is open wide and the hand has let go of it; the top two shelves are in clear view |
| 7 | `move the base forward` | System1 | the base is square to the shelves, the cheese in easy reach, not touching either door |
| 8 | `reach to the cheese` | System1 | the open hand is just at the cheese on its shelf, not touching or pushing it back |
| 9 | `grasp the cheese` | System1, check closely | the fingers are closed around the cheese's body (`state().holding`, a width about its size, the wrist picture) |
| 10 | `lift the cheese` | System1 | the cheese is up off the shelf and the hand drawn back out of the fridge, still in the fingers |
| 11 | `search for the cutting board on the counter` | System1 | the cutting board with the bread on it is in view of the cameras |
| 12 | `go to the cutting board on the counter` | System1 | the base stands square to that counter, the board in easy reach ahead, the cheese still held |
| 13 | `carry the cheese to the cutting board` | System1 | the cheese is still held, over bare board beside the bread - not over the bread or the knife, not yet lowered |
| 14 | `lower the cheese to the cutting board` | System1 | the cheese is just above or on the bare board, still in the fingers |
| 15 | `release the cheese` | System1 | the fingers are open and the cheese lies on the board itself, beside the bread |
| 16 | `retract the arm from the cutting board` | System1 | the hand is up and clear of the board, nothing came with it |
| 17 | `go back to the fridge` | you | the base back at its stance in front of the open fridge (drive the legs you came by), the doors still open, the sausage in easy reach |
| 18 | `reach to the sausage` | System1 | the open hand is just at the sausage, its middle between the fingers, not pushing it back |
| 19 | `grasp the sausage` | System1, check closely | the fingers are closed across the sausage's middle (`state().holding`, a width about its thickness, the wrist picture) |
| 20 | `lift the sausage` | System1 | the sausage is up off the shelf and the hand drawn back out of the fridge, still in the fingers |
| 21 | `go to the cutting board on the counter` | you | the base back at the stance you used for the cheese, the board in easy reach, the sausage still held |
| 22 | `carry the sausage to the cutting board` | System1 | the sausage is still held, over bare board clear of the bread, the knife and the cheese, not yet lowered |
| 23 | `lower the sausage to the cutting board` | System1 | the sausage is just above or on the bare board, still in the fingers |
| 24 | `release the sausage` | System1 | the fingers are open and the sausage and the cheese both lie on the board itself |
| 25 | `retract the arm from the cutting board` | System1 | the hand is up and well away from the board, the cheese and the sausage; the episode should end here |

If a step goes wrong:

- `reach to the left fridge door handle` stopped partway: `continue to reach to the left fridge door handle`
- `grasp the left fridge door handle` missed or slipped: open the fingers, then `grasp the left fridge door handle again`
- `pull the left fridge door open` left the door half open: `continue to pull the left fridge door open`
- `move the base forward` stopped short or at a slant: drive in yourself, square to the shelves, as its own turn `move the base forward`
- `grasp the cheese` missed or slipped: open the fingers, then `grasp the cheese again`; a second miss: grasp it yourself (notes)
- `lift the cheese` came out empty: look where it went; on a shelf, grasp it yourself; on the floor it is lost
- `search for the cutting board on the counter` stopped partway: `continue to search for the cutting board on the counter`
- `go to the cutting board on the counter` stopped short or at a slant: one `continue to go to the cutting board on the counter`, then drive the rest yourself
- the held thing's gap narrowed during a drive, or a drive was refused as slipping: set it down on the nearest counter and regrasp it yourself (notes)
- `carry the cheese to the cutting board` stopped partway: `continue to carry the cheese to the cutting board`
- `lower the cheese to the cutting board` stopped high: `continue to lower the cheese to the cutting board`
- an item landed on the bread or the knife: pick it up yourself and set it on bare board
- a fridge door pushed shut on the way back: `reach to` its handle, `grasp`, `pull ... open` again by System1
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the left fridge door handle, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the left fridge door handle", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the cheese`, `reach to the sausage`, `reach to the right fridge door handle`, `reach to the left fridge door handle`, `reach for the sausage`
- grasp: `grasp the sausage`, `grasp the cheese`, `grasp the right fridge door handle`, `grasp the left fridge door handle`, `grasp the fridge door handle`
- pull: `pull the right fridge door open`, `pull the left fridge door open`, `pull the fridge door open`, `pull the sausage out of the fridge`, `pull the cheese out of the fridge`
- push: `push the right fridge door the rest of the way open`, `push the fridge door the rest of the way open`, `push the left fridge door the rest of the way open`
- lift: `lift the cheese`, `lift the sausage`, `lift the sausage out of the fridge`, `lift the cheese out of the fridge`
- carry: `carry the cheese to the cutting board`, `carry the sausage to the cutting board`, `carry the cheese to the cutting board on the counter`, `carry the sausage over the cutting board`, `carry the sausage to the cutting board on the counter`
- lower / release: `release the sausage`, `release the cheese`, `release the cheese on the cutting board`, `release the sausage on the cutting board`, `lower the sausage to the cutting board`
- turn: `turn to the cutting board on the counter`
- retract: `retract the arm`, `retract the arm from the cutting board`, `back the base up slightly`, `retract the arm from the cheese`, `retract the arm from the sausage`
- navigate: `search for the cutting board on the counter`, `go to the cutting board on the counter`, `search for the fridge`, `go back to the fridge`, `go to the fridge`
