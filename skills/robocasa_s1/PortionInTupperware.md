Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach for the hot dog on the left` | System1, check closely | the open hand is over the hot dog - a cooked food, not the neighbouring item |
| 2 | `grasp the hot dog on the left` | System1 | the fingers are closed across the body of the hot dog (`state().holding`, the wrist picture), not a pinch at its top |
| 3 | `lift the hot dog` | System1 | the hot dog is clear of the plate, still in the fingers |
| 4 | `carry the hot dog to the left tupperware container` | System1, often needs one `continue to` | the hot dog is held over the floor of the left tupperware container, clear of its walls - not over its near rim |
| 5 | `lower the hot dog into the left tupperware container` | System1 | the hot dog is down inside the left tupperware container, still in the fingers (or let go inside) |
| 6 | `release the hot dog into the left tupperware container` | System1 | the fingers are open and the hot dog rests inside the left tupperware container |
| 7 | `reach to the tomato` | System1, check closely | the open hand is over the tomato - a vegetable, not the neighbouring item |
| 8 | `grasp the tomato` | System1 | the fingers are closed across the body of the tomato (`state().holding`, the wrist picture), not a pinch at its top |
| 9 | `lift the tomato` | System1 | the tomato is clear of the plate, still in the fingers |
| 10 | `carry the tomato to the left tupperware container` | System1, often needs one `continue to` | the tomato is held over the floor of the left tupperware container, clear of its walls - not over its near rim |
| 11 | `lower the tomato into the left tupperware container` | System1 | the tomato is down inside the left tupperware container, beside the hot dog, not on it, still in the fingers (or let go inside) |
| 12 | `release the tomato into the left tupperware container` | System1 | the fingers are open and the tomato rests inside the left tupperware container |
| 13 | `retract the arm from the left tupperware container` | System1 | the hand is clear of the left tupperware container, nothing came with it; it holds one cooked food and one vegetable |
| 14 | `reach for the hot dog on the right` | System1, check closely | the open hand is over the hot dog - a cooked food, not the neighbouring item |
| 15 | `grasp the hot dog on the right` | System1 | the fingers are closed across the body of the hot dog (`state().holding`, the wrist picture), not a pinch at its top |
| 16 | `lift the second hot dog` | System1 | the hot dog is clear of the plate, still in the fingers |
| 17 | `carry the hot dog to the right tupperware container` | System1, often needs one `continue to` | the hot dog is held over the floor of the right tupperware container, clear of its walls - not over its near rim |
| 18 | `lower the hot dog into the right tupperware container` | System1 | the hot dog is down inside the right tupperware container, still in the fingers (or let go inside) |
| 19 | `release the hot dog into the right tupperware container` | System1 | the fingers are open and the hot dog rests inside the right tupperware container |
| 20 | `reach to the carrot` | System1, check closely | the open hand is over the carrot - a vegetable, not the neighbouring item |
| 21 | `grasp the carrot` | System1 | the fingers are closed across the body of the carrot (`state().holding`, the wrist picture), not a pinch at its top |
| 22 | `lift the carrot` | System1 | the carrot is clear of the plate, still in the fingers |
| 23 | `carry the carrot to the right tupperware container` | System1, often needs one `continue to` | the carrot is held over the floor of the right tupperware container, clear of its walls - not over its near rim |
| 24 | `lower the carrot into the right tupperware container` | System1 | the carrot is down inside the right tupperware container, beside the hot dog, not on it, still in the fingers (or let go inside) |
| 25 | `release the carrot into the right tupperware container` | System1 | the fingers are open and the carrot rests inside the right tupperware container |
| 26 | `retract the arm from the right tupperware container` | System1 | the hand is well away from all four items; the episode ends here when each container holds one cooked food and one vegetable |

If a step goes wrong:

- `reach for the hot dog on the left` went to the neighbouring item: if it is the other cooked food, take it instead; else move the open hand yourself over the right one (a short `goto`), then give System1 the grasp
- `grasp the hot dog on the left` missed or closed to a thin pinch at its top: open the fingers, then `grasp the hot dog on the left again`
- `lift the hot dog` stopped partway: `continue to lift the hot dog`
- `carry the hot dog to the left tupperware container` stopped over the near rim: `continue to carry the hot dog to the left tupperware container`; still short with the arm stretched: drive the base a little toward the container yourself, the item held, then give System1 the lower
- `lower the hot dog into the left tupperware container` stopped above the rim: `continue to lower the hot dog into the left tupperware container`
- an item fell outside a container: pick it up yourself from where it lies, then give System1 the next step
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the hot dog on the left, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach for the hot dog on the left", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach toward the hot dog on the left`, `reach for the hot dog on the left`, `reach for the hot dog on the right`, `reach toward the hot dog on the right`, `reach to the hot dog on the left`
- grasp: `grasp the hot dog on the left`, `grasp the hot dog`, `grasp the hot dog on the right`, `grasp the second hot dog`, `grasp the first hot dog`
- lift: `lift the hot dog`, `lift the second hot dog`, `lift the tomato`, `lift the sweet potato`, `lift the garlic`
- carry: `carry the hot dog to the right tupperware container`, `carry the hot dog to the left tupperware container`, `carry the hot dog to the left tupperware`, `carry the avocado to the right tupperware container`, `carry the second hot dog to the right tupperware container`
- lower / release: `release the hot dog into the right tupperware container`, `release the hot dog into the left tupperware container`, `release the hot dog into the right tupperware`, `release the hot dog into the left tupperware`, `release the sweet potato into the left tupperware container`
- retract: `retract the arm`, `retract the arm from the right tupperware container`, `retract the arm from the left tupperware container`, `retract the arm from the right tupperware`, `retract the arm from the left tupperware`
- navigate: `move the base forward`, `go to the right tupperware container on the counter`, `go to the tupperware container on the table`, `search for a tupperware container on the table`, `search for the large plate on the table`
