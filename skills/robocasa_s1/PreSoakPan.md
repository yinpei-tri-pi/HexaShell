Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `est_len` options: how long System1 took
for the step in its training, the three most probable lengths (control steps) with how often - pass
one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when
the thing is close.

| # | step | who | est_len options | check after it |
|---|---|---|---|---|
| 1 | `reach to the pan` | System1 | 125 (24%) · 100 (21%) · 175 (13%) | the open hand is just at the pan, not touching or pushing it |
| 2 | `grasp the pan` | System1 | 50 (88%) · 75 (11%) · 100 (1%) | the fingers are closed around the pan (`state().holding`, the wrist picture) |
| 3 | `carry the pan to the sink` | System1 | 75 (24%) · 125 (17%) · 50 (16%) | the pan is still held and near the sink - not yet in place: the next step puts it there |
| 4 | `lower the pan into the sink` | System1 | 75 (41%) · 50 (38%) · 100 (14%) | the pan is down inside the sink, still in the fingers |
| 5 | `release the pan` | System1 | 50 (94%) · 75 (5%) · 100 (1%) | the fingers are open and the pan stayed where it was set |
| 6 | `reach to the sponge` | System1 | 200 (15%) · 50 (14%) · 100 (12%) | the open hand is just at the sponge, not touching or pushing it |
| 7 | `grasp the sponge` | System1 | 50 (82%) · 75 (16%) · 100 (2%) | the fingers are closed around the sponge (`state().holding`, the wrist picture) |
| 8 | `carry the sponge to the sink` | System1, check closely | 50 (22%) · 100 (18%) · 75 (18%) | the sponge is still held and near the sink - not yet in place: the next step puts it there |
| 9 | `lower the sponge into the sink` | System1 | 50 (56%) · 75 (28%) · 100 (8%) | the sponge is down inside the sink, still in the fingers |
| 10 | `release the sponge` | System1 | 50 (88%) · 75 (12%) | the fingers are open and the sponge stayed where it was set |
| 11 | `reach for the sink faucet handle` | System1 once, then you | 200 (19%) · 250 (17%) · 175 (11%) | the hand is at the sink faucet handle, the one the task names - not a neighbouring one |
| 12 | `grasp the sink faucet handle` | System1 once, then you | 50 (80%) · 75 (12%) · 100 (3%) | the fingers are on the sink faucet handle, the one the task names |
| 13 | `turn on the sink faucet handle` | System1 once, then you | 50 (48%) · 75 (25%) · 100 (15%) | the one the task names changed: the pointer turned, the light or display changed, or water runs |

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

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len options, most probable first):

- reach: `reach to the sink faucet handle` (200/150/250), `reach for the pan` (150/125/175), `reach for the sponge` (150/50/125), `reach for the sink faucet handle` (200/250/175), `reach to the sponge` (200/50/100)
- grasp: `grasp the sponge` (50/75/100), `grasp the pan` (50/75/100), `grasp the sink faucet handle` (50/75/100), `grasp the pan handle` (50/75/100)
- push: `push the sink faucet handle to turn on the water` (50/75/100), `push the sink spout to swivel it` (150/125/300), `push the sink spout` (50/100/125)
- lift: `lift the pan` (50/75/100), `lift the sponge` (50/75/125)
- carry: `carry the pan to the sink` (75/125/50), `carry the sponge to the sink` (50/100/75), `carry the sponge to the pan in the sink` (50/75/150), `carry the pan into the sink` (75/150/100), `carry the sponge onto the pan in the sink` (50/75/100)
- lower / release: `release the pan into the sink` (50/75), `release the sponge onto the pan` (50/75), `release the pan` (50/75/100), `lower the pan into the sink` (75/50/100), `release the sponge` (50/75)
- turn: `turn on the sink faucet handle` (50/75/100)
- retract: `retract the arm from the sink` (50/75/100), `retract the arm from the sponge` (50/75/125), `retract the arm` (50/75/100), `retract the arm from the pan` (50/75/100), `retract from the sink` (50/75/150)
