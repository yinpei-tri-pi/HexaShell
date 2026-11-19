Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the pan` | System1 | the open hand is just at the pan, not touching or pushing it |
| 2 | `grasp the pan` | System1 | the fingers are closed around the pan (`state().holding`, the wrist picture) |
| 3 | `carry the pan to the sink` | System1 | the pan is still held and near the sink - not yet in place: the next step puts it there |
| 4 | `lower the pan into the sink` | System1 | the pan is down inside the sink, still in the fingers |
| 5 | `release the pan` | System1 | the fingers are open and the pan stayed where it was set |
| 6 | `reach to the sponge` | System1 | the open hand is just at the sponge, not touching or pushing it |
| 7 | `grasp the sponge` | System1 | the fingers are closed around the sponge (`state().holding`, the wrist picture) |
| 8 | `carry the sponge to the sink` | System1, check closely | the sponge is still held and near the sink - not yet in place: the next step puts it there |
| 9 | `lower the sponge into the sink` | System1 | the sponge is down inside the sink, still in the fingers |
| 10 | `release the sponge` | System1 | the fingers are open and the sponge stayed where it was set |
| 11 | `reach for the sink faucet handle` | System1 once, then you | the hand is at the sink faucet handle, the one the task names - not a neighbouring one |
| 12 | `grasp the sink faucet handle` | System1 once, then you | the fingers are on the sink faucet handle, the one the task names |
| 13 | `turn on the sink faucet handle` | System1 once, then you | the one the task names changed: the pointer turned, the light or display changed, or water runs |

If a step goes wrong:

- `reach to the pan` stopped partway: `continue to reach to the pan`
- `grasp the pan` missed or slipped: open the fingers, then `grasp the pan again`
- `carry the pan to the sink` stopped partway: `continue to carry the pan to the sink`
- `lower the pan into the sink` stopped partway: `continue to lower the pan into the sink`
- `reach for the sink faucet handle` went to the wrong one or did not take: do it yourself, no retry with System1
- `grasp the sink faucet handle` went to the wrong one or did not take: do it yourself, no retry with System1
- `turn on the sink faucet handle` went to the wrong one or did not take: do it yourself, no retry with System1
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the pan, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the pan", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the sink faucet handle`, `reach for the pan`, `reach for the sponge`, `reach for the sink faucet handle`, `reach to the sponge`
- grasp: `grasp the sponge`, `grasp the pan`, `grasp the sink faucet handle`, `grasp the pan handle`
- push: `push the sink faucet handle to turn on the water`, `push the sink spout to swivel it`, `push the sink spout`
- lift: `lift the pan`, `lift the sponge`
- carry: `carry the pan to the sink`, `carry the sponge to the sink`, `carry the sponge to the pan in the sink`, `carry the pan into the sink`, `carry the sponge onto the pan in the sink`
- lower / release: `release the pan into the sink`, `release the sponge onto the pan`, `release the pan`, `lower the pan into the sink`, `release the sponge`
- turn: `turn on the sink faucet handle`
- retract: `retract the arm from the sink`, `retract the arm from the sponge`, `retract the arm`, `retract the arm from the pan`, `retract from the sink`
