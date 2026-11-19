Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `est_len` options: how long System1 took
for the step in its training, the three most probable lengths (control steps) with how often - pass
one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when
the thing is close.

| # | step | who | est_len options | check after it |
|---|---|---|---|---|
| 1 | `reach for the corn` | System1 | 50 (32%) · 75 (18%) · 125 (17%) | the open hand is just at the corn, not touching or pushing it |
| 2 | `grasp the corn` | System1 | 50 (79%) · 75 (14%) · 100 (5%) | the fingers are closed around the corn (`state().holding`, the wrist picture) |
| 3 | `carry the corn to the pot` | System1 | 75 (29%) · 100 (29%) · 50 (29%) | the corn is still held and near the pot - not yet in place: the next step puts it there |
| 4 | `lower the corn into the pot` | System1 | 50 (68%) · 75 (22%) · 100 (6%) | the corn is down inside the pot, still in the fingers |
| 5 | `release the corn` | System1 | 50 (100%) | the fingers are open and the corn stayed where it was set |
| 6 | `reach for the tomato` | System1 | 75 (21%) · 50 (18%) · 125 (18%) | the open hand is just at the tomato, not touching or pushing it |
| 7 | `grasp the tomato` | System1 | 50 (86%) · 75 (10%) · 100 (3%) | the fingers are closed around the tomato (`state().holding`, the wrist picture) |
| 8 | `carry the tomato to the pot` | System1 | 100 (42%) · 50 (33%) · 75 (17%) | the tomato is still held and near the pot - not yet in place: the next step puts it there |
| 9 | `lower the tomato into the pot` | System1 | 50 (68%) · 75 (22%) · 100 (6%) | the tomato is down inside the pot, still in the fingers |
| 10 | `release the tomato` | System1 | 50 (83%) · 75 (17%) | the fingers are open and the tomato stayed where it was set |
| 11 | `reach for the spatula` | System1 | 150 (19%) · 175 (13%) · 200 (12%) | the open hand is just at the spatula, not touching or pushing it |
| 12 | `grasp the spatula` | System1 | 50 (90%) · 75 (9%) · 100 (0%) | the fingers are closed around the spatula (`state().holding`, the wrist picture) |
| 13 | `carry the spatula to the pot` | System1 | 150 (22%) · 100 (19%) · 125 (17%) | the spatula is still held and near the pot - not yet in place: the next step puts it there |
| 14 | `lower the spatula into the pot` | System1 | 50 (72%) · 75 (21%) · 125 (3%) | the spatula is down inside the pot, still in the fingers |
| 15 | `stir the vegetables in the pot` | you |  | it did what the words say |

If a step goes wrong:

- `reach for the corn` stopped partway: `continue to reach for the corn`
- `grasp the corn` missed or slipped: open the fingers, then `grasp the corn again`
- `carry the corn to the pot` stopped partway: `continue to carry the corn to the pot`
- `lower the corn into the pot` stopped partway: `continue to lower the corn into the pot`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the corn, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach for the corn", "code": "print(robot.s1(est_len=50))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len options, most probable first):

- reach: `reach for the spatula` (150/175/200), `reach to the spatula` (125/75/50), `reach for the broccoli` (50/75/100), `reach for the cucumber` (50/75/100), `reach for the garlic` (75/100/50)
- grasp: `grasp the spatula` (50/75/100), `grasp the broccoli` (50/75/100), `grasp the cucumber` (50/75/100), `grasp the sweet potato` (50/75/100), `grasp the lime` (50/75/100)
- lift: `lift the spatula` (50/75/100), `lift the onion` (50/75/100), `lift the lemon wedge` (50/75/125), `lift the corn` (50/75/175), `lift the lemon` (50/75/100)
- carry: `carry the spatula to the pot` (150/100/125), `carry the cucumber to the pot` (50/100/75), `carry the broccoli to the pot` (50/100/75), `carry the sweet potato to the pot` (75/50/175), `carry the lime to the pot` (100/50/125)
- lower / release: `lower the spatula into the pot` (50/75/125), `lower the potato into the pot` (50/75), `lower the sweet potato into the pot` (50/100), `release the potato into the pot` (50), `release the lemon wedge into the pot` (50/75/100)
- retract: `retract the arm from the pot` (50/75/100), `retract the arm` (50/75/100), `retract the arm with the spatula` (50), `retract the spatula` (50), `retract the arm to prepare to move the base` (50/75)
- navigate: `go to the spatula on the counter` (50/125/175), `go to the pot on the stove` (50/75/100), `go back to the pot on the stove` (75/50/200), `search for the spatula on the counter` (50/250/200), `search for the pot on the stove` (50/75/100)
