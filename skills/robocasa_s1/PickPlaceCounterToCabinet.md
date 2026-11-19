Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach for the milk` | System1 | the open hand is just at the milk, not touching or pushing it |
| 2 | `grasp the milk` | System1 | the fingers are closed around the milk (`state().holding`, the wrist picture) |
| 3 | `lift the milk` | System1 | the milk is clear of what it stood on, still in the fingers |
| 4 | `carry the milk to the cabinet` | System1 | the milk is still held and near the cabinet - not yet in place: the next step puts it there |
| 5 | `lower the milk into the cabinet` | System1 | the milk is down inside the cabinet, still in the fingers |
| 6 | `release the milk` | System1 | the fingers are open and the milk stayed where it was set |
| 7 | `retract the arm from the cabinet` | System1 | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach for the milk` stopped partway: `continue to reach for the milk`
- `grasp the milk` missed or slipped: open the fingers, then `grasp the milk again`
- `lift the milk` stopped partway: `continue to lift the milk`
- `carry the milk to the cabinet` stopped partway: `continue to carry the milk to the cabinet`
- `lower the milk into the cabinet` stopped partway: `continue to lower the milk into the cabinet`
- `retract the arm from the cabinet` stopped partway: finish it yourself (System1 seldom finishes it from there)
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the milk, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach for the milk", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach toward the cookie dough ball`, `reach for the cream cheese stick`, `reach toward the avocado`, `reach for the cereal box`, `reach to the mayonnaise`
- grasp: `grasp the cream cheese stick`, `grasp the cookie dough ball`, `grasp the condiment bottle`, `grasp the garlic`, `grasp the tongs`
- lift: `lift the avocado`, `lift the fish`, `lift the tongs off the counter`, `lift the baguette`, `lift the pear`
- carry: `carry the tongs to the cabinet`, `carry the baguette to the cabinet`, `carry the pear to the cabinet`, `carry the juice bottle into the cabinet`, `carry the mayonnaise to the cabinet`
- lower / release: `release the pear in the cabinet`, `lower the can into the cabinet`, `lower the tongs onto the cabinet shelf`, `release the tongs in the cabinet`, `place the cookie dough ball in the cabinet`
- retract: `retract the arm from the cabinet`, `retract the arm`, `retract the arm from the cabinet shelf`
- navigate: `search for a cake on the counter`, `search for the potato on the counter`, `go to the potato on the counter`, `search for the cabinet`, `go to the cabinet`
