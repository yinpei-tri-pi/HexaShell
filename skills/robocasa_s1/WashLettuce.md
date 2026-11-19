Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. est_len: three choices for
`robot.s1(est_len=...)` (see section 7).

| # | step | who | est_len choices | check after it |
|---|---|---|---|---|
| 1 | `reach to the sink faucet handle` | System1 once, then you | 150 / 200 / 250 | the hand is at the sink faucet handle, the one the task names - not a neighbouring one |
| 2 | `turn on the sink faucet handle` | System1 once, then you | 50 / 75 / 100 | the one the task names changed: the pointer turned, the light or display changed, or water runs |
| 3 | `retract the arm from the faucet` | System1 | 50 / 75 / 100 | the hand is clear of the fixture, nothing came with it |
| 4 | `reach to the colander` | System1 | 100 / 125 / 175 | the open hand is just at the colander, not touching or pushing it |
| 5 | `grasp the colander` | System1 | 50 / 75 / 100 | the fingers are closed around the colander (`state().holding`, the wrist picture) |
| 6 | `lift the colander` | System1 | 50 / 75 / 100 | the colander is clear of what it stood on, still in the fingers |
| 7 | `carry the colander to the sink` | System1 | 75 / 100 / 125 | the colander is still held and near the sink - not yet in place: the next step puts it there |
| 8 | `hold the colander under the running water` | you |  | what you wait for happened (look between `robot.wait(n)` calls of 50-100 steps) |

If a step goes wrong:

- `reach to the sink faucet handle` went to the wrong one or did not take: do it yourself, no retry with System1
- `turn on the sink faucet handle` went to the wrong one or did not take: do it yourself, no retry with System1
- `reach to the colander` stopped partway: `continue to reach to the colander`
- `grasp the colander` missed or slipped: open the fingers, then `grasp the colander again`
- `lift the colander` stopped partway: `continue to lift the colander`
- `carry the colander to the sink` stopped partway: `continue to carry the colander to the sink`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the sink faucet handle, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach to the sink faucet handle", "code": "print(robot.s1(est_len=200))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len choices):

- reach: `reach to the sink faucet handle` (150 / 200 / 250), `reach to the colander` (100 / 125 / 175), `reach for the sink faucet handle` (175 / 200 / 250), `reach for the colander` (50 / 75 / 125), `reach for the colander on the counter` (150 / 175 / 250)
- grasp: `grasp the colander` (50 / 75 / 100), `grasp the sink faucet handle` (50 / 75 / 100), `grasp the lettuce` (50 / 75), `grasp the faucet handle` (50 / 75 / 100)
- pull: `pull the sink faucet handle` (50 / 75 / 125)
- lift: `lift the colander` (50 / 75 / 100), `lift the colander to carry it to the running water in the sink` (50 / 75 / 100)
- carry: `carry the colander to the sink` (75 / 100 / 125), `carry the colander to the running water in the sink` (50 / 75 / 175), `carry the colander under the running water in the sink` (125 / 150 / 200), `carry the colander under the running water` (100 / 150 / 250), `carry the colander to the running water` (125 / 175)
- lower / release: `release the sink faucet handle` (50 / 75), `lower the colander under the running water in the sink` (50 / 75 / 100), `lower the colander under the running water` (50 / 75 / 125), `lower the colander into the sink under the running water` (50 / 75 / 150), `lower the colander into the sink` (50 / 75 / 125)
- turn: `turn on the sink faucet handle` (50 / 75 / 100), `turn on the faucet handle` (50 / 75 / 100), `turn on the sink faucet` (50 / 75 / 125)
- retract: `retract the arm from the faucet` (50 / 75 / 100), `retract from the sink faucet handle` (50 / 75 / 100), `retract from the sink faucet` (50 / 100 / 150), `retract the arm from the sink faucet` (50 / 75 / 100), `retract from the faucet` (50 / 100 / 150)
