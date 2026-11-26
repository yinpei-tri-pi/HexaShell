Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the right drawer handle` | System1 | the open hand is at the handle of the top drawer right beside the base, not one nearly ahead of it |
| 2 | `grasp the right drawer handle` | System1, check closely | the fingers are closed around the handle bar (`state().holding`, the wrist picture) |
| 3 | `pull the right drawer open` | System1 | the episode ends during the pull; out half its depth and still running: the wrong drawer (notes) |

If a step goes wrong:

- `reach to the right drawer handle` went to a drawer nearly ahead of the base: `reach to the left drawer handle` if one stands right beside the base there
- `reach to the right drawer handle` stopped partway: `continue to reach to the right drawer handle`
- `grasp the right drawer handle` missed: open the fingers, then `grasp the right drawer handle again`
- `pull the right drawer open` let go with the drawer partway out: grasp it yourself, pull with the base (notes, Flow 2)
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the right drawer handle, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the right drawer handle", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the right drawer handle`, `reach to the left drawer handle`, `reach for the right drawer handle`, `reach for the left drawer handle`
- grasp: `grasp the right drawer handle`, `grasp the left drawer handle`
- pull: `pull the right drawer open`, `pull the left drawer open`, `pull the drawer open`, `pull the right drawer further open`
- navigate: `reposition the base to align with the right drawer`
