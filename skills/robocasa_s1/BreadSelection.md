System1 has not done this task as a whole; it knows each of its steps from other tasks.

Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the croissant` | System1 | the open hand is just at the croissant, not touching or pushing it |
| 2 | `grasp the croissant` | System1 | the fingers are closed around the croissant (`state().holding`, the wrist picture) |
| 3 | `lift the croissant` | System1 | the croissant is clear of what it stood on, still in the fingers |
| 4 | `carry the croissant to the cutting board` | System1 | the croissant is still held and near the cutting board - not yet in place: the next step puts it there |
| 5 | `lower the croissant onto the cutting board` | System1 | the croissant is down on the cutting board, still in the fingers |
| 6 | `release the croissant` | System1 | the fingers are open and the croissant stayed where it was set |
| 7 | `reach for the jar of jam in the cabinet` | System1, check closely | the open hand is just at the jar of jam, not touching or pushing it |
| 8 | `grasp the jar of jam` | System1 | the fingers are closed around the jar of jam (`state().holding`, the wrist picture) |
| 9 | `carry the jar of jam to the cutting board` | System1 | the jar of jam is still held and near the cutting board - not yet in place: the next step puts it there |
| 10 | `release the jar of jam on the cutting board` | System1 | the fingers are open and the jar of jam stayed where it was set |
| 11 | `retract the arm` | System1 | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach to the croissant` stopped partway: `continue to reach to the croissant`
- `grasp the croissant` missed or slipped: open the fingers, then `grasp the croissant again`
- `lift the croissant` stopped partway: `continue to lift the croissant`
- `carry the croissant to the cutting board` stopped partway: `continue to carry the croissant to the cutting board`
- `lower the croissant onto the cutting board` stopped partway: `continue to lower the croissant onto the cutting board`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the croissant, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the croissant", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the cabinet door handle`, `reach to the cabinet door`, `reach to the croissant`, `reach for the croissant`, `reach to the bowl in the cabinet`
- grasp: `grasp the croissant`, `grasp the cabinet door handle`, `grasp the cutting board`, `grasp the croissant on the right`, `grasp the cabinet right door handle`
- pull: `pull the cabinet door open`, `pull the pan out of the cabinet`, `pull the shaker out of the cabinet`, `pull the bowl out of the cabinet`, `pull the kettle out of the cabinet`
- push: `push the cabinet door closed`, `push the cabinet right door closed`, `push the cabinet left door closed`, `push the cabinet door the rest of the way open`, `close the cabinet door`
- lift: `lift the cutting board`, `lift the bowl out of the cabinet`, `lift the croissant`, `lift the shaker out of the cabinet`, `lift the kettle out of the cabinet`
- carry: `carry the bread to the cutting board`, `carry the cheese to the cutting board`, `carry the knife to the cutting board`, `carry the potato to the cutting board`, `carry the croissant to the plate`
- lower / release: `release the cutting board`, `release the bread on the cutting board`, `lower the cutting board into the sink`, `release the condiment bottle next to the cutting board`, `release the shaker in the cabinet`
- turn: `turn to the cutting board on the counter`, `rotate the mug in the cabinet so the handle faces right`, `turn to face the cabinet`
- press: `press the sponge against the cutting board`, `press against the cabinet doors`
- retract: `retract the arm from the cabinet`, `retract the arm from the cutting board`, `retract the arm from the cabinet door`, `retract the cinnamon bottle from the cabinet`, `retract the arm away from the cutting board`
- navigate: `search for the cabinet`, `go to the cabinet`, `go to the cutting board on the counter`, `search for the cutting board on the counter`, `go back to the cabinet`
