Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `est_len` options: how long System1 took
for the step in its training, the three most probable lengths (control steps) with how often - pass
one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when
the thing is close.

| # | step | who | est_len options | check after it |
|---|---|---|---|---|
| 1 | `reach for the eggplant in the sink` | System1 | 125 (50%) · 75 (17%) · 250 (17%) | the open hand is just at the eggplant, not touching or pushing it |
| 2 | `grasp the eggplant` | you |  | the fingers are closed around the eggplant (`state().holding`, the wrist picture) |
| 3 | `lift the eggplant out of the sink` | System1 | 75 (50%) · 50 (38%) · 100 (12%) | the eggplant is clear of what it stood on, still in the fingers |
| 4 | `carry the eggplant to the plate on the counter` | System1 | 50 (75%) · 100 (25%) | the eggplant is still held and near the plate on the counter - not yet in place: the next step puts it there |
| 5 | `lower the eggplant onto the plate` | System1 | 50 (68%) · 75 (22%) · 100 (6%) | the eggplant is down on the plate, still in the fingers |
| 6 | `release the eggplant` | System1 | 50 (100%) | the fingers are open and the eggplant stayed where it was set |
| 7 | `retract the arm from the plate` | System1 | 50 (90%) · 75 (7%) · 100 (2%) | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach for the eggplant in the sink` stopped partway: `continue to reach for the eggplant in the sink`
- `lift the eggplant out of the sink` stopped partway: `continue to lift the eggplant out of the sink`
- `carry the eggplant to the plate on the counter` stopped partway: `continue to carry the eggplant to the plate on the counter`
- `lower the eggplant onto the plate` stopped partway: `continue to lower the eggplant onto the plate`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the eggplant in the sink, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach for the eggplant in the sink", "code": "print(robot.s1(est_len=125))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len options, most probable first):

- reach: `reach towards the lime in the sink` (75/50), `reach to the orange` (50/75/100), `reach toward the eggplant` (50/75/100), `reach for the milk in the sink` (75/50/100), `reach for the cream cheese stick` (75/100/200)
- grasp: `grasp the lime` (50/75/100), `grasp the eggplant` (50/75/100), `grasp the lemon wedge` (50/75/100), `grasp the bell pepper` (50/75/100), `grasp the avocado` (50/75/100)
- lift: `lift the milk out of the sink` (50/75/100), `lift the potato out of the sink` (50/100/75), `lift the kiwi out of the sink` (75/50), `lift the onion out of the sink` (50/75), `lift the tangerine out of the sink` (75/50/100)
- carry: `carry the peach to the plate on the counter` (50/100/75), `carry the lemon to the plate on the counter` (50/75), `carry the lime to the plate on the counter` (50/100/75), `carry the orange to the plate on the counter` (50/75/100), `carry the onion to the plate on the counter` (50/75/100)
- lower / release: `lower the squash onto the plate on the counter` (50), `lower the orange onto the plate on the counter` (50/75/100), `release the onion onto the plate` (50/75/100), `lower the bell pepper to the plate on the counter` (50/75/100), `release the kiwi onto the plate on the counter` (50/75/100)
- retract: `retract the arm from the plate` (50/75/100), `retract the arm` (50/75/100), `retract the arm from the plate on the counter` (50), `retract the arm away from the plate on the counter` (50), `retract the arm away from the plate` (50)
