Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the microwave door handle` | System1 | the open hand is just at the microwave door handle, not touching or pushing it |
| 2 | `grasp the microwave door handle` | System1 | the fingers are closed around the microwave door handle (`state().holding`; `closed fully` is a miss) |
| 3 | `pull the microwave door open` | System1 | the microwave door is open wide and stays there, the potato reachable through the opening |
| 4 | `reach to the potato in the microwave` | System1 | the open hand is just at the potato on its plate, not touching or pushing it |
| 5 | `grasp the potato` | System1 | the fingers are closed around the potato, not the plate (`state().holding`, the wrist picture) |
| 6 | `lift the potato out of the microwave` | System1 | the potato is off the plate and out past the microwave's front, still in the fingers |
| 7 | `search for the cutting board on the counter` | System1 | the cutting board is in view of the cameras |
| 8 | `go to the cutting board on the counter` | System1 | the base faces the cutting board, its middle within easy reach; the potato still held; the open door not touched on the way |
| 9 | `carry the potato to the cutting board` | System1 | the potato is still held above the cutting board - not yet on it: the next step puts it there |
| 10 | `lower the potato onto the cutting board` | System1, often needs one `continue to` | the potato is down on the board just beside its centre, still in the fingers |
| 11 | `release the potato on the cutting board` | System1 | the fingers are open and the potato lies on the board |
| 12 | `retract the arm from the cutting board` | System1 | the hand is clear and the potato stayed on the board - it did not rise with the fingers |
| 13 | `reach to the cheese` | System1 | the open hand is just at the cheese, not touching or pushing it |
| 14 | `grasp the cheese` | System1 | the fingers are closed around the cheese (`state().holding`, the wrist picture) |
| 15 | `lift the cheese` | System1 | the cheese is clear of the counter, still in the fingers |
| 16 | `carry the cheese to the cutting board` | System1 | the cheese is held above a free spot of the board next to the potato - not yet on it |
| 17 | `lower the cheese onto the cutting board` | System1 | the cheese is down on the board near its middle, still in the fingers, not on the potato |
| 18 | `release the cheese on the cutting board` | System1 | the fingers are open and the cheese lies on the board |
| 19 | `retract the arm from the cutting board` | System1 | the hand is clear, the potato and the cheese stayed on the board |
| 20 | `reach to the condiment bottle` | System1 | the open hand is just at the condiment (bottle, jar or shaker), not touching or pushing it |
| 21 | `grasp the condiment bottle` | System1 | the fingers are closed around the condiment (`state().holding`, the wrist picture) |
| 22 | `lift the condiment bottle` | System1 | the condiment is clear of the counter, upright, still in the fingers |
| 23 | `carry the condiment bottle to the cutting board` | System1, check closely | the condiment is held above a free spot of the board next to the others - not over the bare counter past its edge |
| 24 | `lower the condiment bottle onto the cutting board` | System1 | the condiment stands on the board itself near its middle, still in the fingers |
| 25 | `release the condiment bottle on the cutting board` | System1 | the fingers are open and the condiment stands on the board |
| 26 | `retract the arm from the cutting board` | System1 | the hand is well away from all three, and all three rest on the board |

If a step goes wrong:

- `reach to the microwave door handle` stopped partway: `continue to reach to the microwave door handle`
- `grasp the microwave door handle` missed or slipped: open the fingers, then `grasp the microwave door handle again`
- `pull the microwave door open` stopped partway: `continue to pull the microwave door open`
- `lift the potato out of the microwave` left it inside the microwave: `pull the potato out of the microwave`
- `search for the cutting board on the counter` stopped partway: `continue to search for the cutting board on the counter`
- `go to the cutting board on the counter` stopped partway: `continue to go to the cutting board on the counter`; the potato caught on the open door: back the base away from the door yourself
- `carry the potato to the cutting board` stopped partway: `continue to carry the potato to the cutting board`
- `lower the potato onto the cutting board` stopped partway: `continue to lower the potato onto the cutting board`, then lower it yourself
- the potato rose with the open fingers after the release: set it back on the board and free it yourself
- `carry the condiment bottle to the cutting board` stopped beside the board: `carry the condiment bottle to the cutting board again`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the microwave door handle, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the microwave door handle", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the microwave door handle`, `reach to the cheese`, `reach to the potato`, `reach for the cheese`, `reach to the potato inside the microwave`
- grasp: `grasp the potato`, `grasp the cheese`, `grasp the microwave door handle`, `grasp the condiment bottle`, `grasp the condiment`
- pull: `pull the microwave door open`, `pull the potato out of the microwave`
- push: `push the microwave door the rest of the way open`
- lift: `lift the cheese`, `lift the potato out of the microwave`, `lift the potato`, `lift the condiment bottle`, `lift the syrup bottle`
- carry: `carry the potato to the cutting board`, `carry the cheese to the cutting board`, `carry the condiment to the cutting board`, `carry the mustard to the cutting board`, `carry the condiment bottle to the cutting board`
- lower / release: `release the potato on the cutting board`, `release the cheese on the cutting board`, `release the potato`, `release the potato onto the cutting board`, `release the cheese onto the cutting board`
- retract: `retract the arm`, `retract the arm from the cutting board`, `retract the arm from the potato`, `retract the arm from the cheese`, `retract the arm from the condiment`
- navigate: `go to the cutting board on the counter`, `search for the cutting board on the counter`, `search for the cutting board on the kitchen island`, `go to the cutting board on the kitchen island`, `move the base slightly forward`
