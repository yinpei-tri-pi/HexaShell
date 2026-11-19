Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `est_len` options: how long System1 took
for the step in its training, the three most probable lengths (control steps) with how often - pass
one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when
the thing is close.

| # | step | who | est_len options | check after it |
|---|---|---|---|---|
| 1 | `search for the shelves` | System1 | 75 (33%) · 200 (33%) · 300 (33%) | the shelves is ahead of the base, in view of the cameras |
| 2 | `go to the shelves` | System1 | 50 (100%) | the shelves is ahead of the base, in view of the cameras |

If a step goes wrong:

- `search for the shelves` stopped partway: `continue to search for the shelves`
- `go to the shelves` stopped partway: `continue to go to the shelves`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, search for the shelves, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "search for the shelves", "code": "print(robot.s1(est_len=75))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len options, most probable first):

- reach: `move the arm backward` (50/75/100), `move to the sink` (50/100), `reach toward the stand mixer` (75/50/100), `move close to the sink` (50/75/100), `move the arm back` (50/75/100)
- lift: `raise the arm` (50)
- lower / release: `lower the arm` (50/75/100), `lower the arm to a resting position` (50/75/100)
- retract: `retract the arm` (50/75/100), `retract the arm to prepare to navigate` (50/75), `retract the arm slightly` (50/100/75), `retract the arm from the microwave` (50/75/100), `retract the arm from the fridge` (50/75/100)
- navigate: `go to the stove` (50/75/100), `search for the stove` (50/75/125), `go to the fridge` (50/75/100), `search for the fridge` (75/50/100), `search for the sink` (100/75/50)
