System1 has not done this task as a whole; it knows each of its steps from other tasks.

Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `est_len` options: how long System1 took
for the step in its training, the three most probable lengths (control steps) with how often - pass
one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when
the thing is close.

| # | step | who | est_len options | check after it |
|---|---|---|---|---|
| 1 | `reach for the red mug` | System1 | 125 (29%) · 50 (20%) · 75 (11%) | the open hand is just at the red mug, not touching or pushing it |
| 2 | `grasp the red mug` | System1 | 50 (70%) · 100 (8%) · 75 (7%) | the fingers are closed around the red mug (`state().holding`, the wrist picture) |
| 3 | `lift the red mug` | System1 | 50 (54%) · 75 (31%) · 100 (10%) | the red mug is clear of what it stood on, still in the fingers |
| 4 | `carry the red mug to the cabinet` | System1 | 50 (38%) · 75 (23%) · 100 (14%) | the red mug is still held and near the cabinet - not yet in place: the next step puts it there |
| 5 | `release the red mug in the cabinet` | System1 | 50 (100%) | the fingers are open and the red mug stayed where it was set |
| 6 | `retract the arm from the cabinet` | System1 | 50 (60%) · 75 (18%) · 100 (10%) | the hand is clear of the fixture, nothing came with it |
| 7 | `reposition the base to the red bowl` | System1 | 50 (36%) · 75 (25%) · 100 (18%) | it did what the words say |
| 8 | `reach to the red bowl` | System1 | 125 (33%) · 100 (29%) · 250 (12%) | the open hand is just at the red bowl, not touching or pushing it |
| 9 | `grasp the red bowl` | System1, check closely | 50 (87%) · 75 (13%) | the fingers are closed around the red bowl (`state().holding`, the wrist picture) |
| 10 | `lift the red bowl` | System1 | 50 (46%) · 75 (29%) · 100 (15%) | the red bowl is clear of what it stood on, still in the fingers |
| 11 | `reach to the red bowl` | System1 | 125 (33%) · 100 (29%) · 250 (12%) | the open hand is just at the red bowl, not touching or pushing it |
| 12 | `grasp the red bowl` | System1, check closely | 50 (87%) · 75 (13%) | the fingers are closed around the red bowl (`state().holding`, the wrist picture) |
| 13 | `reposition the base to the cabinet` | System1 | 150 (67%) · 125 (33%) | it did what the words say |
| 14 | `carry the red bowl to the cabinet` | System1 | 50 (38%) · 75 (23%) · 100 (14%) | the red bowl is still held and near the cabinet - not yet in place: the next step puts it there |
| 15 | `release the red bowl in the cabinet` | System1 | 50 (87%) · 75 (11%) · 100 (2%) | the fingers are open and the red bowl stayed where it was set |
| 16 | `retract the arm from the cabinet` | System1 | 50 (60%) · 75 (18%) · 100 (10%) | the hand is clear of the fixture, nothing came with it |
| 17 | `reposition the base to the white glass cup` | System1 | 50 (36%) · 75 (25%) · 100 (18%) | it did what the words say |
| 18 | `reach for the white glass cup` | System1 | 75 (19%) · 50 (18%) · 100 (18%) | the open hand is just at the white glass cup, not touching or pushing it |
| 19 | `grasp the white glass cup` | System1 | 50 (80%) · 75 (12%) · 100 (4%) | the fingers are closed around the white glass cup (`state().holding`, the wrist picture) |
| 20 | `lift the white glass cup` | System1 | 50 (53%) · 75 (23%) · 100 (11%) | the white glass cup is clear of what it stood on, still in the fingers |
| 21 | `reposition the base to the right side of the counter` | System1 | 50 (36%) · 75 (25%) · 100 (18%) | it did what the words say |

If a step goes wrong:

- `reach for the red mug` stopped partway: `continue to reach for the red mug`
- `grasp the red mug` missed or slipped: open the fingers, then `grasp the red mug again`
- `lift the red mug` stopped partway: `continue to lift the red mug`
- `carry the red mug to the cabinet` stopped partway: `continue to carry the red mug to the cabinet`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the red mug, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach for the red mug", "code": "print(robot.s1(est_len=125))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len options, most probable first):

- reach: `reach to the cabinet door handle` (75/125/100), `reach to the cabinet door` (75/125/100), `reach to the bowl in the cabinet` (150/100/175), `reach for the cabinet door handle` (50/75/100), `reach to the pan in the cabinet` (150/175/125)
- grasp: `grasp the red mug` (50/100/75), `grasp the cabinet door handle` (50/100/125), `grasp the red bowl` (50/75), `grasp the cabinet right door handle` (50/75), `grasp the cabinet left door handle` (50/75)
- pull: `pull the cabinet door open` (200/150/175), `pull the pan out of the cabinet` (75/100/200), `pull the shaker out of the cabinet` (75/50/100), `pull the bowl out of the cabinet` (50/100/75), `pull the kettle out of the cabinet` (125/150/100)
- push: `push the cabinet door closed` (100/75/125), `push the cabinet right door closed` (75/100/150), `push the cabinet left door closed` (75/50/100), `push the cabinet door the rest of the way open` (50/75/125), `close the cabinet door` (75/125/175)
- lift: `lift the red mug` (50/75/100), `lift the bowl out of the cabinet` (50/75/100), `lift the red bowl` (50/75/100), `lift the shaker out of the cabinet` (50/75/100), `lift the kettle out of the cabinet` (100/75/150)
- carry: `carry the bar soap into the cabinet` (125/100/75), `carry the sponge into the cabinet` (100/125/75), `carry the bowl into the cabinet` (125/100/75), `carry the dish brush into the cabinet` (150/100/75), `carry the wooden spoon into the cabinet` (75/100/125)
- lower / release: `release the shaker in the cabinet` (50/75), `release the bowl in the cabinet` (50/100/75), `release the condiment bottle in the cabinet` (50/75/100), `release the mug in the cabinet` (50/75/100), `release the wooden spoon in the cabinet` (50/75/100)
- turn: `rotate the red mug upside down` (50/75/100), `rotate the mug in the cabinet so the handle faces right` (50/75/100), `turn to face the cabinet` (50/75/100)
- press: `press against the cabinet doors` (50/75/100)
- retract: `retract the arm from the cabinet` (50/75/100), `back the base up slightly` (50/75/100), `back the base up` (50/75/100), `retract the arm from the red bowl` (50/75), `retract the arm from the cabinet door` (50/100/125)
- navigate: `search for the cabinet` (75/100/50), `go to the cabinet` (50/75/100), `move the base forward` (50/75/100), `go back to the cabinet` (50/75/100), `reposition the base` (50/75/100)
