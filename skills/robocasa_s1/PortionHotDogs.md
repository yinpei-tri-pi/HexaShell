System1 has not done this task as a whole; it knows each of its steps from other tasks.

Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `est_len` options: how long System1 took
for the step in its training, the three most probable lengths (control steps) with how often - pass
one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when
the thing is close.

| # | step | who | est_len options | check after it |
|---|---|---|---|---|
| 1 | `reach for the first sausage` | System1 | 75 (19%) · 50 (18%) · 100 (18%) | the open hand is just at the first sausage, not touching or pushing it |
| 2 | `grasp the first sausage` | System1, check closely | 50 (80%) · 75 (12%) · 100 (4%) | the fingers are closed around the first sausage (`state().holding`, the wrist picture) |
| 3 | `lift the first sausage` | System1 | 50 (53%) · 75 (23%) · 100 (11%) | the first sausage is clear of what it stood on, still in the fingers |
| 4 | `carry the first sausage to the left plate` | System1 | 50 (38%) · 75 (23%) · 100 (14%) | the first sausage is still held and near the left plate - not yet in place: the next step puts it there |
| 5 | `lower the first sausage onto the left plate` | System1 | 50 (68%) · 75 (22%) · 100 (6%) | the first sausage is down on the left plate, still in the fingers |
| 6 | `release the first sausage` | System1 | 50 (87%) · 75 (11%) · 100 (2%) | the fingers are open and the first sausage stayed where it was set |
| 7 | `reach to the first bun` | System1, check closely | 75 (19%) · 50 (18%) · 100 (18%) | the open hand is just at the first bun, not touching or pushing it |
| 8 | `grasp the first bun` | System1, check closely | 50 (80%) · 75 (12%) · 100 (4%) | the fingers are closed around the first bun (`state().holding`, the wrist picture) |
| 9 | `carry the first bun to the left plate` | System1 | 50 (38%) · 75 (23%) · 100 (14%) | the first bun is still held and near the left plate - not yet in place: the next step puts it there |
| 10 | `lower the first bun onto the left plate` | System1 | 50 (68%) · 75 (22%) · 100 (6%) | the first bun is down on the left plate, still in the fingers |
| 11 | `release the first bun` | System1 | 50 (87%) · 75 (11%) · 100 (2%) | the fingers are open and the first bun stayed where it was set |
| 12 | `reach for the second sausage` | System1, check closely | 75 (19%) · 50 (18%) · 100 (18%) | the open hand is just at the second sausage, not touching or pushing it |
| 13 | `grasp the second sausage` | System1, check closely | 50 (80%) · 75 (12%) · 100 (4%) | the fingers are closed around the second sausage (`state().holding`, the wrist picture) |
| 14 | `lift the second sausage` | System1 | 50 (53%) · 75 (23%) · 100 (11%) | the second sausage is clear of what it stood on, still in the fingers |
| 15 | `carry the second sausage to the right plate` | System1 | 50 (38%) · 75 (23%) · 100 (14%) | the second sausage is still held and near the right plate - not yet in place: the next step puts it there |
| 16 | `lower the second sausage onto the right plate` | System1 | 50 (68%) · 75 (22%) · 100 (6%) | the second sausage is down on the right plate, still in the fingers |
| 17 | `release the second sausage` | System1 | 50 (87%) · 75 (11%) · 100 (2%) | the fingers are open and the second sausage stayed where it was set |
| 18 | `reach to the second bun` | System1 | 75 (19%) · 50 (18%) · 100 (18%) | the open hand is just at the second bun, not touching or pushing it |
| 19 | `grasp the second bun` | System1 | 50 (80%) · 75 (12%) · 100 (4%) | the fingers are closed around the second bun (`state().holding`, the wrist picture) |
| 20 | `carry the second bun to the right plate` | System1 | 50 (38%) · 75 (23%) · 100 (14%) | the second bun is still held and near the right plate - not yet in place: the next step puts it there |
| 21 | `lower the second bun onto the right plate` | System1 | 50 (68%) · 75 (22%) · 100 (6%) | the second bun is down on the right plate, still in the fingers |
| 22 | `release the second bun` | System1 | 50 (87%) · 75 (11%) · 100 (2%) | the fingers are open and the second bun stayed where it was set |
| 23 | `retract the arm` | System1, check closely | 50 (82%) · 75 (12%) · 100 (4%) | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach for the first sausage` stopped partway: `continue to reach for the first sausage`
- `grasp the first sausage` missed or slipped: open the fingers, then `grasp the first sausage again`
- `lift the first sausage` stopped partway: `continue to lift the first sausage`
- `carry the first sausage to the left plate` stopped partway: `continue to carry the first sausage to the left plate`
- `lower the first sausage onto the left plate` stopped partway: `continue to lower the first sausage onto the left plate`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the first sausage, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach for the first sausage", "code": "print(robot.s1(est_len=75))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len options, most probable first):

- reach: `reach for the first dumpling on the right plate` (50/100/75), `reach for the first dumpling on the left plate` (75/50/150), `reach toward the bread on the left plate` (50/125/75), `reach for the second dumpling on the left plate` (50/75/100), `reach for the second dumpling on the right plate` (50/75/125)
- grasp: `grasp the bread on the left plate` (50), `grasp the bread on the right plate` (50/125/75), `grasp the steak on the right plate` (50/75/100), `grasp the first dumpling on the left plate` (50/75/100), `grasp the second dumpling on the left plate` (50/75/100)
- push: `push the plate on the left into place` (50/75/100), `push the plate on the left into position` (50/75/100)
- lift: `lift the steak clear of the right plate` (50/75/100), `lift the peach off the right plate` (50/75/100), `lift the pear off the right plate` (50/75/100), `lift the hot dog from the right plate` (50/75/100), `lift the sausage` (50/75/100)
- carry: `carry the yogurt to the left plate` (50/75), `carry the yogurt to the right plate` (50/75), `carry the yogurt container to the left plate` (50/175/75), `carry the yogurt container to the right plate` (50/150), `carry the second yogurt to the left plate` (50)
- lower / release: `release the yogurt container on the left plate` (50/75/100), `place the yogurt onto the left plate` (50/75/100), `place the second yogurt onto the left plate` (50/75/100), `place the fourth yogurt onto the right plate` (50/75/100), `place the yogurt on the left plate` (50/75/100)
- retract: `retract the arm from the right plate` (50/75/100), `retract the arm from the left plate` (50/75/100), `retract the arm` (50/75/100), `back the base up to prepare to reach the left plate` (50/75/100), `retract the arm from the plate on the left` (50/75)
- navigate: `go to the right plate on the counter` (50/75/100), `search for the right plate on the counter` (50/175/150), `go to the left plate on the counter` (50/75), `search for the left plate on the counter` (125/175/100), `go to the right plate on the table` (75/200)
