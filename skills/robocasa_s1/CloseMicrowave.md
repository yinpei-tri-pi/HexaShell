Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the microwave door` | System1 | the open hand is at the open door's outside face near its free edge (the door stands out on the left), not between the door and the oven |
| 2 | `push the microwave door closed` | System1 | the door lies flat in the microwave front, no gap at its free edge |

If a step goes wrong:

- `reach to the microwave door` stopped partway: `continue to reach to the microwave door`
- `push the microwave door closed` left a gap: `continue to push the microwave door closed`, then finish it yourself (the notes say how)
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the microwave door, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the microwave door", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the microwave door`, `reach to the microwave door handle`, `reach toward the microwave door`, `reach for the microwave door`, `move to the microwave door`
- push: `push the microwave door closed`, `press the door firmly closed`, `press the door firmly shut`, `press the microwave door firmly shut`, `press the microwave door firmly closed`
- retract: `back the base up slightly`, `retract the arm from the microwave`, `back the base up`, `retract the arm slightly`, `retract the arm from inside the microwave`
- navigate: `back up the base`
