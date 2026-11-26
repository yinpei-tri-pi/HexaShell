Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the baguette` | System1 | the open hand is just at the baguette on the rack, not touching or pushing it |
| 2 | `grasp the baguette` | System1, check closely | the fingers are closed around the baguette with a width near its size (`state().holding`, the wrist picture) - a narrow width is a pinch on its edge, which falls out in the lift |
| 3 | `lift the baguette out of the toaster oven` | System1 | the baguette is off the rack and out of the oven, still in the fingers |
| 4 | `carry the baguette to the plate on the counter` | System1 | the baguette is held above the plate - not yet down |
| 5 | `lower the baguette onto the plate on the counter` | System1 | the baguette is down on the plate's middle, inside its rim, still in the fingers |
| 6 | `release the baguette` | System1 | the fingers are open and the baguette rests on the plate |
| 7 | `retract the arm from the plate` | System1 | the hand is well away from the plate, nothing came with it; the task usually ends here |

If a step goes wrong:

- `reach to the baguette` stopped partway: `continue to reach to the baguette`
- `grasp the baguette` closed on nothing: open the fingers, then `grasp the baguette again`
- `grasp the baguette` closed on a narrow edge: do not lift; open, grasp it yourself at its measured middle (the notes), then give System1 the lift
- `lift the baguette out of the toaster oven` stopped partway: `continue to lift the baguette out of the toaster oven`
- `carry the baguette to the plate on the counter` stopped partway: `continue to carry the baguette to the plate on the counter`
- `lower the baguette onto the plate on the counter` stopped partway: `continue to lower the baguette onto the plate on the counter`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the baguette, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the baguette", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach toward the bread`, `reach toward the hotdog bun`, `reach towards the hotdog bun`, `reach towards the bread`, `reach toward the baguette`
- grasp: `grasp the bread`, `grasp the hotdog bun`, `grasp the baguette`, `grasp the bread on the rack`, `close the gripper on the hotdog bun`
- pull: `pull the toaster oven rack out`, `pull the baguette out of the toaster oven`, `pull the rack outward`
- lift: `lift the bread out of the toaster oven`
- carry: `carry the bread to the plate on the counter`, `carry the hotdog bun to the plate on the counter`, `carry the baguette to the plate on the counter`, `carry the bread out of the toaster oven to the plate on the counter`, `carry the bread out of the toaster oven`
- lower / release: `release the bread onto the plate`, `release the bread onto the plate on the counter`, `lower the bread to the plate on the counter`, `release the bread on the plate on the counter`, `release the toaster oven rack`
- retract: `retract the arm`, `retract the arm from the plate`, `retract the arm from the plate on the counter`, `retract the arm away from the plate`, `retract the arm away from the plate on the counter`
