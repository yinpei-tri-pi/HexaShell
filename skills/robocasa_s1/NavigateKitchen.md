Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `search for the shelves` | System1 | the shelves is ahead of the base, in view of the cameras |
| 2 | `go to the shelves` | System1 | the shelves is ahead of the base, in view of the cameras |

If a step goes wrong:

- `search for the shelves` stopped partway: `continue to search for the shelves`
- `go to the shelves` stopped partway: `continue to go to the shelves`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, search for the shelves, by System1: <why System1>", "judge": "task_begin", "subgoal": "search for the shelves", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `move the arm backward`, `move to the sink`, `reach toward the stand mixer`, `move close to the sink`, `move the arm back`
- lift: `raise the arm`
- lower / release: `lower the arm`, `lower the arm to a resting position`
- retract: `retract the arm`, `retract the arm to prepare to navigate`, `retract the arm slightly`, `retract the arm from the microwave`, `retract the arm from the fridge`
- navigate: `go to the stove`, `search for the stove`, `go to the fridge`, `search for the fridge`, `search for the sink`
