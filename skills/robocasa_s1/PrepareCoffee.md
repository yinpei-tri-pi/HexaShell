Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `est_len` options: how long System1 took
for the step in its training, the three most probable lengths (control steps) with how often - pass
one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when
the thing is close.

| # | step | who | est_len options | check after it |
|---|---|---|---|---|
| 1 | `reach to the mug in the cabinet` | System1 | 150 (32%) · 175 (30%) · 125 (16%) | the open hand is just at the mug, not touching or pushing it |
| 2 | `grasp the mug` | System1, check closely | 50 (74%) · 75 (9%) · 100 (7%) | the fingers are closed around the mug (`state().holding`, the wrist picture) |
| 3 | `pull the mug out of the cabinet` | System1 | 50 (37%) · 75 (37%) · 100 (11%) | the mug came out |
| 4 | `carry the mug to the coffee machine dispenser` | System1 | 50 (21%) · 200 (21%) · 250 (14%) | the mug is still held and near the coffee machine dispenser - not yet in place: the next step puts it there |
| 5 | `release the mug under the dispenser` | System1 | 50 (95%) · 100 (5%) | the fingers are open and the mug stayed where it was set |
| 6 | `reach to the coffee machine start button` | System1 once, then you | 50 (23%) · 75 (19%) · 100 (11%) | the hand is at the coffee machine start button, the one the task names - not a neighbouring one |
| 7 | `press the start button` | System1 once, then you | 50 (89%) · 75 (9%) · 100 (2%) | the one the task names changed: the pointer turned, the light or display changed, or water runs |
| 8 | `retract the arm` | System1, check closely | 50 (82%) · 75 (12%) · 100 (4%) | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach to the mug in the cabinet` stopped partway: `continue to reach to the mug in the cabinet`
- `grasp the mug` missed or slipped: open the fingers, then `grasp the mug again`
- `pull the mug out of the cabinet` stopped partway: `continue to pull the mug out of the cabinet`
- `carry the mug to the coffee machine dispenser` stopped partway: `continue to carry the mug to the coffee machine dispenser`
- `reach to the coffee machine start button` went to the wrong one or did not take: do it yourself, no retry with System1
- `press the start button` went to the wrong one or did not take: do it yourself, no retry with System1
- `retract the arm` stopped partway: finish it yourself (System1 seldom finishes it from there)
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the mug in the cabinet, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach to the mug in the cabinet", "code": "print(robot.s1(est_len=150))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len options, most probable first):

- reach: `reach to the coffee machine start button` (50/75/100), `reach to the mug in the cabinet` (150/175/125), `reach for the coffee machine start button` (50/75/125), `reach for the mug in the cabinet` (150/125/175), `reach to the mug` (125/150/100)
- grasp: `grasp the mug` (50/75/100), `grasp the red mug` (50/100/75), `grasp the green mug` (50/100/75)
- pull: `pull the mug out of the cabinet` (50/75/100), `pull the mug off the shelf` (50/100/75), `pull the mug back from the shelf` (50/75/125), `pull the red mug out of the cabinet` (50/75/125)
- push: `push the start button` (50/75/100)
- lift: `lift the mug out of the cabinet` (75/50/150), `lift the mug off the shelf` (75/50/100), `lift the mug clear of the cabinet` (50/75/100), `lift the red mug off the shelf` (50/75/100), `lift the mug` (50/75/100)
- carry: `carry the mug to the coffee machine dispenser` (50/200/250), `carry the mug under the coffee machine dispenser` (200/50/175), `carry the mug to the coffee machine` (200/250/150), `carry the red mug to the coffee machine dispenser` (250/50/200), `carry the mug down toward the coffee machine dispenser` (125/100/250)
- lower / release: `release the mug under the coffee machine dispenser` (50/75/200), `release the mug` (50/75/100), `release the mug under the dispenser` (50/100), `lower the mug under the coffee machine dispenser` (50/125/150), `release the red mug under the dispenser` (50/75/100)
- press: `press the coffee machine start button` (50/75/100), `press the start button` (50/75/100), `press the start button on the coffee machine` (50/75/100)
- retract: `retract the arm` (50/75/100), `retract the arm from the coffee machine` (50/75), `retract the arm from the mug` (50/75/125), `retract the arm from the coffee machine start button` (50), `retract the arm from the green mug under the coffee machine dispenser` (50/75/100)
- navigate: `search for the coffee machine on the counter` (75/125/100), `go to the coffee machine on the counter` (50/75/100), `go to the coffee machine` (50/75/100)
