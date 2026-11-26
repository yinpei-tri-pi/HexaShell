Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the left cabinet door` | System1 | the open hand is at the left door near its free edge, on the outside it will be pushed from, not inside the cabinet; one door only ("Close the cabinet door."): say `the cabinet door` and stop after step 2 |
| 2 | `push the left cabinet door closed` | System1 | the left door lies flat in the cabinet front, no gap at its free edge |
| 3 | `reach to the right cabinet door` | System1 | the open hand is at the right door near its free edge, on its outside; the left door still shut |
| 4 | `push the right cabinet door closed` | System1 | both doors flat in the front, no gap (the episode ends by itself once both are shut) |

If a step goes wrong:

- `reach to the left cabinet door` stopped partway: `continue to reach to the left cabinet door`
- `push the left cabinet door closed` left a gap: `continue to push the left cabinet door closed`, then finish it yourself (the notes say how)
- `reach to the right cabinet door` stopped partway: `continue to reach to the right cabinet door`
- `push the right cabinet door closed` left a gap: `continue to push the right cabinet door closed`, then finish it yourself
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the left cabinet door, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the left cabinet door", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the left cabinet door`, `reach to the right cabinet door`, `move to the right cabinet door`, `reach to the cabinet door`, `move to the left cabinet door`
- grasp: `grasp the left cabinet door handle`
- pull: `pull the door closed`
- push: `push the right cabinet door closed`, `push the left cabinet door closed`, `push the cabinet door closed`, `press against the doors to ensure they are closed`, `close the left cabinet door`
- retract: `retract from the left cabinet door`, `retract from the right cabinet door`, `retract the arm from the right cabinet door`, `retract the arm from the left cabinet door`, `retract the arm from the right door`
