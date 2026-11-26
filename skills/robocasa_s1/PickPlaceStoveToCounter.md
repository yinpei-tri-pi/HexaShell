Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the mushroom` | System1 | the open hand is just above the mushroom in the pan, the fingers either side of it, not touching or pushing it |
| 2 | `grasp the mushroom` | System1 | the fingers are closed around the mushroom (`state().holding`, the wrist picture) |
| 3 | `lift the mushroom out of the pan` | System1 | the mushroom is clear of the pan, still in the fingers |
| 4 | `carry the mushroom to the bowl` | System1 | the mushroom is still held, above the middle of the bowl (or the plate) the task names - not yet down |
| 5 | `lower the mushroom into the bowl` | System1 | the mushroom is down inside the bowl near its middle, not on the rim (on a plate: on it, near its middle); System1 sometimes opens as it lowers: look where it went |
| 6 | `release the mushroom` | System1 | the fingers are open and the mushroom stayed near the middle of the bowl |
| 7 | `retract the arm from the bowl` | System1 | the hand is well away from the mushroom, nothing came with it |

If a step goes wrong:

- `reach to the mushroom` stopped partway: `continue to reach to the mushroom`
- `grasp the mushroom` missed or slipped: open the fingers, then `grasp the mushroom again`
- `lift the mushroom out of the pan` stopped partway: `continue to lift the mushroom out of the pan`
- `carry the mushroom to the bowl` stopped partway: `continue to carry the mushroom to the bowl`
- `lower the mushroom into the bowl` stopped partway: `continue to lower the mushroom into the bowl`
- the mushroom landed on the rim or beside the bowl: grasp it again and set it near the middle, by hand
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the mushroom, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the mushroom", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach toward the egg`, `reach for the steak in the pan`, `reach toward the mango`, `reach toward the chicken drumstick`, `reach toward the egg in the pan`
- grasp: `grasp the mango`, `grasp the egg`, `grasp the steak`, `grasp the squash`, `grasp the marshmallow`
- lift: `lift the broccoli`, `lift the chicken drumstick`, `lift the lemon out of the pan`, `lift the lime`, `lift the potato out of the pan`
- carry: `carry the chicken drumstick to the bowl`, `carry the potato to the plate`, `carry the mushroom to the bowl`, `carry the mango to the plate`, `carry the broccoli to the plate`
- lower / release: `lower the onion into the bowl`, `release the potato into the bowl`, `lower the apple into the red bowl`, `release the apple in the red bowl`, `release the onion into the bowl`
- retract: `retract the arm`, `retract the arm from the bowl`, `retract the arm from the plate`, `retract the arm away from the plate`, `retract the arm from the plate on the counter`
- navigate: `go to the plate on the counter`, `search for the plate on the counter`, `search for the bowl on the counter`, `go to the bowl on the counter`
