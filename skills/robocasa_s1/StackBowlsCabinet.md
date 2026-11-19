Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach for the smaller bowl` | System1 | the open hand is just at the smaller bowl, not touching or pushing it |
| 2 | `grasp the smaller bowl` | System1 | the fingers are closed around the smaller bowl (`state().holding`, the wrist picture) |
| 3 | `lift the smaller bowl` | System1 | the smaller bowl is clear of what it stood on, still in the fingers |
| 4 | `carry the smaller bowl to the larger bowl` | System1 | the smaller bowl is still held and near the larger bowl - not yet in place: the next step puts it there |
| 5 | `lower the smaller bowl into the larger bowl` | System1 | the smaller bowl is down inside the larger bowl, still in the fingers |
| 6 | `release the smaller bowl` | System1 | the fingers are open and the smaller bowl stayed where it was set |
| 7 | `reach for the larger bowl` | System1 | the open hand is just at the larger bowl, not touching or pushing it |
| 8 | `grasp the larger bowl` | System1 | the fingers are closed around the larger bowl (`state().holding`, the wrist picture) |
| 9 | `lift the stacked bowls` | System1 | the stacked bowls is clear of what it stood on, still in the fingers |
| 10 | `carry the stacked bowls to the open cabinet` | System1 | the stacked bowls is still held and near the open cabinet - not yet in place: the next step puts it there |
| 11 | `lower the stacked bowls into the cabinet` | System1 | the stacked bowls is down inside the cabinet, still in the fingers |
| 12 | `release the stacked bowls` | System1 | the fingers are open and the stacked bowls stayed where it was set |
| 13 | `retract the arm from the cabinet` | System1, check closely | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach for the smaller bowl` stopped partway: `continue to reach for the smaller bowl`
- `grasp the smaller bowl` missed or slipped: open the fingers, then `grasp the smaller bowl again`
- `lift the smaller bowl` stopped partway: `continue to lift the smaller bowl`
- `carry the smaller bowl to the larger bowl` stopped partway: `continue to carry the smaller bowl to the larger bowl`
- `lower the smaller bowl into the larger bowl` stopped partway: `continue to lower the smaller bowl into the larger bowl`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the smaller bowl, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach for the smaller bowl", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach for the smaller bowl`, `reach for the larger bowl`, `reach to the smaller bowl`, `reach for the smaller bowl on the left`, `reach toward the smaller bowl`
- grasp: `grasp the smaller bowl`, `grasp the larger bowl`, `grasp the larger red bowl`, `grasp the smaller brown bowl`, `grasp the smaller white bowl`
- lift: `lift the stacked bowls`, `lift the smaller bowl`, `lift the larger bowl`, `lift the larger red bowl`, `lift the stacked bowls clear of the counter`
- carry: `carry the stacked bowls into the open cabinet`, `carry the smaller bowl to the larger bowl`, `carry the stacked bowls to the open cabinet`, `carry the smaller bowl to the larger bowl in the cabinet`, `carry the smaller bowl to the open cabinet`
- lower / release: `release the smaller bowl onto the larger bowl`, `release the stacked bowls in the open cabinet`, `release the larger bowl in the cabinet`, `place the stacked bowls in the open cabinet`, `release the stacked bowls in the cabinet`
- retract: `retract the arm from the cabinet`, `retract the arm`, `retract the arm from the open cabinet`, `retract the arm from the bowls`, `retract the arm from the stacked bowls`
- navigate: `go to the open cabinet`, `search for the open cabinet`, `search for the bowls on the counter`, `go to the bowls on the counter`, `go to the other bowl on the counter`
