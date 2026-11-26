Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the kettle button` | System1 once, then you | the hand is over the small round lid-release button on top of the handle, where the handle meets the lid - not the power switch low on the handle side |
| 2 | `press the kettle button` | System1 once, then you | the lid swings up by itself within a few steps (the episode ends when it is fully up); still shut: the press missed |
| 3 | `retract the arm` | System1 | only if still running, the lid stopped part way against the hand: the hand is clear of the kettle and of the lid's swing |

If a step goes wrong:

- `reach to the kettle button` went to the wrong one or did not take: do it yourself, no retry with System1
- `press the kettle button` did not open the lid (an open-handed press can straddle the button): press it yourself with the fingers closed, centred over the button, straight down - no retry with System1
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the kettle button, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the kettle button", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the kettle button`, `reach to the button on the electric kettle`, `reach for the kettle button`, `reach toward the kettle button`, `reach to the button on the kettle handle`
- push: `push the kettle button`, `push the button`
- press: `press the kettle button`, `press the button`, `press the button on the kettle handle`, `press the button on the kettle`, `press kettle button`
- retract: `retract the arm`, `retract the arm from the kettle`, `retract`, `retract from the kettle`
