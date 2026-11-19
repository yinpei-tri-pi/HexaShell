Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach for the mushroom on the plate` | System1 | the open hand is just at the mushroom, not touching or pushing it |
| 2 | `grasp the mushroom` | System1 | the fingers are closed around the mushroom (`state().holding`, the wrist picture) |
| 3 | `lift the mushroom` | System1 | the mushroom is clear of what it stood on, still in the fingers |
| 4 | `carry the mushroom to the pan` | System1 | the mushroom is still held and near the pan - not yet in place: the next step puts it there |
| 5 | `lower the mushroom into the pan` | System1 | the mushroom is down inside the pan, still in the fingers |
| 6 | `release the mushroom` | System1 | the fingers are open and the mushroom stayed where it was set |
| 7 | `retract the arm from the pan` | System1 | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach for the mushroom on the plate` stopped partway: `continue to reach for the mushroom on the plate`
- `grasp the mushroom` missed or slipped: open the fingers, then `grasp the mushroom again`
- `lift the mushroom` stopped partway: `continue to lift the mushroom`
- `carry the mushroom to the pan` stopped partway: `continue to carry the mushroom to the pan`
- `lower the mushroom into the pan` stopped partway: `continue to lower the mushroom into the pan`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the mushroom on the plate, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach for the mushroom on the plate", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach toward the corn`, `reach for the fish`, `reach toward the squash`, `reach for the carrot`, `reach towards the eggplant`
- grasp: `grasp the broccoli`, `grasp the hotdog bun`, `grasp the squash`, `grasp the kebab skewer`, `grasp the carrot`
- lift: `lift the garlic off the plate`, `lift the fish off the plate`, `lift the mango`, `lift the kebab skewer`, `lift the cheese`
- carry: `carry the squash to the pan`, `carry the broccoli to the pan on the left`, `carry the garlic to the pan`, `carry the mushroom to the pan`, `carry the fish to the pan on the left`
- lower / release: `release the onion into the pan`, `lower the onion into the pan`, `lower the bell pepper into the pan`, `lower the chicken drumstick into the pan`, `lower the hotdog bun into the pan`
- retract: `retract the arm`, `retract the arm from the pan`, `retract the arm from the pan on the stove`, `retract the arm from the pan on the left`
- navigate: `search for the mango on the plate`
