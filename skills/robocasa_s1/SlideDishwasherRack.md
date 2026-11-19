Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `est_len` options: how long System1 took
for the step in its training, the three most probable lengths (control steps) with how often - pass
one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when
the thing is close.

| # | step | who | est_len options | check after it |
|---|---|---|---|---|
| 1 | `reach to the top dishwasher rack` | System1 | 125 (31%) · 100 (24%) · 150 (20%) | the open hand is just at the top dishwasher rack, not touching or pushing it |
| 2 | `push the rack into the dishwasher` | System1, check closely | 50 (47%) · 75 (42%) · 100 (5%) | the rack moved in |

If a step goes wrong:

- `reach to the top dishwasher rack` stopped partway: `continue to reach to the top dishwasher rack`
- `push the rack into the dishwasher` stopped partway: finish it yourself (System1 seldom finishes it from there)
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the top dishwasher rack, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach to the top dishwasher rack", "code": "print(robot.s1(est_len=125))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len options, most probable first):

- reach: `reach to the dishwasher door handle` (75/100/125), `reach to the top dishwasher rack` (125/100/150), `reach for the dishwasher door handle` (75/100/150), `reach to the dishwasher door` (75/100/175), `reach toward the dishwasher door handle` (50/75/100)
- grasp: `grasp the dishwasher door handle` (50/100/125), `hook the top dishwasher rack` (50/75), `grasp the rack` (50/100), `hook the dishwasher door handle` (50/150), `grasp the top dishwasher rack` (50)
- pull: `pull the dishwasher door open` (50/75/100), `pull the rack out` (50/75/125), `pull the top dishwasher rack out` (50/75/125), `pull the rack outwards` (50/100/75), `pull the rack backward` (50/75)
- push: `push the dishwasher door closed` (75/50/100), `push the rack into the toaster oven` (50/75/125), `push the rack in` (50/75), `push the top dishwasher rack in` (50/75/100), `push the rack into the dishwasher` (50/75/100)
- lift: `lift the cake off the rack` (50/75), `lift the fish off the rack` (50/75/100)
- carry: `carry the cup to the dishwasher` (125/100/75), `carry the bowl to the dishwasher` (50/100/75), `carry the bowl to the cup in the dishwasher` (75/125/50), `carry the cup to the dishwasher rack` (100/75/125), `carry the bowl to the dishwasher rack` (75/50/100)
- lower / release: `release the cup in the dishwasher` (50), `release the rack` (50/75), `release the bagel onto the rack` (50), `release the baguette onto the rack` (50), `release the cup in the dishwasher rack` (50)
- turn: `rotate to face the dishwasher` (50/75/100), `rotate left to face the dishwasher` (50/75/100), `turn to face the dishwasher` (50/75/100)
- retract: `retract the arm from the rack` (50/75/100), `retract the arm from the dishwasher` (50/75/125), `retract the arm from the dishwasher rack` (75/50/125), `retract from the rack` (50/100/125), `retract the arm from the rack of the oven` (50)
- navigate: `go to the dishwasher` (50/75/100), `search for the dishwasher` (75/50/125), `reposition the base to face the dishwasher` (50/75/100), `go to the dishwasher under the counter` (50/75/125), `search for the dishwasher under the counter` (50/75/125)
