Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `est_len` options: how long System1 took
for the step in its training, the three most probable lengths (control steps) with how often - pass
one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when
the thing is close.

| # | step | who | est_len options | check after it |
|---|---|---|---|---|
| 1 | `adjust the base to face the drawer` | System1 | 50 (68%) · 75 (20%) · 125 (5%) | it did what the words say |
| 2 | `reach to the drawer handle` | System1 | 50 (20%) · 75 (15%) · 100 (15%) | the open hand is just at the drawer handle, not touching or pushing it |
| 3 | `pull the drawer open` | System1 | 50 (67%) · 75 (21%) · 100 (7%) | the drawer is open wide |
| 4 | `reach to the knife in the drawer` | System1 | 100 (26%) · 75 (16%) · 200 (12%) | the open hand is just at the knife, not touching or pushing it |
| 5 | `grasp the knife` | System1 | 50 (90%) · 75 (8%) · 100 (2%) | the fingers are closed around the knife (`state().holding`, the wrist picture) |
| 6 | `lift the knife out of the drawer` | System1 | 75 (44%) · 50 (30%) · 100 (12%) | the knife is clear of what it stood on, still in the fingers |
| 7 | `go to the cutting board` | System1 | 50 (75%) · 75 (22%) · 150 (3%) | the cutting board is ahead of the base, in view of the cameras |
| 8 | `lower the knife to the cutting board` | System1 | 50 (92%) · 75 (8%) | the knife is down on the cutting board, still in the fingers |
| 9 | `release the knife` | System1 | 50 (89%) · 75 (9%) · 100 (1%) | the fingers are open and the knife stayed where it was set |
| 10 | `retract the arm` | System1 | 50 (82%) · 75 (12%) · 100 (4%) | the hand is clear of the fixture, nothing came with it |
| 11 | `go to the plate with the meat` | System1 | 50 (67%) · 125 (33%) | the plate is ahead of the base, in view of the cameras |
| 12 | `reach to the meat` | System1 | 125 (25%) · 50 (25%) · 75 (25%) | the open hand is just at the meat, not touching or pushing it |
| 13 | `grasp the meat` | System1 | 50 (85%) · 75 (9%) · 100 (5%) | the fingers are closed around the meat (`state().holding`, the wrist picture) |
| 14 | `lift the meat` | System1 | 50 (85%) · 75 (15%) | the meat is clear of what it stood on, still in the fingers |
| 15 | `go back to the cutting board` | System1 | 50 (58%) · 75 (33%) · 100 (8%) | the cutting board is ahead of the base, in view of the cameras |
| 16 | `lower the meat onto the cutting board` | System1 | 50 (68%) · 75 (22%) · 100 (6%) | the meat is down on the cutting board, still in the fingers |
| 17 | `release the meat` | System1 | 50 (100%) | the fingers are open and the meat stayed where it was set |
| 18 | `retract the arm` | System1 | 50 (82%) · 75 (12%) · 100 (4%) | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach to the drawer handle` stopped partway: `continue to reach to the drawer handle`
- `pull the drawer open` stopped partway: `continue to pull the drawer open`
- `grasp the knife` missed or slipped: open the fingers, then `grasp the knife again`
- `lift the knife out of the drawer` stopped partway: `continue to lift the knife out of the drawer`
- `go to the cutting board` stopped partway: `continue to go to the cutting board`
- `lower the knife to the cutting board` stopped partway: `continue to lower the knife to the cutting board`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, adjust the base to face the drawer, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "adjust the base to face the drawer", "code": "print(robot.s1(est_len=50))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len options, most probable first):

- reach: `reach to the drawer handle` (50/75/100), `reach to the meat on the plate` (100/75/50), `reach to the knife in the drawer` (100/75/200), `reach to the knife` (75/50/125), `reach to the fish on the plate` (100/75/125)
- grasp: `grasp the knife` (50/75/100), `grasp the meat` (50/75/100), `grasp the fish` (50/75/100), `grasp the chicken drumstick` (50/75/100), `grasp the steak` (50/75/100)
- pull: `pull the drawer open` (50/75/100), `pull the drawer wider` (50/75/100), `pull the drawer further open` (50/75/100), `pull the drawer wider open` (50/75/100), `pull the drawer fully open` (50/75)
- push: `push the drawer closed` (75/50/100), `push the drawer closed with the base` (50/75/100)
- lift: `lift the knife out of the drawer` (75/50/100), `lift the knife` (50/75/100), `lift the meat off the plate` (50/75), `lift the meat` (50/75), `lift the fish off the plate` (50/75/100)
- carry: `carry the knife to the cutting board` (50/75/125), `carry the meat to the cutting board` (50/100/125), `carry the fish to the cutting board` (50/75/100), `carry the steak to the cutting board` (50/75/150), `carry the shrimp to the cutting board` (50/100/75)
- lower / release: `release the knife on the cutting board` (50/100/75), `release the knife` (50/75/100), `lower the knife to the cutting board` (50/75), `release the meat on the cutting board` (50/75), `release the knife onto the cutting board` (50)
- turn: `rotate to face the drawer` (50/75/100)
- retract: `retract the arm` (50/75/100), `retract the arm from the cutting board` (50/75/100), `retract the arm from the drawer handle` (50/75/100), `retract the arm from the knife` (50/75), `retract the arm away from the cutting board` (50/75)
- navigate: `go to the cutting board on the counter` (50/75/100), `search for the cutting board on the counter` (50/75/100), `reposition the base to face the drawer` (50/75/100), `go to the drawer` (50/75/100), `go back to the cutting board on the counter` (50/75/100)
