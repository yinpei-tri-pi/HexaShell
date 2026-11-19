Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `est_len` options: how long System1 took
for the step in its training, the three most probable lengths (control steps) with how often - pass
one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when
the thing is close.

| # | step | who | est_len options | check after it |
|---|---|---|---|---|
| 1 | `reposition the base to face the drawer` | System1 | 50 (47%) · 75 (19%) · 100 (13%) | it did what the words say |
| 2 | `reach to the drawer handle` | System1 | 50 (20%) · 75 (15%) · 100 (15%) | the open hand is just at the drawer handle, not touching or pushing it |
| 3 | `grasp the drawer handle` | System1 | 50 (81%) · 75 (9%) · 100 (6%) | the fingers are closed around the drawer handle (`state().holding`, the wrist picture) |
| 4 | `pull the drawer open` | System1 | 50 (67%) · 75 (21%) · 100 (7%) | the drawer is open wide |
| 5 | `release the handle` | System1 | 50 (87%) · 75 (11%) · 100 (2%) | the fingers are open and the handle stayed where it was set |
| 6 | `reach to the straw inside the drawer` | System1, check closely | 150 (43%) · 125 (21%) · 75 (14%) | the open hand is just at the straw, not touching or pushing it |
| 7 | `grasp the straw` | System1, check closely | 50 (96%) · 75 (4%) · 100 (1%) | the fingers are closed around the straw (`state().holding`, the wrist picture) |
| 8 | `lift the straw out of the drawer` | System1 | 75 (45%) · 50 (41%) · 100 (8%) | the straw is clear of what it stood on, still in the fingers |
| 9 | `search for the glass cup on the dining counter` | System1 | 250 (20%) · 200 (16%) · 125 (13%) | the glass cup is ahead of the base, in view of the cameras |
| 10 | `go to the glass cup on the dining counter` | System1 | 50 (54%) · 75 (25%) · 100 (10%) | the glass cup is ahead of the base, in view of the cameras |
| 11 | `carry the straw to the glass cup` | System1, check closely | 50 (31%) · 100 (24%) · 75 (18%) | the straw is still held and near the glass cup - not yet in place: the next step puts it there |
| 12 | `lower the straw into the glass cup` | System1 | 50 (38%) · 75 (31%) · 100 (12%) | the straw is down inside the glass cup, still in the fingers |
| 13 | `release the straw` | System1 | 50 (87%) · 75 (11%) · 100 (2%) | the fingers are open and the straw stayed where it was set |
| 14 | `retract the arm` | System1 | 50 (82%) · 75 (12%) · 100 (4%) | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach to the drawer handle` stopped partway: `continue to reach to the drawer handle`
- `grasp the drawer handle` missed or slipped: open the fingers, then `grasp the drawer handle again`
- `pull the drawer open` stopped partway: `continue to pull the drawer open`
- `lift the straw out of the drawer` stopped partway: `continue to lift the straw out of the drawer`
- `search for the glass cup on the dining counter` stopped partway: `continue to search for the glass cup on the dining counter`
- `go to the glass cup on the dining counter` stopped partway: `continue to go to the glass cup on the dining counter`
- `carry the straw to the glass cup` stopped partway: `continue to carry the straw to the glass cup`
- `lower the straw into the glass cup` stopped partway: `continue to lower the straw into the glass cup`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reposition the base to face the drawer, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reposition the base to face the drawer", "code": "print(robot.s1(est_len=50))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len options, most probable first):

- reach: `reach to the drawer handle` (50/75/100), `reach to the straw` (50/75/125), `reach into the drawer to the straw` (150/50/175), `reach to the straw in the drawer` (75/100/50), `reach to the straw inside the drawer` (150/125/75)
- grasp: `grasp the straw` (50/75/100), `grasp the drawer handle` (50/75/100)
- pull: `pull the drawer open` (50/75/100), `pull the drawer wider open` (50/75/100), `pull the drawer further open` (50/75/100), `pull the drawer partially open` (50/75/100), `pull the drawer handle to open the drawer partially` (50/75/125)
- lift: `lift the straw out of the drawer` (75/50/100), `lift the straw` (50/75/100), `lift the straw clear of the drawer` (50/75/100)
- carry: `carry the straw to the glass cup` (50/100/75), `carry the straw to the glass cup on the dining counter` (50/125), `carry the straw over the glass cup` (50/75/100)
- lower / release: `release the straw into the glass cup` (50), `lower the straw into the glass cup` (50/75/100), `release the drawer handle` (50/75/100), `release the straw inside the glass cup` (50/75/100), `release the straw` (50/75/100)
- retract: `retract the arm` (50/75/100), `retract the arm from the glass cup` (50/75/100), `retract the arm from the drawer handle` (50/75/100), `retract the arm from the handle` (50/75/125), `retract the arm away from the glass cup` (50)
- navigate: `go to the glass cup on the dining counter` (50/75/100), `search for the glass cup on the dining counter` (250/200/125), `reposition the base to face the drawer` (50/75/100), `search for a glass cup on the dining counter` (150/250/200), `reposition the base to align with the drawer` (50/75/100)
