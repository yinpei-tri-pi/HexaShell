Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `go to the eggplant` | you | the eggplant is about straight ahead of the base, in easy reach (skip this step when it already is) |
| 2 | `reach to the eggplant` | System1 | the open hand is just at the eggplant, not touching or pushing it |
| 3 | `grasp the eggplant` | System1 | the fingers are closed around the eggplant (`state().holding`, the wrist picture) |
| 4 | `lift the eggplant` | System1 | the eggplant is clear of the counter, still in the fingers |
| 5 | `carry the eggplant to the sink` | System1 | the eggplant is held over the sink's basin - not over the rim or a drainboard |
| 6 | `lower the eggplant into the sink` | System1 | the eggplant is down inside the basin, still in the fingers (skip this step when the carry already took it there) |
| 7 | `release the eggplant` | System1 | the fingers are open and the eggplant lies in the basin |
| 8 | `retract the arm from the sink` | System1 | the hand is out of the sink and well away, nothing came with it; the task usually ends here |

If a step goes wrong:

- `reach to the eggplant` stopped partway: `continue to reach to the eggplant`
- `grasp the eggplant` missed or slipped: open the fingers, then `grasp the eggplant again`
- `lift the eggplant` stopped partway: `continue to lift the eggplant`
- `carry the eggplant to the sink` stopped partway: `continue to carry the eggplant to the sink`
- `lower the eggplant into the sink` stopped partway: `continue to lower the eggplant into the sink`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 2):

```json
{"thought": "<what the last step did>; next, reach to the eggplant, by System1: <why System1>", "judge": "subgoal_complete", "subgoal": "reach to the eggplant", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach toward the orange`, `reach to the wooden spoon`, `reach for the corn`, `reach toward the ladle`, `reach toward the corn`
- grasp: `grasp the carrot`, `grasp the ladle`, `grasp the corn`, `grasp the lemon`, `grasp the fish`
- carry: `carry the lemon to the sink`, `carry the dish brush to the sink`, `carry the sponge to the sink`, `carry the orange to the sink`, `carry the milk carton to the sink`
- lower / release: `lower the orange into the sink`, `lower the pear into the sink`, `lower the bar soap into the sink`, `lower the corn into the sink`, `lower the juice into the sink`
- retract: `retract the arm`, `retract the arm from the sink`, `retract the arm from the kettle`
