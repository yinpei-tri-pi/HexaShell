Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the oven rack` | System1, often needs one `continue to` | the open hand is just at the front bar (or front lip) of the rack the instruction names (say `top` or `bottom` when it does: `reach to the bottom oven rack`), down at its height, not pushing it |
| 2 | `push the oven rack in` | System1 | "in" only, straight after the reach: the rack is pushed right in, to its stop |
| 3 | `grasp the oven rack` | you | "out" only, instead of step 2: your own close with the bar or lip between the fingers, and `state().holding` |
| 4 | `pull the oven rack out` | System1, check closely | "out" only, holding the rack: it came right out toward the robot, to its stop |

If a step goes wrong:

- `reach to the oven rack` stopped high above the bar: `continue to reach to the oven rack`
- `push the oven rack in` stopped short after a push of usual length: `continue to push the oven rack in`
- `push the oven rack in` ran very long with the hand barely moved: no `continue to`; push it yourself from below the bar (the notes say how)
- "in": do not add a grasp step: System1's closes on the rack's wires missed and pushed it in part way
- "out": do not give System1 the grasp, nor the pull with an open hand: close the fingers on the bar or lip yourself first
- `pull the oven rack out` stopped short, still holding: drive the base straight back yourself
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the oven rack, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the oven rack", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the oven rack`, `reach to the top oven rack`, `reach to the bottom oven rack`, `reach the top oven rack`, `reach toward the top oven rack`
- grasp: `hook the top oven rack`, `hook the oven rack`, `grasp the oven rack`, `hook the bottom oven rack`, `grasp the top oven rack`
- pull: `pull the oven rack out`, `pull the top oven rack out`, `pull the bottom oven rack out`, `pull the oven rack backward`, `pull the rack out`
- push: `push the oven rack in`, `push the top oven rack in`, `push the bottom oven rack in`, `push the oven rack forward`, `push the oven rack inward`
- lower / release: `release the oven rack`
- press: `press against the oven rack`, `press down on the oven rack`
