Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the microwave door handle` | System1 | the open hand is at the upright handle bar on the door's right edge, just left of the keypad, the bar between the fingers |
| 2 | `grasp the microwave door handle` | System1 | the fingers are closed around the bar (`state().holding`, the wrist picture) |
| 3 | `pull the microwave door open` | System1 | the door swung wide open to the left, about square to the front or more |

If a step goes wrong:

- `reach to the microwave door handle` stopped partway: `continue to reach to the microwave door handle`
- `grasp the microwave door handle` missed or slipped: open the fingers, then `grasp the microwave door handle again`
- `pull the microwave door open` stopped partway, the bar still held: `continue to pull the microwave door open`
- `pull the microwave door open` slipped off with the door part open: `push the microwave door the rest of the way open` yourself (the notes say how)
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the microwave door handle, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the microwave door handle", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the microwave door handle`, `reach for the microwave door handle`, `reach toward the microwave door handle`, `reach towards the microwave door handle`
- grasp: `grasp the microwave door handle`, `grasp the handle`
- pull: `pull the microwave door open`, `pull the right microwave door open`
- push: `push the microwave door the rest of the way open`
- retract: `back the base up`, `back up to prepare to open the door`, `back the base up slightly`, `back up to make room for the door`, `back the base up to adjust distance`
- navigate: `reposition the base`, `reposition the base to align with the microwave door handle`, `reposition the base right`, `back up the base`
