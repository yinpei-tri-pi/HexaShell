Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `est_len` options: how long System1 took
for the step in its training, the three most probable lengths (control steps) with how often - pass
one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when
the thing is close.

| # | step | who | est_len options | check after it |
|---|---|---|---|---|
| 1 | `reach to the sink faucet handle` | System1 once, then you | 200 (16%) · 150 (13%) · 250 (12%) | the hand is at the sink faucet handle, the one the task names - not a neighbouring one |
| 2 | `turn on the sink faucet handle` | System1 once, then you | 50 (48%) · 75 (25%) · 100 (15%) | the one the task names changed: the pointer turned, the light or display changed, or water runs |

If a step goes wrong:

- `reach to the sink faucet handle` went to the wrong one or did not take: do it yourself, no retry with System1
- `turn on the sink faucet handle` went to the wrong one or did not take: do it yourself, no retry with System1
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the sink faucet handle, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach to the sink faucet handle", "code": "print(robot.s1(est_len=200))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len options, most probable first):

- reach: `reach to the sink faucet handle` (200/150/250), `reach for the sink faucet handle` (200/250/175), `reach toward the sink faucet handle` (125/175/100), `reach the sink faucet handle` (175/150/75), `reach towards the sink faucet handle` (75/50/150)
- grasp: `grasp the sink faucet handle` (50/75/100)
- pull: `pull the sink faucet handle to turn on the water` (50/75/125), `pull the sink faucet handle to turn it on` (50/125/100), `pull the sink faucet handle to turn it off` (50/75/125), `pull the sink faucet handle backward` (50/75/125), `pull the sink faucet handle to turn off the water` (50/75/125)
- push: `push the sink faucet handle to turn it off` (50/75/150), `push the sink faucet handle` (50/75/100), `push the sink faucet handle to turn off the water` (75/125/50), `push the sink faucet handle backward` (75/100/150), `push the sink faucet handle to the right` (50/100/150)
- lower / release: `release the sink faucet handle` (50/75)
- turn: `turn on the sink faucet handle` (50/75/100), `turn off the sink faucet handle` (50/75/100), `turn the sink faucet handle` (50/75/100), `turn the sink faucet handle off` (50/75/125), `turn the sink faucet handle to turn on the water` (50/75/100)
- press: `press against the sink faucet handle` (50/75/100), `press the sink faucet handle down` (50/75/100)
- retract: `retract from the sink faucet handle` (50/75/100), `retract the arm from the sink faucet handle` (50/100/75), `retract the arm` (50/75/100), `retract the arm from the faucet` (50/75/100)
- navigate: `reposition the base to align with the sink faucet handle` (50/75/100), `reposition the base to line up with the sink faucet handle` (50/75/100), `go to the sink faucet handle` (50/75/100)
