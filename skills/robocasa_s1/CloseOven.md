Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reposition the base to the oven` | you | the base faces the open door square, its free edge a short way ahead (not far back), the whole door and its bar in the pictures; skip this step when the start pose already has the free edge just ahead |
| 2 | `reach to the oven door handle` | System1 | the open hand is at or just under the free edge by its handle bar, touching nothing else |
| 3 | `grasp the oven door handle` | System1, check closely | the fingers closed on the free edge or its bar, or closed right under the edge: either lets the push lift the door |
| 4 | `push the oven door closed` | System1, often needs one `continue to` | the door is up and flush with the oven front, no gap at its top |

If a step goes wrong:

- `reach to the oven door handle` stopped a few cm short of the edge: go on with `grasp the oven door handle`, which closes the gap; far short or above the door: `continue to reach to the oven door handle`
- `grasp the oven door handle` closed on nothing away from the edge: open the fingers, then `grasp the oven door handle again`
- `push the oven door closed` sent the hand up past the edge and the door stayed down: reach and grasp again before another push; never push from a hand that is not on or under the edge
- `push the oven door closed` left a gap at the top: one `continue to push the oven door closed`, then press it shut yourself (the notes say how)
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 2):

```json
{"thought": "<what the last step did>; next, reach to the oven door handle, by System1: <why System1>", "judge": "subgoal_complete", "subgoal": "reach to the oven door handle", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the oven door handle`, `reach for the oven door handle`, `reach to the oven door`, `reach toward the oven door handle`, `reach for the oven door`
- grasp: `grasp the oven door handle`, `close the gripper on the oven door handle`
- pull: `pull the oven door open`, `pull the oven door closed`
- push: `push the oven door closed`, `close the oven door`, `press the oven door firmly closed`, `push the oven door the rest of the way open`, `press the door firmly closed`
- lift: `lift the oven door to close it`
- retract: `retract the arm from the oven door`, `retract the arm`, `back the base up slightly to prepare to open the oven door`
- navigate: `reposition the base to face the oven door`, `reposition the base to align with the oven door`, `reposition the base to face the oven door handle`, `reposition the base to prepare to open the oven door`, `reposition the base to square up with the oven door`
