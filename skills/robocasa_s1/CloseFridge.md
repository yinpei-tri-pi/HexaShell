Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the fridge door handle` | System1 | the open hand is just at the fridge door handle, not touching or pushing it |
| 2 | `push the fridge door closed` | System1 | the fridge door is fully shut, no gap |

If a step goes wrong:

- `reach to the fridge door handle` stopped partway: `continue to reach to the fridge door handle`
- `push the fridge door closed` left a gap (the door not latched): one System1 try with `press the fridge door firmly closed`, then finish it yourself
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the fridge door handle, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the fridge door handle", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the left fridge door`, `reach to the right fridge door`, `reach to the fridge door`, `reach to the right fridge door handle`, `reach to the fridge door handle`
- grasp: `grasp the right fridge door handle`, `grasp the left fridge door handle`
- push: `push the right fridge door closed`, `push the left fridge door closed`, `push the fridge door closed`, `press the door firmly closed`, `press the fridge door firmly closed`
- retract: `retract the arm from the right fridge door`, `retract the arm from the right door`, `retract from the right fridge door`, `retract the arm from the left door`, `retract the arm from the left fridge door`
- navigate: `reposition the base`, `reposition the base to the right fridge door`, `reposition the base to align with the door`, `reposition the base to prepare to close the door`
