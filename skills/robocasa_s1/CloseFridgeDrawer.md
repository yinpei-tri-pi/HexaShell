Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the fridge drawer` | System1 | the open hand is at the front wall of the drawer that stands out (the bin low in the fridge, behind the open doors), not on a shelf, a door bin or the freezer below |
| 2 | `push the fridge drawer closed` | System1 | the drawer front is back in line with the fridge's inner frame, no gap |

If a step goes wrong:

- `reach to the fridge drawer` stopped partway: `continue to reach to the fridge drawer`
- `push the fridge drawer closed` left a gap: `continue to push the fridge drawer closed`, then finish it yourself (the notes say how)
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the fridge drawer, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the fridge drawer", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the fridge drawer`, `reach to the front of the fridge drawer`, `reach down to the fridge drawer`, `reach the front of the fridge drawer`, `reach toward the fridge drawer`
- pull: `pull the arm back to clear the drawer`
- push: `push the fridge drawer closed`, `push the drawer closed`, `press the drawer firmly closed`, `push the drawer forward`, `push the fridge drawer inward`
- lower / release: `lower the arm to the drawer`
- press: `press the fridge drawer to seat it firmly`
