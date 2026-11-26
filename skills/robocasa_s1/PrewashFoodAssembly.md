Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the peach in the cabinet` | System1 | the open hand is just at the peach, not at the other thing on the shelf, not pushing it |
| 2 | `grasp the peach` | System1 | the fingers are closed around the peach (`state().holding`, the wrist picture) |
| 3 | `lift the peach` | System1 | the peach is out of the cabinet, clear of the shelf, still in the fingers |
| 4 | `carry the peach to the bowl` | System1 | the peach is still held and over the bowl's middle - not yet in place: the next step puts it there |
| 5 | `lower the peach into the bowl` | System1 | the peach is down inside the bowl, still in the fingers |
| 6 | `release the peach` | System1 | the fingers are open and the peach rests inside the bowl |
| 7 | `retract the arm from the bowl` | System1 | the hand is clear of the bowl, the peach stayed in it |
| 8 | `reach to the rim of the bowl` | System1 | one finger inside the rim and one outside it, on the side away from the peach (it may already close: then go on to the lift) |
| 9 | `grasp the bowl` | System1 | the fingers are closed on the bowl's wall (`state().holding`), the peach still inside |
| 10 | `lift the bowl off the counter` | System1 | the bowl is clear of the counter, level, the peach still inside |
| 11 | `go to the sink` | System1 | the sink is ahead of the base and close, the bowl still held level with the peach in it |
| 12 | `carry the bowl into the sink` | System1 | the bowl is still held and over the larger open basin, not over a basket or the rim - not yet in place: the next step puts it there |
| 13 | `lower the bowl into the sink` | System1 | the bowl is down inside the basin, below its rim, still in the fingers |
| 14 | `release the bowl in the sink` | System1 | the fingers are open and the bowl rests level wholly inside the basin, the peach still in it |
| 15 | `retract the arm from the bowl` | System1 | the hand is clear of the bowl, nothing came with it |
| 16 | `reach to the sink faucet handle` | System1 once, then you | the thin lever stick right of the spout is between the open fingers - not the spout, not closed beside the stick |
| 17 | `turn on the sink faucet handle` | System1 once, then you | water runs: a blue stream under the spout |

If a step goes wrong:

- `reach to the peach in the cabinet` stopped partway: `continue to reach to the peach in the cabinet`
- `grasp the peach` missed or slipped: open the fingers, then `grasp the peach again`
- `carry the peach to the bowl` stopped partway: `continue to carry the peach to the bowl`
- `lower the peach into the bowl` stopped partway: `continue to lower the peach into the bowl`
- `grasp the bowl` closed on nothing or on the peach: open the fingers, then `reach to the rim of the bowl` again
- `lift the bowl off the counter` stopped partway: `continue to lift the bowl off the counter`
- `go to the sink` ended with the sink out of view: `search for the sink`, then `go to the sink`; it ended far from the lever: `reposition the base to the sink faucet` yourself before the reach
- `carry the bowl into the sink` stopped partway: `continue to carry the bowl into the sink`
- `reach to the sink faucet handle` went to the wrong place or closed beside the stick: do it yourself, no retry with System1
- `turn on the sink faucet handle` gave no stream: do it yourself, no retry with System1
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the peach in the cabinet, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the peach in the cabinet", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the sink faucet handle`, `reach for the sink faucet handle`, `reach for the bowl`, `reach to the bowl`, `reach toward the sink faucet handle`
- grasp: `grasp the bowl`, `grasp the sink faucet handle`, `grasp the lemon`, `grasp the carrot`, `grasp the peach`
- lift: `lift the bowl`, `lift the bowl off the counter`, `lift the cucumber`, `lift the tangerine`, `lift the peach`
- carry: `carry the bowl to the sink`, `carry the bowl into the sink`, `carry the bowl over the sink`, `carry the corn to the bowl`, `carry the carrot to the bowl on the counter`
- lower / release: `release the bowl in the sink`, `release the bowl`, `lower the bowl into the sink`, `release the corn into the bowl`, `lower the tomato over the bowl`
- turn: `turn on the sink faucet handle`
- retract: `retract the arm from the bowl`, `retract the arm`, `retract the arm from the sink`, `retract the arm from the bowl in the sink`, `retract the arm from the bowl on the counter`
- navigate: `go to the sink`, `search for the sink`, `go to the bowl on the counter`, `search for a bowl on the counter`, `search for the bowl on the counter`
