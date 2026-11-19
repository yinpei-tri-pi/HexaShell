Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the toast in the toaster` | System1 | the open hand is just at the toast, not touching or pushing it |
| 2 | `grasp the toast` | you | the fingers are closed around the toast (`state().holding`, the wrist picture) |
| 3 | `lift the toast` | System1 | the toast is clear of what it stood on, still in the fingers |
| 4 | `carry the toast to the plate on the left` | System1 | the toast is still held and near the plate on the left - not yet in place: the next step puts it there |
| 5 | `lower the toast to the plate` | System1 | the toast is down on the plate, still in the fingers |
| 6 | `release the toast on the plate` | System1 | the fingers are open and the toast stayed where it was set |
| 7 | `retract the arm from the plate` | System1 | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach to the toast in the toaster` stopped partway: `continue to reach to the toast in the toaster`
- `lift the toast` stopped partway: `continue to lift the toast`
- `carry the toast to the plate on the left` stopped partway: `continue to carry the toast to the plate on the left`
- `lower the toast to the plate` stopped partway: `continue to lower the toast to the plate`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the toast in the toaster, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the toast in the toaster", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the toast in the toaster`, `reach toward the toast`, `reach to the toast`, `reach toward the toasted item`, `reach for the toast in the toaster`
- grasp: `grasp the toast`, `grasp the toasted item`, `close the gripper on the toasted item`
- lift: `lift the toast out of the toaster`, `lift the toasted item out of the toaster`, `lift the toasted item`, `lift the toast`, `lift the toasted item out of the toaster toward the plate`
- carry: `carry the toast to the plate`, `carry the toasted item to the plate`, `carry the toast to the left plate`, `carry the toast to the blue plate`, `carry the toast to the right plate`
- lower / release: `release the toast onto the plate`, `lower the toast to the plate`, `release the toast on the plate`, `release the toasted item`, `release the toasted item onto the plate`
- retract: `retract the arm`, `retract the arm from the plate`, `retract the arm away from the plate`, `retract the arm from the left plate`, `retract the arm from the plate on the left`
