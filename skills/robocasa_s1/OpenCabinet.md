Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the cabinet door handle` | System1 | the open hand is just at the cabinet door handle, not touching or pushing it |
| 2 | `grasp the cabinet door handle` | System1, check closely | the fingers are closed around the cabinet door handle (`state().holding`, the wrist picture) |
| 3 | `pull the cabinet door open` | System1 | the cabinet door is open wide |

If a step goes wrong:

- `reach to the cabinet door handle` stopped partway: `continue to reach to the cabinet door handle`
- `grasp the cabinet door handle` missed or slipped: open the fingers, then `grasp the cabinet door handle again`
- `pull the cabinet door open` stopped partway: `continue to pull the cabinet door open`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the cabinet door handle, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the cabinet door handle", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the left cabinet door handle`, `reach to the right cabinet door handle`, `reach to the cabinet door handle`, `reach for the cabinet door handle`, `reach for the left cabinet door handle`
- grasp: `grasp the right cabinet door handle`, `grasp the left cabinet door handle`, `grasp the cabinet door handle`, `grasp the handle`
- pull: `pull the right cabinet door open`, `pull the left cabinet door open`, `pull the cabinet door open`, `pull the cabinet right door open`
- push: `push the left cabinet door the rest of the way open`, `push the right cabinet door the rest of the way open`, `push the cabinet door the rest of the way open`
- retract: `retract the arm slightly`
- navigate: `back up the base`
