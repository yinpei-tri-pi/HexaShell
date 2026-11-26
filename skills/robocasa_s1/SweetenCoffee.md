Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach for the sugar cube` | System1 | the open hand is just over the sugar cube on the saucer, not touching or pushing it |
| 2 | `grasp the sugar cube` | System1 | the fingers are closed on the sugar cube (`state().holding`, the wrist picture) |
| 3 | `lift the sugar cube` | System1 | the sugar cube is up off the saucer, still in the fingers |
| 4 | `carry the sugar cube to the mug` | System1 | the sugar cube is still held, over the coffee mug - not yet in place: the next step puts it there |
| 5 | `lower the sugar cube into the mug` | System1 | the sugar cube is just above the coffee, inside the mug's rim, still in the fingers |
| 6 | `release the sugar cube` | System1 | the fingers are open and the cube is in the coffee (the wrist picture), not on the rim or the counter |
| 7 | `retract the arm from the mug` | System1 | the hand is clear of the mug, nothing came with it |
| 8 | `search for the milk in the fridge` | System1, check closely | the fridge is in view: a door standing open, shelves inside - not a closed tall cabinet |
| 9 | `go to the milk in the fridge` | System1, check closely | the base stands square in front of the open fridge, the milk on a shelf within reach ahead - not at a closed cabinet or a wall |
| 10 | `reach for the milk` | System1 | the open hand is just at the milk, not touching or pushing it |
| 11 | `grasp the milk` | System1 | the fingers are closed around the milk (`state().holding`, the wrist picture) |
| 12 | `lift the milk out of the fridge` | System1 | the milk is off the shelf and out of the fridge, still in the fingers |
| 13 | `go to the mug on the counter` | System1, check closely | the base is back at the coffee counter with the mug within reach ahead; the milk still held, the gap unchanged |
| 14 | `carry the milk to the counter next to the mug` | System1 | the milk is still held, over bare counter right beside the mug - not yet in place: the next step puts it there |
| 15 | `lower the milk next to the mug` | System1 | the milk stands upright on the counter right beside the mug, still in the fingers |
| 16 | `release the milk next to the mug` | System1 | the fingers are open and the milk stays standing beside the mug |
| 17 | `retract the arm from the milk` | System1 | the hand is well away from the milk and the mug, nothing came with it |

If a step goes wrong:

- `reach for the sugar cube` stopped partway: `continue to reach for the sugar cube`
- `grasp the sugar cube` missed or slipped: open the fingers, then `grasp the sugar cube again`; missed again: grasp it yourself
- `carry the sugar cube to the mug` stopped partway: `continue to carry the sugar cube to the mug`
- `lower the sugar cube into the mug` stopped partway: `continue to lower the sugar cube into the mug`
- `release the sugar cube` left the cube on the rim or the counter: pick it up again and put it in over the middle of the mug
- `search for the milk in the fridge` showed no open fridge: turn and look yourself, then `go to the milk in the fridge`
- `go to the milk in the fridge` drove to a closed cabinet or stopped far off: drive there yourself, a turn named `go to the milk in the fridge`; never open another door, the fridge is already open
- `lift the milk out of the fridge` stopped partway: `continue to lift the milk out of the fridge`
- `go to the mug on the counter` went elsewhere or stopped partway: drive back yourself along the way you came, a turn named `go to the mug on the counter`
- `lower the milk next to the mug` stopped with the milk still in the air: `continue to lower the milk next to the mug`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the sugar cube, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach for the sugar cube", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach for the sugar cube`, `reach for the milk`, `reach to the sugar cube`, `reach to the milk`, `reach toward the sugar cube`
- grasp: `grasp the sugar cube`, `grasp the milk`, `grasp the milk carton`
- pull: `pull the milk out of the fridge`
- lift: `lift the milk out of the fridge`, `lift the milk`, `lift the sugar cube`, `lift the milk off the shelf`, `lift the milk from the fridge`
- carry: `carry the milk to the counter next to the mug`, `carry the milk to the counter next to the coffee mug`, `carry the sugar cube to the mug`, `carry the sugar cube to the coffee mug`, `carry the milk next to the mug`
- lower / release: `drop the sugar cube into the mug`, `release the milk next to the mug`, `place the milk next to the mug`, `drop the sugar cube into the coffee mug`, `release the milk next to the coffee mug`
- retract: `retract the arm`, `retract the arm from the milk`, `retract the arm from the mug`, `retract the arm from the coffee mug`, `retract the arm with the milk`
- navigate: `search for the milk in the fridge`, `go to the milk in the fridge`, `search for the mug on the counter`, `go to the mug on the counter`, `search for the coffee mug on the counter`
