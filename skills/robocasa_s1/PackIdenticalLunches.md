Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `est_len` options: how long System1 took
for the step in its training, the three most probable lengths (control steps) with how often - pass
one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when
the thing is close.

| # | step | who | est_len options | check after it |
|---|---|---|---|---|
| 1 | `reach for the lime on the right` | System1 | 75 (50%) · 100 (50%) | the open hand is just at the lime, not touching or pushing it |
| 2 | `grasp the lime` | System1 | 50 (80%) · 75 (13%) · 100 (4%) | the fingers are closed around the lime (`state().holding`, the wrist picture) |
| 3 | `lift the lime` | System1 | 50 (75%) · 75 (18%) · 125 (3%) | the lime is clear of what it stood on, still in the fingers |
| 4 | `search for the tupperwares on the counter` | System1 | 50 (36%) · 75 (28%) · 100 (15%) | the tupperwares is ahead of the base, in view of the cameras |
| 5 | `go to the tupperwares on the counter` | System1 | 50 (89%) · 75 (11%) | the tupperwares is ahead of the base, in view of the cameras |
| 6 | `carry the lime to the left tupperware` | System1 | 50 (38%) · 75 (23%) · 100 (14%) | the lime is still held and near the left tupperware - not yet in place: the next step puts it there |
| 7 | `lower the lime into the left tupperware` | System1 | 50 (68%) · 75 (22%) · 100 (6%) | the lime is down inside the left tupperware, still in the fingers |
| 8 | `release the lime` | System1 | 50 (91%) · 75 (9%) | the fingers are open and the lime stayed where it was set |
| 9 | `retract the arm from the left tupperware` | System1 | 50 (94%) · 75 (6%) | the hand is clear of the fixture, nothing came with it |
| 10 | `search for the fridge` | System1 | 75 (24%) · 50 (24%) · 100 (18%) | the fridge is ahead of the base, in view of the cameras |
| 11 | `go to the fridge` | System1 | 50 (58%) · 75 (20%) · 100 (11%) | the fridge is ahead of the base, in view of the cameras |
| 12 | `reach for the chicken drumstick on the left` | System1, check closely | 125 (33%) · 50 (22%) · 75 (22%) | the open hand is just at the chicken drumstick, not touching or pushing it |
| 13 | `grasp the chicken drumstick` | System1 | 50 (89%) · 75 (8%) · 100 (2%) | the fingers are closed around the chicken drumstick (`state().holding`, the wrist picture) |
| 14 | `retract the arm with the chicken drumstick` | System1 | 50 (68%) · 75 (21%) · 100 (6%) | the hand is clear of the fixture, nothing came with it |
| 15 | `search for the tupperwares on the counter` | System1 | 50 (36%) · 75 (28%) · 100 (15%) | the tupperwares is ahead of the base, in view of the cameras |
| 16 | `go to the tupperwares on the counter` | System1 | 50 (89%) · 75 (11%) | the tupperwares is ahead of the base, in view of the cameras |
| 17 | `carry the drumstick to the left tupperware` | System1 | 50 (38%) · 75 (23%) · 100 (14%) | the drumstick is still held and near the left tupperware - not yet in place: the next step puts it there |
| 18 | `lower the drumstick into the left tupperware` | System1 | 50 (68%) · 75 (22%) · 100 (6%) | the drumstick is down inside the left tupperware, still in the fingers |
| 19 | `release the drumstick` | System1 | 50 (87%) · 75 (11%) · 100 (2%) | the fingers are open and the drumstick stayed where it was set |
| 20 | `retract the arm` | System1 | 50 (82%) · 75 (12%) · 100 (4%) | the hand is clear of the fixture, nothing came with it |
| 21 | `search for the fridge` | System1 | 75 (24%) · 50 (24%) · 100 (18%) | the fridge is ahead of the base, in view of the cameras |
| 22 | `go to the fridge` | System1 | 50 (58%) · 75 (20%) · 100 (11%) | the fridge is ahead of the base, in view of the cameras |
| 23 | `reach for the remaining lime` | System1, often needs one `continue to` | 75 (19%) · 50 (18%) · 100 (18%) | the open hand is just at the remaining lime, not touching or pushing it |
| 24 | `grasp the lime` | System1 | 50 (80%) · 75 (13%) · 100 (4%) | the fingers are closed around the lime (`state().holding`, the wrist picture) |
| 25 | `lift the lime` | System1 | 50 (75%) · 75 (18%) · 125 (3%) | the lime is clear of what it stood on, still in the fingers |
| 26 | `search for the tupperwares on the counter` | System1 | 50 (36%) · 75 (28%) · 100 (15%) | the tupperwares is ahead of the base, in view of the cameras |
| 27 | `go to the tupperwares on the counter` | System1 | 50 (89%) · 75 (11%) | the tupperwares is ahead of the base, in view of the cameras |
| 28 | `carry the lime to the right tupperware` | System1, often needs one `continue to` | 50 (38%) · 75 (23%) · 100 (14%) | the lime is still held and near the right tupperware - not yet in place: the next step puts it there |
| 29 | `lower the lime into the right tupperware` | System1 | 50 (68%) · 75 (22%) · 100 (6%) | the lime is down inside the right tupperware, still in the fingers |
| 30 | `release the lime` | System1 | 50 (91%) · 75 (9%) | the fingers are open and the lime stayed where it was set |
| 31 | `retract the arm from the tupperware` | System1 | 50 (90%) · 75 (8%) · 100 (1%) | the hand is clear of the fixture, nothing came with it |
| 32 | `search for the fridge` | System1 | 75 (24%) · 50 (24%) · 100 (18%) | the fridge is ahead of the base, in view of the cameras |
| 33 | `go to the fridge` | System1 | 50 (58%) · 75 (20%) · 100 (11%) | the fridge is ahead of the base, in view of the cameras |
| 34 | `reach for the remaining chicken drumstick` | System1 | 100 (50%) · 75 (25%) · 50 (25%) | the open hand is just at the remaining chicken drumstick, not touching or pushing it |
| 35 | `grasp the chicken drumstick` | System1 | 50 (89%) · 75 (8%) · 100 (2%) | the fingers are closed around the chicken drumstick (`state().holding`, the wrist picture) |
| 36 | `retract the arm with the chicken drumstick` | System1 | 50 (68%) · 75 (21%) · 100 (6%) | the hand is clear of the fixture, nothing came with it |
| 37 | `search for the tupperwares on the counter` | System1 | 50 (36%) · 75 (28%) · 100 (15%) | the tupperwares is ahead of the base, in view of the cameras |
| 38 | `go to the tupperwares on the counter` | System1 | 50 (89%) · 75 (11%) | the tupperwares is ahead of the base, in view of the cameras |
| 39 | `carry the chicken drumstick to the right tupperware` | System1 | 50 (71%) · 75 (14%) · 100 (14%) | the chicken drumstick is still held and near the right tupperware - not yet in place: the next step puts it there |
| 40 | `lower the chicken drumstick into the right tupperware` | System1 | 50 (68%) · 75 (22%) · 100 (6%) | the chicken drumstick is down inside the right tupperware, still in the fingers |
| 41 | `release the chicken drumstick` | System1 | 50 (88%) · 75 (12%) | the fingers are open and the chicken drumstick stayed where it was set |
| 42 | `retract the arm from the right tupperware` | System1 | 50 (93%) · 75 (7%) | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach for the lime on the right` stopped partway: `continue to reach for the lime on the right`
- `grasp the lime` missed or slipped: open the fingers, then `grasp the lime again`
- `lift the lime` stopped partway: `continue to lift the lime`
- `search for the tupperwares on the counter` stopped partway: `continue to search for the tupperwares on the counter`
- `go to the tupperwares on the counter` stopped partway: `continue to go to the tupperwares on the counter`
- `carry the lime to the left tupperware` stopped partway: `continue to carry the lime to the left tupperware`
- `lower the lime into the left tupperware` stopped partway: `continue to lower the lime into the left tupperware`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the lime on the right, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach for the lime on the right", "code": "print(robot.s1(est_len=75))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len options, most probable first):

- reach: `reach for the fish on the right` (75/50/100), `reach for the chicken drumstick on the right` (75/100/125), `reach for the fish on the left` (75/50/100), `reach for the chicken drumstick on the left` (125/50/75), `reach to the fish on the right` (50/75/100)
- grasp: `grasp the fish` (50/75/100), `grasp the chicken drumstick` (50/75/100), `grasp the tomato` (50/75/100), `grasp the steak` (50/75/100), `grasp the lime` (50/75/100)
- pull: `pull the chicken drumstick out of the fridge` (50/75/100), `pull the tomato out of the fridge` (50/100/75), `pull the squash out of the fridge` (50/75), `pull the fish out` (50/75/125), `pull the carrot out` (50/75/125)
- push: `push the right fridge door open` (50/75/100), `push the right fridge door` (50/100)
- lift: `lift the fish` (50/75/100), `lift the chicken drumstick` (50/75/100), `lift the steak` (50/75/100), `lift the onion out of the fridge` (50/75), `lift the chicken drumstick out of the fridge` (50/100/75)
- carry: `carry the fish to the left tupperware` (50/75/150), `carry the fish to the right tupperware` (50/75/100), `carry the chicken drumstick to the right tupperware` (50/75/100), `carry the chicken drumstick to the left tupperware` (50/75), `carry the steak to the tupperware on the left` (50)
- lower / release: `release the fish` (50/75/100), `release the chicken drumstick` (50/75), `release the fish into the left tupperware` (50/75/100), `release the fish into the right tupperware` (50/75/100), `release the chicken drumstick into the tupperware on the left` (50/75/100)
- turn: `turn to face the fridge` (50/75/100)
- retract: `retract the arm` (50/75/100), `retract the arm from the tupperware` (50/75/100), `retract the arm from the left tupperware` (50/75), `retract the arm from the right tupperware` (50/75), `retract the arm with the fish` (50/75/100)
- navigate: `go to the tupperware on the counter` (50/75/100), `search for the fridge` (75/50/100), `go to the fridge` (50/75/100), `search for the tupperware on the counter` (50/75/100), `search for a tupperware on the counter` (50/75/100)
