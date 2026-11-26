Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the fridge door handle` | System1 | the open hand is at the fridge door's handle bar, not the freezer's (side by side: the right door is the fridge; "doors", two side by side: say `the right fridge door handle`) |
| 2 | `grasp the fridge door handle` | System1 | the fingers are closed around the bar (`state().holding`, the wrist picture) |
| 3 | `pull the fridge door open` | System1 | the door swung wide open, about square to the front or more; one door: done |
| 4 | `reach to the left fridge door handle` | System1 | "doors" only: the open hand is at the left door's handle, the right door still wide open |
| 5 | `grasp the left fridge door handle` | System1 | the fingers are closed around the left door's bar |
| 6 | `pull the left fridge door open` | System1 | both doors wide open |

If a step goes wrong:

- `reach to the fridge door handle` stopped partway: `continue to reach to the fridge door handle`
- `reach to the fridge door handle` went to the freezer's handle: a short move of your own to the fridge door's bar (same subgoal), then the grasp by System1
- `grasp the fridge door handle` missed or slipped: open the fingers, then `grasp the fridge door handle again`
- `pull the fridge door open` stopped partway: `continue to pull the fridge door open`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the fridge door handle, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the fridge door handle", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the left fridge door handle`, `reach to the right fridge door handle`, `reach to the fridge door handle`, `reach for the fridge door handle`, `reach for the left fridge door handle`
- grasp: `grasp the fridge door handle`, `grasp the left fridge door handle`, `grasp the right fridge door handle`, `grasp the handle`, `close the gripper on the fridge door handle`
- pull: `pull the left fridge door open`, `pull the right fridge door open`, `pull the fridge door open`, `pull the door open`
- push: `push the left fridge door the rest of the way open`, `push the right fridge door the rest of the way open`
- retract: `retract the arm slightly`
- navigate: `reposition the base`
