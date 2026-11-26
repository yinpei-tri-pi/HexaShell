Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach towards the oil bottle` | System1 | the open hand is just at the oil bottle (a condiment, not the other item), not touching or pushing it |
| 2 | `grasp the oil bottle` | System1, check closely | the fingers are closed around the oil bottle's body or neck, a gap near its width (`state().holding`, the wrist picture) |
| 3 | `lift the oil bottle` | System1 | the oil bottle is clear of the counter, still in the fingers |
| 4 | `carry the oil bottle to the cabinet` | System1 | the oil bottle is still held, at the cabinet opening above the shelf - not yet in: the next step puts it there |
| 5 | `lower the oil bottle onto the cabinet shelf` | System1 | the oil bottle's bottom is on the shelf, wholly past its front edge, still in the fingers |
| 6 | `release the oil bottle in the cabinet` | System1 | the fingers are open and the oil bottle stands on the shelf |
| 7 | `retract the arm from the cabinet` | System1 | the hand is out of the cabinet, nothing came with it |
| 8 | `go to the pepper shaker on the counter` | you | the pepper shaker is nearly straight ahead within reach (skip this step when it already is) |
| 9 | `reach towards the pepper shaker` | System1 | the open hand is just at the pepper shaker, not touching or pushing it |
| 10 | `grasp the pepper shaker` | System1, check closely | the fingers are closed around the pepper shaker (`state().holding`, the wrist picture) |
| 11 | `lift the pepper shaker` | System1 | the pepper shaker is clear of the counter, still in the fingers |
| 12 | `carry the pepper shaker to the cabinet` | System1 | the pepper shaker is still held, at the opening beside the first one - not yet in: the next step puts it there |
| 13 | `lower the pepper shaker onto the cabinet shelf` | System1 | the pepper shaker's bottom is on the shelf, wholly past its front edge, still in the fingers |
| 14 | `release the pepper shaker in the cabinet` | System1 | the fingers are open and the pepper shaker stands on the shelf |
| 15 | `retract the arm from the cabinet` | System1 | the hand is out of the cabinet, nothing came with it |
| 16 | `go to the condiment bottle on the counter` | you | the condiment bottle is nearly straight ahead within reach (skip this step when it already is) |
| 17 | `reach towards the condiment bottle` | System1 | the open hand is just at the condiment bottle, not touching or pushing it |
| 18 | `grasp the condiment bottle` | System1, check closely | the fingers are closed around the condiment bottle (`state().holding`, the wrist picture) |
| 19 | `lift the condiment bottle` | System1 | the condiment bottle is clear of the counter, still in the fingers |
| 20 | `carry the condiment bottle to the cabinet` | System1 | the condiment bottle is still held, at the opening beside the others - not yet in: the next step puts it there |
| 21 | `lower the condiment bottle onto the cabinet shelf` | System1 | the condiment bottle's bottom is on the shelf, wholly past its front edge, still in the fingers |
| 22 | `release the condiment bottle in the cabinet` | System1 | the fingers are open and the condiment bottle stands on the shelf |
| 23 | `retract the arm from the cabinet` | System1 | the hand is well away from all four items, the fourth still on the counter |

If a step goes wrong:

- `reach towards the oil bottle` stopped partway: `continue to reach towards the oil bottle`
- `grasp the oil bottle` missed or slipped: open the fingers, then `grasp the oil bottle again`; a second miss, or an open door or an appliance right beside it: grasp it yourself (the notes)
- `lift the oil bottle` stopped partway: `continue to lift the oil bottle`
- `carry the oil bottle to the cabinet` stopped in front of the shelf: `continue to carry the oil bottle to the cabinet`; stopped at the shelf lip again: raise it a little yourself and drive the base closer
- `lower the oil bottle onto the cabinet shelf` stopped high: `continue to lower the oil bottle onto the cabinet shelf`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach towards the oil bottle, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach towards the oil bottle", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach for the pepper shaker`, `reach to the pepper shaker`, `reach toward the syrup bottle`, `reach toward the shaker`, `reach for the shaker`
- grasp: `grasp the pepper shaker`, `grasp the shaker`, `grasp the syrup bottle`, `grasp the condiment bottle`, `grasp the mustard bottle`
- pull: `open the empty gripper in the cabinet`
- push: `push the cabinet door closed`
- lift: `lift the shaker`, `lift the pepper shaker`, `lift the ketchup bottle`, `lift the condiment bottle`, `lift the salt shaker`
- carry: `carry the pepper shaker to the cabinet`, `carry the shaker to the cabinet`, `carry the pepper shaker into the cabinet`, `carry the mustard to the cabinet`, `carry the condiment bottle to the cabinet`
- lower / release: `release the shaker in the cabinet`, `release the pepper shaker in the cabinet`, `release the condiment bottle in the cabinet`, `release the mustard bottle in the cabinet`, `release the syrup bottle in the cabinet`
- retract: `retract the arm from the cabinet`, `retract the arm`, `retract the arm from the cabinet shelf`, `retract the arm from the left pepper shaker`, `retract the arm from the left cabinet`
- navigate: `go to the open cabinet`, `go to the salt shaker on the counter`, `go to the shaker on the counter`, `search for the open cabinet`, `go back to the open cabinet`
