System1 has not done this task as a whole; it knows each of its steps from other tasks.

Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `est_len` options: how long System1 took
for the step in its training, the three most probable lengths (control steps) with how often - pass
one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when
the thing is close.

| # | step | who | est_len options | check after it |
|---|---|---|---|---|
| 1 | `reach for the colander` | System1 | 50 (25%) · 125 (20%) · 75 (15%) | the open hand is just at the colander, not touching or pushing it |
| 2 | `grasp the colander` | System1 | 50 (87%) · 75 (9%) · 100 (4%) | the fingers are closed around the colander (`state().holding`, the wrist picture) |
| 3 | `carry the colander to the sink` | System1 | 75 (31%) · 125 (25%) · 100 (22%) | the colander is still held and near the sink - not yet in place: the next step puts it there |
| 4 | `lower the colander in the sink` | System1 | 50 (68%) · 75 (22%) · 100 (6%) | the colander is down inside the sink, still in the fingers |
| 5 | `release the colander` | System1 | 50 (92%) · 75 (8%) | the fingers are open and the colander stayed where it was set |
| 6 | `reach to the apple` | System1 | 75 (22%) · 125 (21%) · 100 (17%) | the open hand is just at the apple, not touching or pushing it |
| 7 | `grasp the apple` | System1 | 50 (80%) · 75 (14%) · 100 (3%) | the fingers are closed around the apple (`state().holding`, the wrist picture) |
| 8 | `lift the apple` | System1 | 50 (79%) · 75 (20%) · 100 (2%) | the apple is clear of what it stood on, still in the fingers |
| 9 | `carry the apple to the colander` | System1 | 50 (38%) · 75 (23%) · 100 (14%) | the apple is still held and near the colander - not yet in place: the next step puts it there |
| 10 | `lower the apple into the colander` | System1 | 50 (68%) · 75 (22%) · 100 (6%) | the apple is down inside the colander, still in the fingers |
| 11 | `release the apple` | System1 | 50 (100%) | the fingers are open and the apple stayed where it was set |
| 12 | `retract the arm from the colander` | System1 | 50 (85%) · 75 (12%) · 100 (3%) | the hand is clear of the fixture, nothing came with it |
| 13 | `reach to the sink faucet handle` | System1 once, then you | 200 (16%) · 150 (13%) · 250 (12%) | the hand is at the sink faucet handle, the one the task names - not a neighbouring one |
| 14 | `grasp the sink faucet handle` | System1 once, then you | 50 (80%) · 75 (12%) · 100 (3%) | the fingers are on the sink faucet handle, the one the task names |
| 15 | `turn on the sink faucet handle` | System1 once, then you | 50 (48%) · 75 (25%) · 100 (15%) | the one the task names changed: the pointer turned, the light or display changed, or water runs |

If a step goes wrong:

- `reach for the colander` stopped partway: `continue to reach for the colander`
- `grasp the colander` missed or slipped: open the fingers, then `grasp the colander again`
- `carry the colander to the sink` stopped partway: `continue to carry the colander to the sink`
- `lower the colander in the sink` stopped partway: `continue to lower the colander in the sink`
- `lift the apple` stopped partway: `continue to lift the apple`
- `reach to the sink faucet handle` went to the wrong one or did not take: do it yourself, no retry with System1
- `grasp the sink faucet handle` went to the wrong one or did not take: do it yourself, no retry with System1
- `turn on the sink faucet handle` went to the wrong one or did not take: do it yourself, no retry with System1
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the colander, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach for the colander", "code": "print(robot.s1(est_len=50))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len options, most probable first):

- reach: `reach to the sink faucet handle` (200/150/250), `reach for the sink faucet handle` (200/250/175), `reach to the sink spout` (75/50/100), `reach for the apple` (50/75/100), `reach to the colander` (125/175/100)
- grasp: `grasp the apple` (50/75/100), `grasp the sink faucet handle` (50/75/100), `grasp the colander` (50/75/100), `grasp the sink spout` (50), `grasp the cucumber in the sink` (50/100/150)
- pull: `pull the apple out of the fridge` (50/75), `pull the sink faucet handle to turn on the water` (50/75/125), `pull the sink spout to the right` (75/50/100), `pull the sink faucet handle to turn it on` (50/125/100), `pull the sink faucet handle to turn it off` (50/75/125)
- push: `push the sink spout to the left` (50/75/100), `push the sink faucet handle to turn it off` (50/75/150), `push the sink spout to the right` (50/75/100), `push the sink faucet handle` (50/75/100), `push the sink faucet handle to turn off the water` (75/125/50)
- lift: `lift the apple` (50/75/100), `lift the colander` (50/75/100), `lift the fish out of the sink` (50/75/100), `lift the potato out of the sink` (50/100/75), `lift the pear out of the sink` (50/75/100)
- carry: `carry the bowl to the sink` (50/75/250), `carry the pan to the sink` (75/125/50), `carry the mug to the sink` (50/75/100), `carry the sponge to the sink` (50/100/75), `carry the soap dispenser to the counter next to the sink` (50/75/100)
- lower / release: `release the bowl in the sink` (50/75/100), `lower the bowl into the sink` (50/75/100), `release the sink faucet handle` (50/75), `release the mug in the sink` (50/75/100), `lower the cutting board into the sink` (100/125/75)
- turn: `turn on the sink faucet handle` (50/75/100), `turn off the sink faucet handle` (50/75/100), `turn the sink faucet handle` (50/75/100), `turn the sink faucet handle off` (50/75/125), `turn the sink faucet handle to turn on the water` (50/75/100)
- press: `press against the sink faucet handle` (50/75/100), `press the sink faucet handle down` (50/75/100)
- retract: `retract the arm from the sink` (50/75/100), `retract from the sink faucet handle` (50/75/100), `retract the arm with the apple` (50/75/100), `retract the arm from the colander` (50/75/100), `retract the arm from the sink faucet` (50/100/75)
- navigate: `go to the sink` (50/75/100), `search for the sink` (100/75/50), `search for the counter next to the sink` (50/75/100), `go to the counter next to the sink` (50/75/100), `go to the small bottle inside the sink` (50/100/75)
