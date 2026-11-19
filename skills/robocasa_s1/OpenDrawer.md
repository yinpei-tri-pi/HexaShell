Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the right drawer handle` | System1 | the open hand is just at the right drawer handle, not touching or pushing it |
| 2 | `grasp the right drawer handle` | System1, check closely | the fingers are closed around the right drawer handle (`state().holding`, the wrist picture) |
| 3 | `pull the right drawer open` | System1 | the right drawer is open wide |

If a step goes wrong:

- `reach to the right drawer handle` stopped partway: `continue to reach to the right drawer handle`
- `grasp the right drawer handle` missed or slipped: open the fingers, then `grasp the right drawer handle again`
- `pull the right drawer open` stopped partway: `continue to pull the right drawer open`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the right drawer handle, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the right drawer handle", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the right drawer handle`, `reach to the left drawer handle`, `reach to the right drawer`, `reach for the right drawer handle`, `reach for the left drawer handle`
- grasp: `grasp the right drawer handle`, `grasp the left drawer handle`, `grasp the handle`, `grasp the drawer handle`, `close the gripper on the handle`
- pull: `pull the right drawer open`, `pull the left drawer open`, `pull the drawer open`, `pull the right drawer further open`, `pull the right drawer wider`
- push: `push the right drawer closed`
- lift: `lift the straw out of the right drawer`
- lower / release: `release the right drawer handle`
- navigate: `reposition the base to align with the right drawer`, `go to the right drawer`, `rotate the base to align with the right drawer`
