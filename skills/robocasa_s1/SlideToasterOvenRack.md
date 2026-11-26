Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the toaster oven rack` | System1 | the open hand is just at the front rail or rim of the rack or tray the instruction names (`reach to the toaster oven top rack` when it says top), not pushing it in |
| 2 | `pull the rack out` | System1, check closely | "out" only: the rack or tray came right out toward the robot, to its stop |
| 3 | `push the rack into the toaster oven` | System1 | "in" only, instead of step 2: it is pushed right in, to its stop |

If a step goes wrong:

- `reach to the toaster oven rack` stopped partway: `continue to reach to the toaster oven rack`
- `pull the rack out` stopped short of its stop: one `continue to pull the rack out`, then (or at once if it lost it) hook the front rail or rim yourself and pull with the base
- `push the rack into the toaster oven` stopped partway: `continue to push the rack into the toaster oven`
- do not add a grasp step: System1's closes on the rail and the tray's rim missed and pushed it deeper
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the toaster oven rack, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the toaster oven rack", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the toaster oven rack`, `reach to the toaster oven top rack`, `reach toward the toaster oven rack`, `reach to the toaster oven bottom rack`, `reach toward the toaster oven tray`
- grasp: `grasp the toaster oven rack`, `grasp the rack`, `grasp the toaster oven top rack`, `hook the front edge of the rack`, `grasp the top rack`
- pull: `pull the rack out`, `pull the toaster oven rack out`, `pull the top rack out`, `pull the bottom rack out`, `pull the rack backward`
- push: `push the rack into the toaster oven`, `push the toaster oven rack in`, `push the toaster oven top rack in`, `push the tray into the toaster oven`, `push the toaster oven rack into the oven`
