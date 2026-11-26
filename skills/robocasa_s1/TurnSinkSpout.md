Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the sink spout` | System1 once, then you | the open fingers are either side of the arched spout near its outlet (the wrist picture), not at the lever stick beside its tube |
| 2 | `grasp the sink spout` | System1 once, then you | the fingers hold the spout (`state().holding`, the wrist picture) |
| 3 | `turn the sink spout to the right` | System1 once, then you | the spout swung far over to the side the instruction names (say `to the left` when it does), near its stop - not just a little |

If a step goes wrong:

- `reach to the sink spout` stopped short of the spout or above it: move the open hand onto it yourself, a short move at the same angles, no retry with System1
- `grasp the sink spout` missed or slipped: grasp it yourself, no retry with System1
- `turn the sink spout to the right` swung it too little or the wrong way: swing it yourself, no retry with System1
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the sink spout, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the sink spout", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the sink spout`, `reach toward the sink spout`, `reach for the sink spout`, `reach to the right side of the sink spout`, `reach to the left side of the sink spout`
- grasp: `grasp the sink spout`
- pull: `pull the sink spout to the right`
- push: `push the sink spout to the left`, `push the sink spout to the right`, `push the spout to the right`, `push the sink spout left`
- turn: `turn the sink spout to the left`, `turn the sink spout to the right`, `turn the sink spout left`
