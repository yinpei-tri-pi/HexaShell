Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. est_len: three choices for
`robot.s1(est_len=...)` (see section 7).

| # | step | who | est_len choices | check after it |
|---|---|---|---|---|
| 1 | `reach to the pan` | System1 | 100 / 125 / 175 | the open hand is just at the pan, not touching or pushing it |
| 2 | `grasp the pan` | System1 | 50 / 75 / 100 | the fingers are closed around the pan (`state().holding`, the wrist picture) |
| 3 | `carry the pan to the sink` | System1 | 50 / 75 / 125 | the pan is still held and near the sink - not yet in place: the next step puts it there |
| 4 | `lower the pan into the sink` | System1 | 50 / 75 / 100 | the pan is down inside the sink, still in the fingers |
| 5 | `release the pan` | System1 | 50 / 75 / 100 | the fingers are open and the pan stayed where it was set |
| 6 | `reach to the sponge` | System1 | 50 / 100 / 200 | the open hand is just at the sponge, not touching or pushing it |
| 7 | `grasp the sponge` | System1 | 50 / 75 / 100 | the fingers are closed around the sponge (`state().holding`, the wrist picture) |
| 8 | `carry the sponge to the sink` | System1, check closely | 50 / 75 / 100 | the sponge is still held and near the sink - not yet in place: the next step puts it there |
| 9 | `lower the sponge into the sink` | System1 | 50 / 75 / 100 | the sponge is down inside the sink, still in the fingers |
| 10 | `release the sponge` | System1 | 50 / 75 | the fingers are open and the sponge stayed where it was set |
| 11 | `reach for the sink faucet handle` | System1 once, then you | 175 / 200 / 250 | the hand is at the sink faucet handle, the one the task names - not a neighbouring one |
| 12 | `grasp the sink faucet handle` | System1 once, then you | 50 / 75 / 100 | the fingers are on the sink faucet handle, the one the task names |
| 13 | `turn on the sink faucet handle` | System1 once, then you | 50 / 75 / 100 | the one the task names changed: the pointer turned, the light or display changed, or water runs |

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
{"thought": "next, reach to the pan, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach to the pan", "code": "print(robot.s1(est_len=125))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len choices):

- reach: `reach to the sink faucet handle` (150 / 200 / 250), `reach for the pan` (125 / 150 / 175), `reach for the sponge` (50 / 125 / 150), `reach for the sink faucet handle` (175 / 200 / 250), `reach to the sponge` (50 / 100 / 200)
- grasp: `grasp the sponge` (50 / 75 / 100), `grasp the pan` (50 / 75 / 100), `grasp the sink faucet handle` (50 / 75 / 100), `grasp the pan handle` (50 / 75 / 100)
- push: `push the sink faucet handle to turn on the water` (50 / 75 / 100), `push the sink spout to swivel it` (125 / 150 / 300), `push the sink spout` (50 / 100 / 125)
- lift: `lift the pan` (50 / 75 / 100), `lift the sponge` (50 / 75 / 125)
- carry: `carry the pan to the sink` (50 / 75 / 125), `carry the sponge to the sink` (50 / 75 / 100), `carry the sponge to the pan in the sink` (50 / 75 / 150), `carry the pan into the sink` (75 / 100 / 150), `carry the sponge onto the pan in the sink` (50 / 75 / 100)
- lower / release: `release the pan into the sink` (50 / 75), `release the sponge onto the pan` (50 / 75), `release the pan` (50 / 75 / 100), `lower the pan into the sink` (50 / 75 / 100), `release the sponge` (50 / 75)
- turn: `turn on the sink faucet handle` (50 / 75 / 100)
- retract: `retract the arm from the sink` (50 / 75 / 100), `retract the arm from the sponge` (50 / 75 / 125), `retract the arm` (50 / 75 / 100), `retract the arm from the pan` (50 / 75 / 100), `retract from the sink` (50 / 75 / 150)
