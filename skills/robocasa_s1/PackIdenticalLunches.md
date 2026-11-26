Steps, in System1's words. Do them in this order, adapting the words to what you see (the
task's own vegetable and meat for the lime and the drumstick); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach for the lime on the right` | System1 | the open hand at a lime (either), not pushing it |
| 2 | `grasp the lime` | System1 | closed around it (`state().holding`, the wrist picture) |
| 3 | `lift the lime` | System1 | clear of the shelf, still held |
| 4 | `search for the tupperwares on the counter` | System1 | both boxes in view |
| 5 | `go to the tupperwares on the counter` | System1 | the base faces the boxes, an arm's length back |
| 6 | `carry the lime to the left tupperware` | System1 | over a box - either, for the first lime |
| 7 | `lower the lime into the left tupperware` | System1 | down inside that box, still held |
| 8 | `release the lime` | System1 | open, the lime inside the box |
| 9 | `retract the arm from the left tupperware` | System1 | the hand clear, nothing came with it |
| 10 | `search for the fridge` | System1 | the open fridge in view |
| 11 | `go to the fridge` | System1 | the base faces the shelves, an arm's length back |
| 12 | `reach for the chicken drumstick on the left` | System1, check closely | the open hand at a drumstick (either), not at another food |
| 13 | `grasp the chicken drumstick` | System1, check closely | closed across its thick part, not its thin bone end (the wrist picture) |
| 14 | `retract the arm with the chicken drumstick` | System1 | out of the fridge, still held |
| 15 | `search for the tupperwares on the counter` | System1 | both boxes in view, still held |
| 16 | `go to the tupperwares on the counter` | System1 | the base faces the boxes, an arm's length back |
| 17 | `carry the drumstick to the left tupperware` | System1 | over a box - either, for the first drumstick |
| 18 | `lower the drumstick into the left tupperware` | System1 | down inside that box, still held |
| 19 | `release the drumstick` | System1 | open, the drumstick inside the box |
| 20 | `retract the arm` | System1 | the hand clear, nothing came with it |
| 21 | `search for the fridge` | System1 | the open fridge in view |
| 22 | `go to the fridge` | System1 | the base faces the shelves, an arm's length back |
| 23 | `reach for the remaining lime` | System1, often needs one `continue to` | the open hand at the lime, not pushing it |
| 24 | `grasp the lime` | System1 | closed around it |
| 25 | `lift the lime` | System1 | clear of the shelf, still held |
| 26 | `search for the tupperwares on the counter` | System1 | both boxes in view |
| 27 | `go to the tupperwares on the counter` | System1 | the base faces the box without a lime |
| 28 | `carry the lime to the right tupperware` | System1, often needs one `continue to` | over the box without a lime |
| 29 | `lower the lime into the right tupperware` | System1 | down inside that box, still held |
| 30 | `release the lime` | System1 | open, the lime inside the box |
| 31 | `retract the arm from the tupperware` | System1 | the hand clear, nothing came with it |
| 32 | `search for the fridge` | System1 | the open fridge in view |
| 33 | `go to the fridge` | System1 | the base faces the shelves, an arm's length back |
| 34 | `reach for the remaining chicken drumstick` | System1 | the open hand at the drumstick, not pushing it |
| 35 | `grasp the chicken drumstick` | System1, check closely | closed across its thick part, not its thin bone end |
| 36 | `retract the arm with the chicken drumstick` | System1 | out of the fridge, still held |
| 37 | `search for the tupperwares on the counter` | System1 | both boxes in view, still held |
| 38 | `go to the tupperwares on the counter` | System1 | the base faces the box without a drumstick |
| 39 | `carry the chicken drumstick to the right tupperware` | System1 | over the box without a drumstick |
| 40 | `lower the chicken drumstick into the right tupperware` | System1 | down inside that box, still held |
| 41 | `release the chicken drumstick` | System1 | open, the drumstick inside the box |
| 42 | `retract the arm from the right tupperware` | System1 | the hand clear; each box holds one of each |

If a step goes wrong:

- a reach, carry or lower stopped partway: `continue to <that step>`
- `grasp the lime` missed or slipped: open the fingers, then `grasp the lime again`
- System1 went to the other lime or drumstick, or took the first of a kind to the other box: keep it; only a box that already has that kind is wrong (then carry it across yourself)
- the drumstick closed on its thin bone end: while it lies on the shelf, open, move the open hand along it onto the thick part yourself, close, then `retract the arm with the chicken drumstick`
- the gap narrows a little at each step: usual, go on; much in one step: it is sliding out - put it down at once (into a box without that kind, or on the counter) and grasp it again
- your own grasp that System1 carries on: close it with `robot.gripper('close')`, not `'light'`
- `search for ...` or `go to ...` ran out its budget by the open fridge door: one `continue to`, then drive yourself (the task notes)
- a food fell on a counter, a shelf or the robot's base: grasp it yourself from above, then give System1 the next step
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the lime on the right, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach for the lime on the right", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach for the fish on the right`, `reach for the chicken drumstick on the right`, `reach for the fish on the left`, `reach for the chicken drumstick on the left`, `reach to the fish on the right`
- grasp: `grasp the fish`, `grasp the chicken drumstick`, `grasp the tomato`, `grasp the steak`, `grasp the lime`
- pull: `pull the chicken drumstick out of the fridge`, `pull the tomato out of the fridge`, `pull the squash out of the fridge`, `pull the fish out`, `pull the carrot out`
- lift: `lift the fish`, `lift the chicken drumstick`, `lift the steak`, `lift the onion out of the fridge`, `lift the chicken drumstick out of the fridge`
- carry: `carry the fish to the left tupperware`, `carry the fish to the right tupperware`, `carry the chicken drumstick to the right tupperware`, `carry the chicken drumstick to the left tupperware`, `carry the steak to the tupperware on the left`
- lower / release: `release the fish`, `release the chicken drumstick`, `release the fish into the left tupperware`, `release the fish into the right tupperware`, `release the chicken drumstick into the tupperware on the left`
- retract: `retract the arm`, `retract the arm from the tupperware`, `retract the arm from the left tupperware`, `retract the arm from the right tupperware`, `retract the arm with the fish`
- navigate: `go to the tupperware on the counter`, `search for the fridge`, `go to the fridge`, `search for the tupperware on the counter`, `search for a tupperware on the counter`
