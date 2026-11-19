System1 has not done this task as a whole; it knows each of its steps from other tasks.

Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `est_len` options: how long System1 took
for the step in its training, the three most probable lengths (control steps) with how often - pass
one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when
the thing is close.

| # | step | who | est_len options | check after it |
|---|---|---|---|---|
| 1 | `reach for the peeler in the drawer` | System1 | 100 (40%) · 175 (20%) · 50 (20%) | the open hand is just at the peeler, not touching or pushing it |
| 2 | `grasp the peeler` | System1, check closely | 50 (75%) · 75 (13%) · 100 (8%) | the fingers are closed around the peeler (`state().holding`, the wrist picture) |
| 3 | `lift the peeler` | System1 | 50 (60%) · 75 (30%) · 100 (5%) | the peeler is clear of what it stood on, still in the fingers |
| 4 | `carry the peeler to the cutting board` | System1 | 50 (52%) · 75 (24%) · 150 (14%) | the peeler is still held and near the cutting board - not yet in place: the next step puts it there |
| 5 | `lower the peeler onto the cutting board` | System1 | 50 (68%) · 75 (22%) · 100 (6%) | the peeler is down on the cutting board, still in the fingers |
| 6 | `release the peeler` | System1 | 50 (100%) | the fingers are open and the peeler stayed where it was set |
| 7 | `retract the arm` | System1 | 50 (82%) · 75 (12%) · 100 (4%) | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach for the peeler in the drawer` stopped partway: `continue to reach for the peeler in the drawer`
- `grasp the peeler` missed or slipped: open the fingers, then `grasp the peeler again`
- `lift the peeler` stopped partway: `continue to lift the peeler`
- `carry the peeler to the cutting board` stopped partway: `continue to carry the peeler to the cutting board`
- `lower the peeler onto the cutting board` stopped partway: `continue to lower the peeler onto the cutting board`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the peeler in the drawer, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach for the peeler in the drawer", "code": "print(robot.s1(est_len=100))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len options, most probable first):

- reach: `reach to the drawer handle` (50/75/100), `reach to the knife in the drawer` (100/75/200), `reach to the drawer front` (125/200/50), `reach for the drawer handle` (50/100/75), `reach to the drawer` (50/75/125)
- grasp: `grasp the drawer handle` (50/75/100), `grasp the peeler` (50/75/100), `grasp the cutting board` (75/50/100), `hook the cutting board outside` (50), `hook the drawer handle` (50)
- pull: `pull the drawer open` (50/75/100), `pull the drawer further open` (50/75/100), `pull the drawer wider` (50/75/100), `pull the drawer wider open` (50/75/100), `pull the drawer fully open` (50/75)
- push: `push the drawer closed` (75/50/100), `push the drawer wider open` (50/75/100), `press the drawer firmly closed` (50), `push the drawer` (50/75), `push the cutting board under the water` (200/150/175)
- lift: `lift the straw out of the drawer` (75/50/100), `lift the cutting board` (75/100/50), `lift the tongs out of the drawer` (100/125/50), `lift the knife out of the drawer` (75/50/100), `lift the pizza cutter out of the drawer` (125/100/150)
- carry: `carry the bread to the cutting board` (50/175/75), `carry the cheese to the cutting board` (50/75/100), `carry the knife to the cutting board` (50/75/125), `carry the potato to the cutting board` (50/75/100), `carry the onion to the cutting board` (50/75/100)
- lower / release: `release the cutting board` (50/75/100), `release the drawer handle` (50/75/100), `release the bread on the cutting board` (50/75/125), `lower the cutting board into the sink` (100/125/75), `release the condiment bottle next to the cutting board` (50/75/100)
- turn: `turn to the cutting board on the counter` (50/75/100), `rotate to face the drawer` (50/75/100), `turn to face the open drawer` (50/75/100)
- press: `press the sponge against the cutting board` (50/75)
- retract: `retract the arm from the cutting board` (50/75/100), `retract the arm from the drawer` (50/75/100), `retract the arm from the drawer handle` (50/75/100), `retract from the drawer handle` (50/75), `retract the arm away from the cutting board` (50/75)
- navigate: `go to the cutting board on the counter` (50/75/100), `search for the cutting board on the counter` (50/75/100), `go to the drawer` (50/75/100), `search for the drawer` (50/75/125), `reposition the base to face the drawer` (50/75/100)
