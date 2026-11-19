Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `est_len` options: how long System1 took
for the step in its training, the three most probable lengths (control steps) with how often - pass
one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when
the thing is close.

| # | step | who | est_len options | check after it |
|---|---|---|---|---|
| 1 | `reposition the base to align with the drawer` | System1 | 50 (45%) · 75 (22%) · 100 (22%) | it did what the words say |
| 2 | `reach to the drawer handle` | System1, often needs one `continue to` | 50 (20%) · 75 (15%) · 100 (15%) | the open hand is just at the drawer handle, not touching or pushing it |
| 3 | `pull the drawer open` | System1 | 50 (67%) · 75 (21%) · 100 (7%) | the drawer is open wide |
| 4 | `reach to the measuring cup` | System1 | 125 (27%) · 50 (18%) · 75 (18%) | the open hand is just at the measuring cup, not touching or pushing it |
| 5 | `grasp the measuring cup` | System1 | 50 (79%) · 75 (12%) · 100 (5%) | the fingers are closed around the measuring cup (`state().holding`, the wrist picture) |
| 6 | `lift the measuring cup out of the drawer` | System1 | 50 (86%) · 75 (14%) | the measuring cup is clear of what it stood on, still in the fingers |
| 7 | `carry the measuring cup to the counter` | System1 | 50 (38%) · 100 (31%) · 75 (31%) | the measuring cup is still held and near the counter - not yet in place: the next step puts it there |
| 8 | `lower the measuring cup to the counter` | System1 | 50 (68%) · 75 (22%) · 100 (6%) | the measuring cup is down on the counter, still in the fingers |
| 9 | `release the measuring cup` | System1 | 50 (100%) | the fingers are open and the measuring cup stayed where it was set |
| 10 | `retract the arm` | System1 | 50 (82%) · 75 (12%) · 100 (4%) | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach to the drawer handle` stopped partway: `continue to reach to the drawer handle`
- `pull the drawer open` stopped partway: `continue to pull the drawer open`
- `grasp the measuring cup` missed or slipped: open the fingers, then `grasp the measuring cup again`
- `lift the measuring cup out of the drawer` stopped partway: `continue to lift the measuring cup out of the drawer`
- `carry the measuring cup to the counter` stopped partway: `continue to carry the measuring cup to the counter`
- `lower the measuring cup to the counter` stopped partway: `continue to lower the measuring cup to the counter`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reposition the base to align with the drawer, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reposition the base to align with the drawer", "code": "print(robot.s1(est_len=50))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len options, most probable first):

- reach: `reach to the drawer handle` (50/75/100), `reach to the drawer` (50/75/125), `reach for the drawer handle` (50/100/75), `reach to the whisk` (75/50/150), `reach to the wooden spoon` (50/75/100)
- grasp: `grasp the dish brush` (50/75/100), `grasp the tongs` (50/75/100), `grasp the peeler` (50/75/100), `grasp the whisk` (50/100/125), `grasp the measuring cup` (50/75/100)
- pull: `pull the drawer open` (50/75/100), `pull the drawer wider` (50/75/100), `pull the drawer further open` (50/75/100), `pull the drawer wider open` (50/75/100), `open the drawer wider` (50)
- push: `push the drawer` (50/75), `push the drawer wider` (50/75)
- lift: `lift the dish brush out of the drawer` (50), `lift the tongs out of the drawer` (100/125/50), `lift the wooden spoon` (50/75/100), `lift the ladle out of the drawer` (50), `lift the whisk out of the drawer` (50)
- carry: `carry the tongs to the counter` (50/150/75), `carry the pizza cutter to the counter` (50), `carry the rolling pin to the counter` (50), `carry the dish brush to the counter` (125/75/150), `carry the whisk to the counter` (50/150/125)
- lower / release: `release the drawer handle` (50/75/100), `lower the wooden spoon to the counter` (50/75/100), `release the wooden spoon` (50/75/100), `release the peeler onto the counter` (50/75/100), `release the peeler on the counter` (50/75/100)
- retract: `retract the arm` (50/75/100), `retract from the drawer handle` (50/75), `back the base up slightly` (50/75/100), `retract the arm from the peeler` (50), `back the base up` (50/75/100)
- navigate: `reposition the base to face the drawer` (50/75/100), `reposition the base to align with the drawer` (50/75/100), `rotate the base to face the drawer` (50), `reposition the base` (50/75/100), `go to the drawer` (50/75/100)
