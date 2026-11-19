Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `est_len` options: how long System1 took
for the step in its training, the three most probable lengths (control steps) with how often - pass
one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when
the thing is close.

| # | step | who | est_len options | check after it |
|---|---|---|---|---|
| 1 | `reach to the stand mixer head` | System1 | 50 (94%) · 75 (5%) · 100 (0%) | the open hand is just at the stand mixer head, not touching or pushing it |
| 2 | `push the stand mixer head open` | System1, check closely | 50 (79%) · 75 (18%) · 100 (3%) | the stand mixer head moved in |

If a step goes wrong:

- `reach to the stand mixer head` stopped partway: `continue to reach to the stand mixer head`
- `push the stand mixer head open` stopped partway: `continue to push the stand mixer head open`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the stand mixer head, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach to the stand mixer head", "code": "print(robot.s1(est_len=50))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len options, most probable first):

- reach: `reach to the stand mixer head` (50/75/100), `reach under the stand mixer head` (50), `reach toward the stand mixer head` (50), `reach above the stand mixer head` (50/75), `reach the stand mixer head` (75/50/100)
- pull: `open the stand mixer head` (50)
- push: `push the stand mixer head open` (50/75/100), `push the stand mixer head closed` (50), `push the stand mixer head down` (50), `push the stand mixer head down to close it` (50)
- retract: `retract the arm` (50/75/100), `retract the arm from the stand mixer` (50)
- navigate: `go to the stand mixer on the counter` (50/75/100), `search for the stand mixer on the counter` (150/100/175), `search for a stand mixer on the counter` (75/150/125), `search for a stand mixer on the kitchen island` (50/75/100), `go to the stand mixer on the kitchen island` (50/75/100)
