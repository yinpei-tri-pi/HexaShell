System1 has not done this task as a whole; it knows each of its steps from other tasks.

Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the jam` | System1 | the open hand is just at the jam, not touching or pushing it |
| 2 | `grasp the jam` | System1 | the fingers are closed around the jam (`state().holding`, the wrist picture) |
| 3 | `carry the jam to the digital scale` | System1 | the jam is still held and near the digital scale - not yet in place: the next step puts it there |
| 4 | `lower the jam onto the digital scale` | System1 | the jam is down on the digital scale, still in the fingers |
| 5 | `release the jam` | System1 | the fingers are open and the jam stayed where it was set |
| 6 | `retract the arm from the digital scale` | System1 | the hand is clear of the fixture, nothing came with it |
| 7 | `reach to the right cabinet door` | System1 | the open hand is just at the right cabinet door, not touching or pushing it |
| 8 | `push the right cabinet door closed` | System1 | the right cabinet door is fully shut, no gap |
| 9 | `retract the arm from the right cabinet door` | System1 | the hand is clear of the fixture, nothing came with it |
| 10 | `reach to the left cabinet door` | System1 | the open hand is just at the left cabinet door, not touching or pushing it |
| 11 | `push the left cabinet door closed` | you | the left cabinet door is fully shut, no gap |

If a step goes wrong:

- `reach to the jam` stopped partway: `continue to reach to the jam`
- `grasp the jam` missed or slipped: open the fingers, then `grasp the jam again`
- `carry the jam to the digital scale` stopped partway: `continue to carry the jam to the digital scale`
- `lower the jam onto the digital scale` stopped partway: `continue to lower the jam onto the digital scale`
- `push the right cabinet door closed` left a gap (the door not latched): one System1 try with `press the right cabinet door firmly closed`, then finish it yourself
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the jam, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the jam", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the right cabinet door handle`, `reach to the left cabinet door handle`, `reach to the left cabinet door`, `reach to the right cabinet door`, `reach for the left cabinet door`
- grasp: `grasp the right cabinet door handle`, `grasp the left cabinet door handle`, `grasp the fish on the digital scale`, `grasp the drumstick on the digital scale`, `grasp the steak on the digital scale`
- pull: `pull the right cabinet door open`, `pull the left cabinet door open`, `pull the right cabinet door closed`, `pull the left cabinet door closed`, `pull the left cabinet door wider`
- push: `push the left cabinet door closed`, `push the right cabinet door closed`, `push the left cabinet door the rest of the way open`, `push the right cabinet door the rest of the way open`, `close the left cabinet door`
- lift: `lift the steak off the digital scale`, `lift the fish off the digital scale`, `lift the chicken drumstick off the digital scale`, `lift the fish from the digital scale`, `lift the yogurt`
- carry: `carry the steak to the digital scale`, `carry the fish to the digital scale`, `carry the chicken drumstick to the digital scale`, `carry the fish to the digital scale on the counter`, `carry the steak to the digital scale on the counter`
- lower / release: `release the steak onto the digital scale`, `release the fish onto the digital scale`, `release the chicken drumstick onto the digital scale`, `release the fish onto the digital scale on the counter`, `release the chicken drumstick on the digital scale`
- turn: `turn to face the digital scale`
- retract: `retract the arm from the right cabinet door`, `retract the arm from the left cabinet door`, `retract the arm from the digital scale`, `retract from the right cabinet door`, `retract from the left cabinet door`
- navigate: `go to the digital scale on the counter`, `search for the digital scale on the counter`, `go to the left cabinet door`, `go to the right cabinet door`, `search for the left cabinet door`
