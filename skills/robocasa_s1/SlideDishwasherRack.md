Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the top dishwasher rack` | System1 | the open hand is just at the top dishwasher rack, not touching or pushing it |
| 2 | `push the rack into the dishwasher` | System1, check closely | the rack moved in |

If a step goes wrong:

- `reach to the top dishwasher rack` stopped partway: `continue to reach to the top dishwasher rack`
- `push the rack into the dishwasher` stopped partway: finish it yourself (System1 seldom finishes it from there)
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the top dishwasher rack, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the top dishwasher rack", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the dishwasher door handle`, `reach to the top dishwasher rack`, `reach for the dishwasher door handle`, `reach to the dishwasher door`, `reach toward the dishwasher door handle`
- grasp: `grasp the dishwasher door handle`, `hook the top dishwasher rack`, `grasp the rack`, `hook the dishwasher door handle`, `grasp the top dishwasher rack`
- pull: `pull the dishwasher door open`, `pull the rack out`, `pull the top dishwasher rack out`, `pull the rack outwards`, `pull the rack backward`
- push: `push the dishwasher door closed`, `push the rack into the toaster oven`, `push the rack in`, `push the top dishwasher rack in`, `push the rack into the dishwasher`
- lift: `lift the cake off the rack`, `lift the fish off the rack`
- carry: `carry the cup to the dishwasher`, `carry the bowl to the dishwasher`, `carry the bowl to the cup in the dishwasher`, `carry the cup to the dishwasher rack`, `carry the bowl to the dishwasher rack`
- lower / release: `release the cup in the dishwasher`, `release the rack`, `release the bagel onto the rack`, `release the baguette onto the rack`, `release the cup in the dishwasher rack`
- turn: `rotate to face the dishwasher`, `rotate left to face the dishwasher`, `turn to face the dishwasher`
- retract: `retract the arm from the rack`, `retract the arm from the dishwasher`, `retract the arm from the dishwasher rack`, `retract from the rack`, `retract the arm from the rack of the oven`
- navigate: `go to the dishwasher`, `search for the dishwasher`, `reposition the base to face the dishwasher`, `go to the dishwasher under the counter`, `search for the dishwasher under the counter`
