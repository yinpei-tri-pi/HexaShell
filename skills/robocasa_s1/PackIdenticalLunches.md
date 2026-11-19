Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach for the lime on the right` | System1 | the open hand is just at the lime, not touching or pushing it |
| 2 | `grasp the lime` | System1 | the fingers are closed around the lime (`state().holding`, the wrist picture) |
| 3 | `lift the lime` | System1 | the lime is clear of what it stood on, still in the fingers |
| 4 | `search for the tupperwares on the counter` | System1 | the tupperwares is ahead of the base, in view of the cameras |
| 5 | `go to the tupperwares on the counter` | System1 | the tupperwares is ahead of the base, in view of the cameras |
| 6 | `carry the lime to the left tupperware` | System1 | the lime is still held and near the left tupperware - not yet in place: the next step puts it there |
| 7 | `lower the lime into the left tupperware` | System1 | the lime is down inside the left tupperware, still in the fingers |
| 8 | `release the lime` | System1 | the fingers are open and the lime stayed where it was set |
| 9 | `retract the arm from the left tupperware` | System1 | the hand is clear of the fixture, nothing came with it |
| 10 | `search for the fridge` | System1 | the fridge is ahead of the base, in view of the cameras |
| 11 | `go to the fridge` | System1 | the fridge is ahead of the base, in view of the cameras |
| 12 | `reach for the chicken drumstick on the left` | System1, check closely | the open hand is just at the chicken drumstick, not touching or pushing it |
| 13 | `grasp the chicken drumstick` | System1 | the fingers are closed around the chicken drumstick (`state().holding`, the wrist picture) |
| 14 | `retract the arm with the chicken drumstick` | System1 | the hand is clear of the fixture, nothing came with it |
| 15 | `search for the tupperwares on the counter` | System1 | the tupperwares is ahead of the base, in view of the cameras |
| 16 | `go to the tupperwares on the counter` | System1 | the tupperwares is ahead of the base, in view of the cameras |
| 17 | `carry the drumstick to the left tupperware` | System1 | the drumstick is still held and near the left tupperware - not yet in place: the next step puts it there |
| 18 | `lower the drumstick into the left tupperware` | System1 | the drumstick is down inside the left tupperware, still in the fingers |
| 19 | `release the drumstick` | System1 | the fingers are open and the drumstick stayed where it was set |
| 20 | `retract the arm` | System1 | the hand is clear of the fixture, nothing came with it |
| 21 | `search for the fridge` | System1 | the fridge is ahead of the base, in view of the cameras |
| 22 | `go to the fridge` | System1 | the fridge is ahead of the base, in view of the cameras |
| 23 | `reach for the remaining lime` | System1, often needs one `continue to` | the open hand is just at the remaining lime, not touching or pushing it |
| 24 | `grasp the lime` | System1 | the fingers are closed around the lime (`state().holding`, the wrist picture) |
| 25 | `lift the lime` | System1 | the lime is clear of what it stood on, still in the fingers |
| 26 | `search for the tupperwares on the counter` | System1 | the tupperwares is ahead of the base, in view of the cameras |
| 27 | `go to the tupperwares on the counter` | System1 | the tupperwares is ahead of the base, in view of the cameras |
| 28 | `carry the lime to the right tupperware` | System1, often needs one `continue to` | the lime is still held and near the right tupperware - not yet in place: the next step puts it there |
| 29 | `lower the lime into the right tupperware` | System1 | the lime is down inside the right tupperware, still in the fingers |
| 30 | `release the lime` | System1 | the fingers are open and the lime stayed where it was set |
| 31 | `retract the arm from the tupperware` | System1 | the hand is clear of the fixture, nothing came with it |
| 32 | `search for the fridge` | System1 | the fridge is ahead of the base, in view of the cameras |
| 33 | `go to the fridge` | System1 | the fridge is ahead of the base, in view of the cameras |
| 34 | `reach for the remaining chicken drumstick` | System1 | the open hand is just at the remaining chicken drumstick, not touching or pushing it |
| 35 | `grasp the chicken drumstick` | System1 | the fingers are closed around the chicken drumstick (`state().holding`, the wrist picture) |
| 36 | `retract the arm with the chicken drumstick` | System1 | the hand is clear of the fixture, nothing came with it |
| 37 | `search for the tupperwares on the counter` | System1 | the tupperwares is ahead of the base, in view of the cameras |
| 38 | `go to the tupperwares on the counter` | System1 | the tupperwares is ahead of the base, in view of the cameras |
| 39 | `carry the chicken drumstick to the right tupperware` | System1 | the chicken drumstick is still held and near the right tupperware - not yet in place: the next step puts it there |
| 40 | `lower the chicken drumstick into the right tupperware` | System1 | the chicken drumstick is down inside the right tupperware, still in the fingers |
| 41 | `release the chicken drumstick` | System1 | the fingers are open and the chicken drumstick stayed where it was set |
| 42 | `retract the arm from the right tupperware` | System1 | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach for the lime on the right` stopped partway: `continue to reach for the lime on the right`
- `grasp the lime` missed or slipped: open the fingers, then `grasp the lime again`
- `lift the lime` stopped partway: `continue to lift the lime`
- `search for the tupperwares on the counter` stopped partway: `continue to search for the tupperwares on the counter`
- `go to the tupperwares on the counter` stopped partway: `continue to go to the tupperwares on the counter`
- `carry the lime to the left tupperware` stopped partway: `continue to carry the lime to the left tupperware`
- `lower the lime into the left tupperware` stopped partway: `continue to lower the lime into the left tupperware`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the lime on the right, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach for the lime on the right", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach for the fish on the right`, `reach for the chicken drumstick on the right`, `reach for the fish on the left`, `reach for the chicken drumstick on the left`, `reach to the fish on the right`
- grasp: `grasp the fish`, `grasp the chicken drumstick`, `grasp the tomato`, `grasp the steak`, `grasp the lime`
- pull: `pull the chicken drumstick out of the fridge`, `pull the tomato out of the fridge`, `pull the squash out of the fridge`, `pull the fish out`, `pull the carrot out`
- push: `push the right fridge door open`, `push the right fridge door`
- lift: `lift the fish`, `lift the chicken drumstick`, `lift the steak`, `lift the onion out of the fridge`, `lift the chicken drumstick out of the fridge`
- carry: `carry the fish to the left tupperware`, `carry the fish to the right tupperware`, `carry the chicken drumstick to the right tupperware`, `carry the chicken drumstick to the left tupperware`, `carry the steak to the tupperware on the left`
- lower / release: `release the fish`, `release the chicken drumstick`, `release the fish into the left tupperware`, `release the fish into the right tupperware`, `release the chicken drumstick into the tupperware on the left`
- turn: `turn to face the fridge`
- retract: `retract the arm`, `retract the arm from the tupperware`, `retract the arm from the left tupperware`, `retract the arm from the right tupperware`, `retract the arm with the fish`
- navigate: `go to the tupperware on the counter`, `search for the fridge`, `go to the fridge`, `search for the tupperware on the counter`, `search for a tupperware on the counter`
