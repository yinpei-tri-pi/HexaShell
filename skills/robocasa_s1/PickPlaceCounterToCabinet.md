Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `est_len` options: how long System1 took
for the step in its training, the three most probable lengths (control steps) with how often - pass
one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when
the thing is close.

| # | step | who | est_len options | check after it |
|---|---|---|---|---|
| 1 | `reach for the milk` | System1 | 75 (22%) · 100 (19%) · 50 (19%) | the open hand is just at the milk, not touching or pushing it |
| 2 | `grasp the milk` | System1 | 50 (87%) · 75 (12%) · 125 (1%) | the fingers are closed around the milk (`state().holding`, the wrist picture) |
| 3 | `lift the milk` | System1 | 50 (70%) · 75 (21%) · 125 (4%) | the milk is clear of what it stood on, still in the fingers |
| 4 | `carry the milk to the cabinet` | System1 | 50 (38%) · 75 (23%) · 100 (14%) | the milk is still held and near the cabinet - not yet in place: the next step puts it there |
| 5 | `lower the milk into the cabinet` | System1 | 50 (68%) · 75 (22%) · 100 (6%) | the milk is down inside the cabinet, still in the fingers |
| 6 | `release the milk` | System1 | 50 (78%) · 75 (22%) | the fingers are open and the milk stayed where it was set |
| 7 | `retract the arm from the cabinet` | System1 | 50 (60%) · 75 (18%) · 100 (10%) | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach for the milk` stopped partway: `continue to reach for the milk`
- `grasp the milk` missed or slipped: open the fingers, then `grasp the milk again`
- `lift the milk` stopped partway: `continue to lift the milk`
- `carry the milk to the cabinet` stopped partway: `continue to carry the milk to the cabinet`
- `lower the milk into the cabinet` stopped partway: `continue to lower the milk into the cabinet`
- `retract the arm from the cabinet` stopped partway: finish it yourself (System1 seldom finishes it from there)
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the milk, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach for the milk", "code": "print(robot.s1(est_len=75))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len options, most probable first):

- reach: `reach toward the cookie dough ball` (50/75/100), `reach for the cream cheese stick` (75/100/200), `reach toward the avocado` (50/75/100), `reach for the cereal box` (50/200/150), `reach to the mayonnaise` (125/150/100)
- grasp: `grasp the cream cheese stick` (50/100/75), `grasp the cookie dough ball` (50/100/75), `grasp the condiment bottle` (50/75/100), `grasp the garlic` (50/75/100), `grasp the tongs` (50/75/100)
- lift: `lift the avocado` (50/75/100), `lift the fish` (50/75/100), `lift the tongs off the counter` (50), `lift the baguette` (50/75/100), `lift the pear` (50/75/100)
- carry: `carry the tongs to the cabinet` (50/75/100), `carry the baguette to the cabinet` (50/75/100), `carry the pear to the cabinet` (50), `carry the juice bottle into the cabinet` (50/75/100), `carry the mayonnaise to the cabinet` (50/75/100)
- lower / release: `release the pear in the cabinet` (50), `lower the can into the cabinet` (50/75/100), `lower the tongs onto the cabinet shelf` (50/75/100), `release the tongs in the cabinet` (50/75/100), `place the cookie dough ball in the cabinet` (50/75/100)
- retract: `retract the arm from the cabinet` (50/75/100), `retract the arm` (50/75/100), `retract the arm from the cabinet shelf` (50/175)
- navigate: `search for a cake on the counter` (50/75/100), `search for the potato on the counter` (50/75/150), `go to the potato on the counter` (50/75), `search for the cabinet` (75/100/50), `go to the cabinet` (50/75/100)
