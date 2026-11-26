Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the left drawer` | System1 | the open hand is at the front of the drawer the instruction names (left or right: the one standing out on that side of the base), not the counter edge or the drawer below |
| 2 | `push the left drawer closed` | System1 | the drawer front is flush with the fronts beside it, no gap |

If a step goes wrong:

- `reach to the left drawer` stopped partway: `continue to reach to the left drawer`
- `push the left drawer closed` left a gap: `continue to push the left drawer closed`, then finish it yourself (the notes say how)
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the left drawer, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the left drawer", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the left drawer`, `reach to the right drawer`, `reach to the left drawer handle`, `reach to the right drawer handle`, `reach to the left drawer front`
- push: `push the left drawer closed`, `push the right drawer closed`, `push the drawer closed`, `press against the drawer to ensure it is fully closed`, `push the drawer fully closed`
- retract: `retract the arm`
- navigate: `search for an open drawer`, `go to the open drawer`
