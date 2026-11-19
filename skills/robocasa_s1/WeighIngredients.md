System1 has not done this task as a whole; it knows each of its steps from other tasks.

Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `est_len` options: how long System1 took
for the step in its training, the three most probable lengths (control steps) with how often - pass
one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when
the thing is close.

| # | step | who | est_len options | check after it |
|---|---|---|---|---|
| 1 | `reach to the jam` | System1 | 150 (21%) · 125 (21%) · 100 (13%) | the open hand is just at the jam, not touching or pushing it |
| 2 | `grasp the jam` | System1 | 50 (83%) · 75 (14%) · 100 (2%) | the fingers are closed around the jam (`state().holding`, the wrist picture) |
| 3 | `carry the jam to the digital scale` | System1 | 50 (38%) · 75 (23%) · 100 (14%) | the jam is still held and near the digital scale - not yet in place: the next step puts it there |
| 4 | `lower the jam onto the digital scale` | System1 | 50 (68%) · 75 (22%) · 100 (6%) | the jam is down on the digital scale, still in the fingers |
| 5 | `release the jam` | System1 | 50 (81%) · 75 (19%) | the fingers are open and the jam stayed where it was set |
| 6 | `retract the arm from the digital scale` | System1 | 75 (43%) · 50 (37%) · 100 (12%) | the hand is clear of the fixture, nothing came with it |
| 7 | `reach to the right cabinet door` | System1 | 100 (20%) · 75 (17%) · 125 (14%) | the open hand is just at the right cabinet door, not touching or pushing it |
| 8 | `push the right cabinet door closed` | System1 | 75 (38%) · 100 (20%) · 50 (19%) | the right cabinet door is fully shut, no gap |
| 9 | `retract the arm from the right cabinet door` | System1 | 50 (51%) · 75 (23%) · 100 (16%) | the hand is clear of the fixture, nothing came with it |
| 10 | `reach to the left cabinet door` | System1 | 100 (19%) · 75 (17%) · 125 (15%) | the open hand is just at the left cabinet door, not touching or pushing it |
| 11 | `push the left cabinet door closed` | you |  | the left cabinet door is fully shut, no gap |

If a step goes wrong:

- `reach to the jam` stopped partway: `continue to reach to the jam`
- `grasp the jam` missed or slipped: open the fingers, then `grasp the jam again`
- `carry the jam to the digital scale` stopped partway: `continue to carry the jam to the digital scale`
- `lower the jam onto the digital scale` stopped partway: `continue to lower the jam onto the digital scale`
- `push the right cabinet door closed` left a gap (the door not latched): one System1 try with `press the right cabinet door firmly closed`, then finish it yourself
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the jam, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach to the jam", "code": "print(robot.s1(est_len=150))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len options, most probable first):

- reach: `reach to the right cabinet door handle` (100/125/75), `reach to the left cabinet door handle` (100/125/75), `reach to the left cabinet door` (100/75/125), `reach to the right cabinet door` (100/75/125), `reach for the left cabinet door` (125/100/75)
- grasp: `grasp the right cabinet door handle` (50/75/100), `grasp the left cabinet door handle` (50/75/100), `grasp the fish on the digital scale` (50/75/100), `grasp the drumstick on the digital scale` (50/75/100), `grasp the steak on the digital scale` (50/75/100)
- pull: `pull the right cabinet door open` (200/150/125), `pull the left cabinet door open` (200/150/175), `pull the right cabinet door closed` (100/150/75), `pull the left cabinet door closed` (50/75/125), `pull the left cabinet door wider` (50/75/125)
- push: `push the left cabinet door closed` (75/50/100), `push the right cabinet door closed` (75/100/50), `push the left cabinet door the rest of the way open` (50/75/100), `push the right cabinet door the rest of the way open` (50/75/100), `close the left cabinet door` (125/100/75)
- lift: `lift the steak off the digital scale` (50/75), `lift the fish off the digital scale` (50), `lift the chicken drumstick off the digital scale` (50/75), `lift the fish from the digital scale` (50), `lift the yogurt` (50/75)
- carry: `carry the steak to the digital scale` (50/125/75), `carry the fish to the digital scale` (50/75/125), `carry the chicken drumstick to the digital scale` (50/75), `carry the fish to the digital scale on the counter` (50/125), `carry the steak to the digital scale on the counter` (50)
- lower / release: `release the steak onto the digital scale` (50/75), `release the fish onto the digital scale` (50), `release the chicken drumstick onto the digital scale` (50/75), `release the fish onto the digital scale on the counter` (75/50), `release the chicken drumstick on the digital scale` (50)
- turn: `turn to face the digital scale` (50/75/100)
- retract: `retract the arm from the right cabinet door` (50/75/100), `retract the arm from the left cabinet door` (50/75/100), `retract the arm from the digital scale` (75/50/100), `retract from the right cabinet door` (50/75/125), `retract from the left cabinet door` (50/100/150)
- navigate: `go to the digital scale on the counter` (50/75/100), `search for the digital scale on the counter` (50/75/100), `go to the left cabinet door` (50/125/75), `go to the right cabinet door` (50/175/100), `search for the left cabinet door` (50/75)
