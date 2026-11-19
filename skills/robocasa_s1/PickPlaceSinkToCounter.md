Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach for the eggplant in the sink` | System1 | the open hand is just at the eggplant, not touching or pushing it |
| 2 | `grasp the eggplant` | you | the fingers are closed around the eggplant (`state().holding`, the wrist picture) |
| 3 | `lift the eggplant out of the sink` | System1 | the eggplant is clear of what it stood on, still in the fingers |
| 4 | `carry the eggplant to the plate on the counter` | System1 | the eggplant is still held and near the plate on the counter - not yet in place: the next step puts it there |
| 5 | `lower the eggplant onto the plate` | System1 | the eggplant is down on the plate, still in the fingers |
| 6 | `release the eggplant` | System1 | the fingers are open and the eggplant stayed where it was set |
| 7 | `retract the arm from the plate` | System1 | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach for the eggplant in the sink` stopped partway: `continue to reach for the eggplant in the sink`
- `lift the eggplant out of the sink` stopped partway: `continue to lift the eggplant out of the sink`
- `carry the eggplant to the plate on the counter` stopped partway: `continue to carry the eggplant to the plate on the counter`
- `lower the eggplant onto the plate` stopped partway: `continue to lower the eggplant onto the plate`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the eggplant in the sink, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach for the eggplant in the sink", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach towards the lime in the sink`, `reach to the orange`, `reach toward the eggplant`, `reach for the milk in the sink`, `reach for the cream cheese stick`
- grasp: `grasp the lime`, `grasp the eggplant`, `grasp the lemon wedge`, `grasp the bell pepper`, `grasp the avocado`
- lift: `lift the milk out of the sink`, `lift the potato out of the sink`, `lift the kiwi out of the sink`, `lift the onion out of the sink`, `lift the tangerine out of the sink`
- carry: `carry the peach to the plate on the counter`, `carry the lemon to the plate on the counter`, `carry the lime to the plate on the counter`, `carry the orange to the plate on the counter`, `carry the onion to the plate on the counter`
- lower / release: `lower the squash onto the plate on the counter`, `lower the orange onto the plate on the counter`, `release the onion onto the plate`, `lower the bell pepper to the plate on the counter`, `release the kiwi onto the plate on the counter`
- retract: `retract the arm from the plate`, `retract the arm`, `retract the arm from the plate on the counter`, `retract the arm away from the plate on the counter`, `retract the arm away from the plate`
