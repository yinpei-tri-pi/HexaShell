Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the kettle lid` | System1 | the open hand is at the top of the raised lid, on its outer face (the side away from the kettle's mouth), not over the open mouth |
| 2 | `push the kettle lid closed` | System1, check closely | the lid lies flat and shut on the kettle's mouth (the episode ends there); System1 may call it done with the lid still up |

If a step goes wrong:

- `reach to the kettle lid` stopped partway: `continue to reach to the kettle lid`
- `reach to the kettle lid` ended over the mouth or in front of the lid: move the open hand yourself to the lid's outer face near its top, then give System1 the push
- `push the kettle lid closed` left the lid up or part way: `push the kettle lid closed again` once, then push it down yourself
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the kettle lid, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the kettle lid", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the kettle lid`, `reach toward the kettle lid`, `reach for the kettle lid`, `reach towards the kettle lid`, `move to the kettle lid`
- grasp: `grasp the kettle lid`
- push: `push the kettle lid closed`, `push the lid closed`, `press the kettle lid firmly closed`, `press the lid to ensure it is closed`, `push the kettle lid down`
- lift: `lift the kettle lid`
- carry: `carry the kettle lid to the kettle`
- lower / release: `lower the kettle lid onto the kettle`
- press: `press the kettle lid button`, `press down on the kettle lid`
- retract: `retract from the kettle lid`, `retract the arm from the kettle lid`, `retract the arm from the kettle`
