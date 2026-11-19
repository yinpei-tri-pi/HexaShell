System1 has not done this task as a whole; it knows each of its steps from other tasks.

Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach for the shaker` | System1 | the open hand is just at the shaker, not touching or pushing it |
| 2 | `grasp the shaker` | System1 | the fingers are closed around the shaker (`state().holding`, the wrist picture) |
| 3 | `lift the shaker` | System1 | the shaker is clear of what it stood on, still in the fingers |
| 4 | `carry the shaker to the white shaker in the cabinet` | System1 | the shaker is still held and near the white shaker in the cabinet - not yet in place: the next step puts it there |
| 5 | `release the shaker next to the white shaker` | System1 | the fingers are open and the shaker next stayed where it was set |
| 6 | `reach for the condiment bottle` | System1 | the open hand is just at the condiment bottle, not touching or pushing it |
| 7 | `grasp the condiment bottle` | System1 | the fingers are closed around the condiment bottle (`state().holding`, the wrist picture) |
| 8 | `lift the condiment bottle` | System1 | the condiment bottle is clear of what it stood on, still in the fingers |
| 9 | `carry the condiment bottle to the red condiment bottle in the cabinet` | System1 | the condiment bottle is still held and near the red condiment bottle in the cabinet - not yet in place: the next step puts it there |
| 10 | `release the condiment bottle next to the red condiment bottle` | System1 | the fingers are open and the condiment bottle next stayed where it was set |
| 11 | `retract the arm` | System1, check closely | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach for the shaker` stopped partway: `continue to reach for the shaker`
- `grasp the shaker` missed or slipped: open the fingers, then `grasp the shaker again`
- `lift the shaker` stopped partway: `continue to lift the shaker`
- `carry the shaker to the white shaker in the cabinet` stopped partway: `continue to carry the shaker to the white shaker in the cabinet`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the shaker, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach for the shaker", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the cabinet door handle`, `reach to the cabinet door`, `reach to the shaker`, `reach for the condiment bottle`, `reach for the shaker`
- grasp: `grasp the shaker`, `grasp the condiment bottle`, `grasp the cabinet door handle`, `grasp the shaker on the right`, `grasp the shaker on the left`
- pull: `pull the cabinet door open`, `pull the pan out of the cabinet`, `pull the shaker out of the cabinet`, `pull the bowl out of the cabinet`, `pull the kettle out of the cabinet`
- push: `push the cabinet door closed`, `push the cabinet right door closed`, `push the cabinet left door closed`, `push the cabinet door the rest of the way open`, `close the cabinet door`
- lift: `lift the condiment bottle`, `lift the bowl out of the cabinet`, `lift the shaker`, `lift the shaker out of the cabinet`, `lift the kettle out of the cabinet`
- carry: `carry the shaker to the counter next to the stove`, `carry the condiment bottle next to the cutting board`, `carry the bar soap into the cabinet`, `carry the condiment bottle to the counter next to the cutting board`, `carry the shaker to the counter next to the mixing bowl`
- lower / release: `release the shaker`, `release the condiment bottle`, `release the condiment bottle next to the cutting board`, `release the shaker in the cabinet`, `release the bowl in the cabinet`
- turn: `rotate the mug in the cabinet so the handle faces right`, `turn to face the cabinet`
- press: `press against the cabinet doors`
- retract: `retract the arm from the cabinet`, `retract the arm from the shaker`, `retract the arm from the condiment bottle`, `retract the arm from the cabinet door`, `retract the arm with the shaker`
- navigate: `search for the cabinet`, `go to the cabinet`, `go back to the cabinet`, `go to the glass cup in the cabinet`, `search for the glass cup in the cabinet`
