Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach down to the squash` | System1 | the open hand is just above the squash in the open drawer, the fingers either side of it, not touching it |
| 2 | `grasp the squash` | System1 | the fingers are closed around the squash (`state().holding`, the wrist picture; a thin thing may read as closed fully: look) |
| 3 | `lift the squash out of the drawer` | System1 | the squash is up above the drawer's front, still in the fingers |
| 4 | `carry the squash to the fridge shelf` | System1 | the squash is still held, over the shelf just above the drawer and past its front edge - not yet down |
| 5 | `lower the squash onto the fridge shelf` | System1 | the squash is down on that shelf, well inside its front edge, still in the fingers |
| 6 | `release the squash` | System1 | the fingers are open and the squash rests on the shelf by itself |
| 7 | `retract the arm from the fridge shelf` | System1 | the hand is back out of the fridge, away from the squash; the doors still stand open |

If a step goes wrong:

- `reach down to the squash` stopped partway: `continue to reach down to the squash`
- the drawer is too little out for the hand to get down to the squash: `pull the fridge drawer further open` yourself (the hand inside against its front panel, no grasp, pulled straight out), then reach again
- `grasp the squash` missed or slipped: open the fingers, then `grasp the squash again`
- `lift the squash out of the drawer` stopped partway: `continue to lift the squash out of the drawer`
- `carry the squash to the fridge shelf` stopped partway: `continue to carry the squash to the fridge shelf`
- `lower the squash onto the fridge shelf` stopped partway: `continue to lower the squash onto the fridge shelf`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach down to the squash, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach down to the squash", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the drawer handle`, `reach down to the squash`, `reach to the fridge drawer handle`, `reach for the fridge drawer handle`, `reach down to the lime`
- grasp: `grasp the squash`, `grasp the tangerine`, `grasp the lime`, `grasp the peach`, `grasp the drawer handle`
- pull: `pull the drawer open`, `pull the drawer further open`, `pull the fridge drawer further open`, `pull the drawer wider`, `pull the fridge drawer open`
- push: `push the drawer closed`
- lift: `lift the mushroom out of the drawer`, `lift the squash out of the drawer`, `lift the carrot out of the drawer`, `lift the sweet potato out of the drawer`, `lift the banana`
- carry: `carry the squash to the fridge shelf`, `carry the avocado to the fridge shelf`, `carry the lime to the fridge shelf`, `carry the sweet potato to the fridge shelf`, `carry the mushroom to the fridge shelf`
- lower / release: `release the drawer handle`, `lower the lime onto the fridge shelf`, `lower the peach onto the fridge shelf`, `lower the orange onto the fridge shelf`, `release the fridge drawer handle`
- retract: `retract the arm from the fridge shelf`, `retract the arm`, `retract the arm from the shelf`, `retract the arm from the drawer`, `retract the arm from the fridge`
