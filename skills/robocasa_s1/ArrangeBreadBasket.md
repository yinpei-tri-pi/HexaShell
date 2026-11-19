System1 has not done this task as a whole; it knows each of its steps from other tasks.

Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `est_len` options: how long System1 took
for the step in its training, the three most probable lengths (control steps) with how often - pass
one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when
the thing is close.

| # | step | who | est_len options | check after it |
|---|---|---|---|---|
| 1 | `reach to the cabinet door handle` | System1, check closely | 75 (19%) · 125 (16%) · 100 (16%) | the open hand is just at the cabinet door handle, not touching or pushing it |
| 2 | `grasp the cabinet door handle` | System1 | 50 (83%) · 100 (6%) · 125 (4%) | the fingers are closed around the cabinet door handle (`state().holding`, the wrist picture) |
| 3 | `pull the cabinet door open` | System1, check closely | 200 (16%) · 150 (16%) · 175 (15%) | the cabinet door is open wide |
| 4 | `reach to the bread in the cabinet` | System1 | 250 (33%) · 350 (33%) · 150 (33%) | the open hand is just at the bread, not touching or pushing it |
| 5 | `grasp the bread` | System1 | 50 (75%) · 75 (14%) · 100 (6%) | the fingers are closed around the bread (`state().holding`, the wrist picture) |
| 6 | `lift the bread out of the cabinet` | System1 | 50 (53%) · 75 (23%) · 100 (11%) | the bread is clear of what it stood on, still in the fingers |
| 7 | `carry the bread to the basket` | System1 | 50 (38%) · 75 (23%) · 100 (14%) | the bread is still held and near the basket - not yet in place: the next step puts it there |
| 8 | `lower the bread into the basket` | System1 | 50 (68%) · 75 (22%) · 100 (6%) | the bread is down inside the basket, still in the fingers |
| 9 | `release the bread` | System1 | 50 (89%) · 75 (11%) | the fingers are open and the bread stayed where it was set |
| 10 | `reach to the basket` | System1 | 75 (19%) · 50 (18%) · 100 (18%) | the open hand is just at the basket, not touching or pushing it |
| 11 | `grasp the basket` | System1 | 50 (80%) · 75 (12%) · 100 (4%) | the fingers are closed around the basket (`state().holding`, the wrist picture) |
| 12 | `lift the basket` | System1 | 50 (53%) · 75 (23%) · 100 (11%) | the basket is clear of what it stood on, still in the fingers |
| 13 | `search for the dining counter` | System1 | 50 (26%) · 75 (25%) · 100 (16%) | the dining counter is ahead of the base, in view of the cameras |
| 14 | `go to the dining counter` | System1 | 50 (62%) · 75 (18%) · 100 (9%) | the dining counter is ahead of the base, in view of the cameras |
| 15 | `lower the basket to the dining counter` | System1 | 50 (68%) · 75 (22%) · 100 (6%) | the basket is down on the dining counter, still in the fingers |
| 16 | `release the dining counter` | System1 | 50 (87%) · 75 (11%) · 100 (2%) | the fingers are open and the dining counter stayed where it was set |

If a step goes wrong:

- `reach to the cabinet door handle` stopped partway: `continue to reach to the cabinet door handle`
- `grasp the cabinet door handle` missed or slipped: open the fingers, then `grasp the cabinet door handle again`
- `pull the cabinet door open` stopped partway: `continue to pull the cabinet door open`
- `lift the bread out of the cabinet` stopped partway: `continue to lift the bread out of the cabinet`
- `carry the bread to the basket` stopped partway: `continue to carry the bread to the basket`
- `lower the bread into the basket` stopped partway: `continue to lower the bread into the basket`
- `search for the dining counter` stopped partway: `continue to search for the dining counter`
- `go to the dining counter` stopped partway: `continue to go to the dining counter`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the cabinet door handle, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach to the cabinet door handle", "code": "print(robot.s1(est_len=75))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len options, most probable first):

- reach: `reach for the bread` (50/75/100), `reach to the bread` (50/75/100), `reach to the cabinet door handle` (75/125/100), `reach to the cabinet door` (75/125/100), `reach toward the bread` (50/75/125)
- grasp: `grasp the bread` (50/75/100), `grasp the cabinet door handle` (50/100/125), `grasp the bread on the right` (50/75), `grasp the bread on the left` (50/75), `grasp the bread flat` (50/75)
- pull: `pull the cabinet door open` (200/150/175), `pull the pan out of the cabinet` (75/100/200), `pull the shaker out of the cabinet` (75/50/100), `pull the bowl out of the cabinet` (50/100/75), `pull the kettle out of the cabinet` (125/150/100)
- push: `push the cabinet door closed` (100/75/125), `push the cabinet right door closed` (75/100/150), `push the cabinet left door closed` (75/50/100), `push the cabinet door the rest of the way open` (50/75/125), `close the cabinet door` (75/125/175)
- lift: `lift the bowl out of the cabinet` (50/75/100), `lift the bread` (50), `lift the shaker out of the cabinet` (50/75/100), `lift the kettle out of the cabinet` (100/75/150), `lift the liquor out of the cabinet` (75/175/100)
- carry: `carry the bread to the cutting board` (50/175/75), `carry the bread to the plate` (50/75/100), `carry the bread to the bowl` (50/75/125), `carry the bar soap into the cabinet` (125/100/75), `carry the bread to the plate on the counter` (50/75/100)
- lower / release: `release the bread on the cutting board` (50/75/125), `release the shaker in the cabinet` (50/75), `release the bowl in the cabinet` (50/100/75), `release the condiment bottle in the cabinet` (50/75/100), `release the mug in the cabinet` (50/75/100)
- turn: `rotate the mug in the cabinet so the handle faces right` (50/75/100), `turn to face the cabinet` (50/75/100)
- press: `press against the cabinet doors` (50/75/100)
- retract: `retract the arm from the cabinet` (50/75/100), `retract the arm from the bread` (50/75/150), `retract the arm from the cabinet door` (50/100/125), `retract the arm from the dining counter` (50/75/125), `retract the cinnamon bottle from the cabinet` (50/75/100)
- navigate: `search for the dining counter` (50/75/100), `go to the dining counter` (50/75/100), `search for the cabinet` (75/100/50), `go to the tray on the dining counter` (50/75/100), `go to the cabinet` (50/75/100)
