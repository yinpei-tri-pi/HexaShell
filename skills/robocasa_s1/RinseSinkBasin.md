Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. est_len: three choices for
`robot.s1(est_len=...)` (see section 7).

| # | step | who | est_len choices | check after it |
|---|---|---|---|---|
| 1 | `reach to the sink faucet handle` | System1 once, then you | 150 / 200 / 250 | the hand is at the sink faucet handle, the one the task names - not a neighbouring one |
| 2 | `turn on the sink faucet handle` | System1 once, then you | 50 / 75 / 100 | the one the task names changed: the pointer turned, the light or display changed, or water runs |
| 3 | `retract from the sink faucet handle` | System1 | 50 / 75 / 100 | the hand is clear of the fixture, nothing came with it |
| 4 | `reach to the sink spout` | System1 once, then you | 50 / 75 / 100 | the hand is at the sink spout, the one the task names - not a neighbouring one |
| 5 | `grasp the sink spout` | System1 once, then you | 50 | the fingers are on the sink spout, the one the task names |
| 6 | `swivel the sink spout right` | System1 once, then you | 50 / 75 / 100 | the one the task names changed: the pointer turned, the light or display changed, or water runs |
| 7 | `swivel the sink spout left` | System1 once, then you | 50 / 75 / 100 | the one the task names changed: the pointer turned, the light or display changed, or water runs |

If a step goes wrong:

- `reach to the sink faucet handle` went to the wrong one or did not take: do it yourself, no retry with System1
- `turn on the sink faucet handle` went to the wrong one or did not take: do it yourself, no retry with System1
- `grasp the sink spout` went to the wrong one or did not take: do it yourself, no retry with System1
- `swivel the sink spout right` went to the wrong one or did not take: do it yourself, no retry with System1
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the sink faucet handle, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach to the sink faucet handle", "code": "print(robot.s1(est_len=200))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len choices):

- reach: `reach to the sink faucet handle` (150 / 200 / 250), `reach to the sink spout` (50 / 75 / 100), `reach for the sink faucet handle` (175 / 200 / 250), `reach toward the sink spout` (50 / 75 / 175), `reach for the sink spout` (50 / 75 / 100)
- grasp: `grasp the sink spout` (50), `grasp the sink faucet handle` (50 / 75 / 100)
- pull: `pull the sink spout to the right` (50 / 75 / 100), `pull the sink spout to the left` (50 / 75 / 125), `slide the sink spout to the right` (50), `slide the sink spout to the left` (50), `slide the sink spout left` (50)
- push: `push the sink spout to the left` (50 / 75 / 100), `push the sink spout to the right` (50 / 75 / 100), `push the sink spout right` (50 / 75 / 150), `push the sink faucet handle` (50 / 75 / 100), `push the sink spout left` (50 / 75 / 100)
- lower / release: `release the sink faucet handle` (50 / 75), `release the handle` (50 / 75 / 100)
- turn: `turn on the sink faucet handle` (50 / 75 / 100), `turn the sink faucet handle` (50 / 75 / 100)
- retract: `retract from the sink faucet handle` (50 / 75 / 100), `retract the arm from the faucet handle` (50 / 75 / 100), `retract the arm from the sink faucet handle` (50 / 75 / 100), `retract the arm from the handle` (50 / 75 / 125), `retract the arm` (50 / 75 / 100)
