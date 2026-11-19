Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `est_len` options: how long System1 took
for the step in its training, the three most probable lengths (control steps) with how often - pass
one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when
the thing is close.

| # | step | who | est_len options | check after it |
|---|---|---|---|---|
| 1 | `reach for the smaller bowl` | System1 | 125 (26%) · 50 (23%) · 75 (18%) | the open hand is just at the smaller bowl, not touching or pushing it |
| 2 | `grasp the smaller bowl` | System1 | 50 (94%) · 75 (4%) · 125 (2%) | the fingers are closed around the smaller bowl (`state().holding`, the wrist picture) |
| 3 | `lift the smaller bowl` | System1 | 50 (83%) · 75 (12%) · 100 (3%) | the smaller bowl is clear of what it stood on, still in the fingers |
| 4 | `carry the smaller bowl to the larger bowl` | System1 | 75 (47%) · 100 (20%) · 150 (13%) | the smaller bowl is still held and near the larger bowl - not yet in place: the next step puts it there |
| 5 | `lower the smaller bowl into the larger bowl` | System1 | 125 (50%) · 100 (25%) · 50 (25%) | the smaller bowl is down inside the larger bowl, still in the fingers |
| 6 | `release the smaller bowl` | System1 | 50 (100%) | the fingers are open and the smaller bowl stayed where it was set |
| 7 | `reach for the larger bowl` | System1 | 100 (26%) · 50 (24%) · 75 (22%) | the open hand is just at the larger bowl, not touching or pushing it |
| 8 | `grasp the larger bowl` | System1 | 50 (92%) · 75 (8%) · 100 (1%) | the fingers are closed around the larger bowl (`state().holding`, the wrist picture) |
| 9 | `lift the stacked bowls` | System1 | 75 (45%) · 50 (35%) · 100 (15%) | the stacked bowls is clear of what it stood on, still in the fingers |
| 10 | `carry the stacked bowls to the open cabinet` | System1 | 150 (33%) · 50 (25%) · 75 (17%) | the stacked bowls is still held and near the open cabinet - not yet in place: the next step puts it there |
| 11 | `lower the stacked bowls into the cabinet` | System1 | 50 (68%) · 75 (22%) · 100 (6%) | the stacked bowls is down inside the cabinet, still in the fingers |
| 12 | `release the stacked bowls` | System1 | 50 (87%) · 75 (11%) · 100 (2%) | the fingers are open and the stacked bowls stayed where it was set |
| 13 | `retract the arm from the cabinet` | System1, check closely | 50 (60%) · 75 (18%) · 100 (10%) | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach for the smaller bowl` stopped partway: `continue to reach for the smaller bowl`
- `grasp the smaller bowl` missed or slipped: open the fingers, then `grasp the smaller bowl again`
- `lift the smaller bowl` stopped partway: `continue to lift the smaller bowl`
- `carry the smaller bowl to the larger bowl` stopped partway: `continue to carry the smaller bowl to the larger bowl`
- `lower the smaller bowl into the larger bowl` stopped partway: `continue to lower the smaller bowl into the larger bowl`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the smaller bowl, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach for the smaller bowl", "code": "print(robot.s1(est_len=125))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len options, most probable first):

- reach: `reach for the smaller bowl` (125/50/75), `reach for the larger bowl` (100/50/75), `reach to the smaller bowl` (125/100/75), `reach for the smaller bowl on the left` (100/175/125), `reach toward the smaller bowl` (50/100/75)
- grasp: `grasp the smaller bowl` (50/75/125), `grasp the larger bowl` (50/75/100), `grasp the larger red bowl` (50), `grasp the smaller brown bowl` (50), `grasp the smaller white bowl` (50/75/100)
- lift: `lift the stacked bowls` (75/50/100), `lift the smaller bowl` (50/75/100), `lift the larger bowl` (50/75/125), `lift the larger red bowl` (50/75/100), `lift the stacked bowls clear of the counter` (50/75/100)
- carry: `carry the stacked bowls into the open cabinet` (100/125/75), `carry the smaller bowl to the larger bowl` (75/100/150), `carry the stacked bowls to the open cabinet` (150/50/75), `carry the smaller bowl to the larger bowl in the cabinet` (150/200), `carry the smaller bowl to the open cabinet` (50/75/100)
- lower / release: `release the smaller bowl onto the larger bowl` (50), `release the stacked bowls in the open cabinet` (50), `release the larger bowl in the cabinet` (50/75), `place the stacked bowls in the open cabinet` (50/75), `release the stacked bowls in the cabinet` (75/50)
- retract: `retract the arm from the cabinet` (50/75/100), `retract the arm` (50/75/100), `retract the arm from the open cabinet` (50/75/100), `retract the arm from the bowls` (50/75), `retract the arm from the stacked bowls` (50)
- navigate: `go to the open cabinet` (50/75/100), `search for the open cabinet` (75/125/100), `search for the bowls on the counter` (125/50/100), `go to the bowls on the counter` (50/75/100), `go to the other bowl on the counter` (50/75)
