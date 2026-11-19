Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `est_len` options: how long System1 took
for the step in its training, the three most probable lengths (control steps) with how often - pass
one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when
the thing is close.

| # | step | who | est_len options | check after it |
|---|---|---|---|---|
| 1 | `reach to the sink faucet handle` | System1 once, then you | 200 (16%) · 150 (13%) · 250 (12%) | the hand is at the sink faucet handle, the one the task names - not a neighbouring one |
| 2 | `turn on the sink faucet handle` | System1 once, then you | 50 (48%) · 75 (25%) · 100 (15%) | the one the task names changed: the pointer turned, the light or display changed, or water runs |
| 3 | `retract the arm from the faucet` | System1 | 50 (51%) · 75 (26%) · 100 (13%) | the hand is clear of the fixture, nothing came with it |
| 4 | `reach to the colander` | System1 | 125 (18%) · 175 (16%) · 100 (15%) | the open hand is just at the colander, not touching or pushing it |
| 5 | `grasp the colander` | System1 | 50 (87%) · 75 (9%) · 100 (4%) | the fingers are closed around the colander (`state().holding`, the wrist picture) |
| 6 | `lift the colander` | System1 | 50 (78%) · 75 (17%) · 100 (6%) | the colander is clear of what it stood on, still in the fingers |
| 7 | `carry the colander to the sink` | System1 | 75 (31%) · 125 (25%) · 100 (22%) | the colander is still held and near the sink - not yet in place: the next step puts it there |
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

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len options, most probable first):

- reach: `reach to the sink faucet handle` (200/150/250), `reach to the colander` (125/175/100), `reach for the sink faucet handle` (200/250/175), `reach for the colander` (50/125/75), `reach for the colander on the counter` (175/150/250)
- grasp: `grasp the colander` (50/75/100), `grasp the sink faucet handle` (50/75/100), `grasp the lettuce` (50/75), `grasp the faucet handle` (50/100/75)
- pull: `pull the sink faucet handle` (50/75/125)
- lift: `lift the colander` (50/75/100), `lift the colander to carry it to the running water in the sink` (50/75/100)
- carry: `carry the colander to the sink` (75/125/100), `carry the colander to the running water in the sink` (75/50/175), `carry the colander under the running water in the sink` (125/150/200), `carry the colander under the running water` (250/150/100), `carry the colander to the running water` (175/125)
- lower / release: `release the sink faucet handle` (50/75), `lower the colander under the running water in the sink` (50/75/100), `lower the colander under the running water` (50/75/125), `lower the colander into the sink under the running water` (50/75/150), `lower the colander into the sink` (75/125/50)
- turn: `turn on the sink faucet handle` (50/75/100), `turn on the faucet handle` (50/75/100), `turn on the sink faucet` (50/75/125)
- retract: `retract the arm from the faucet` (50/75/100), `retract from the sink faucet handle` (50/75/100), `retract from the sink faucet` (50/100/150), `retract the arm from the sink faucet` (50/100/75), `retract from the faucet` (50/100/150)
