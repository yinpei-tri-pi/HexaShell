System1 has not done this task as a whole; it knows each of its steps from other tasks.

Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the cabinet door handle` | System1, check closely | the open hand is just at the cabinet door handle, not touching or pushing it |
| 2 | `grasp the cabinet door handle` | System1 | the fingers are closed around the cabinet door handle (`state().holding`, the wrist picture) |
| 3 | `pull the cabinet door open` | System1, check closely | the cabinet door is open wide |
| 4 | `reach to the bread in the cabinet` | System1 | the open hand is just at the bread, not touching or pushing it |
| 5 | `grasp the bread` | System1 | the fingers are closed around the bread (`state().holding`, the wrist picture) |
| 6 | `lift the bread out of the cabinet` | System1 | the bread is clear of what it stood on, still in the fingers |
| 7 | `carry the bread to the basket` | System1 | the bread is still held and near the basket - not yet in place: the next step puts it there |
| 8 | `lower the bread into the basket` | System1 | the bread is down inside the basket, still in the fingers |
| 9 | `release the bread` | System1 | the fingers are open and the bread stayed where it was set |
| 10 | `reach to the basket` | System1 | the open hand is just at the basket, not touching or pushing it |
| 11 | `grasp the basket` | System1 | the fingers are closed around the basket (`state().holding`, the wrist picture) |
| 12 | `lift the basket` | System1 | the basket is clear of what it stood on, still in the fingers |
| 13 | `search for the dining counter` | System1 | the dining counter is ahead of the base, in view of the cameras |
| 14 | `go to the dining counter` | System1 | the dining counter is ahead of the base, in view of the cameras |
| 15 | `lower the basket to the dining counter` | System1 | the basket is down on the dining counter, still in the fingers |
| 16 | `release the dining counter` | System1 | the fingers are open and the dining counter stayed where it was set |

If a step goes wrong:

- `reach to the cabinet door handle` stopped partway: `continue to reach to the cabinet door handle`
- `grasp the cabinet door handle` missed or slipped: open the fingers, then `grasp the cabinet door handle again`
- `pull the cabinet door open` stopped partway: `continue to pull the cabinet door open`
- `lift the bread out of the cabinet` stopped partway: `continue to lift the bread out of the cabinet`
- `carry the bread to the basket` stopped partway: `continue to carry the bread to the basket`
- `lower the bread into the basket` stopped partway: `continue to lower the bread into the basket`
- `search for the dining counter` stopped partway: `continue to search for the dining counter`
- `go to the dining counter` stopped partway: `continue to go to the dining counter`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the cabinet door handle, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the cabinet door handle", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach for the bread`, `reach to the bread`, `reach to the cabinet door handle`, `reach to the cabinet door`, `reach toward the bread`
- grasp: `grasp the bread`, `grasp the cabinet door handle`, `grasp the bread on the right`, `grasp the bread on the left`, `grasp the bread flat`
- pull: `pull the cabinet door open`, `pull the pan out of the cabinet`, `pull the shaker out of the cabinet`, `pull the bowl out of the cabinet`, `pull the kettle out of the cabinet`
- push: `push the cabinet door closed`, `push the cabinet right door closed`, `push the cabinet left door closed`, `push the cabinet door the rest of the way open`, `close the cabinet door`
- lift: `lift the bowl out of the cabinet`, `lift the bread`, `lift the shaker out of the cabinet`, `lift the kettle out of the cabinet`, `lift the liquor out of the cabinet`
- carry: `carry the bread to the cutting board`, `carry the bread to the plate`, `carry the bread to the bowl`, `carry the bar soap into the cabinet`, `carry the bread to the plate on the counter`
- lower / release: `release the bread on the cutting board`, `release the shaker in the cabinet`, `release the bowl in the cabinet`, `release the condiment bottle in the cabinet`, `release the mug in the cabinet`
- turn: `rotate the mug in the cabinet so the handle faces right`, `turn to face the cabinet`
- press: `press against the cabinet doors`
- retract: `retract the arm from the cabinet`, `retract the arm from the bread`, `retract the arm from the cabinet door`, `retract the arm from the dining counter`, `retract the cinnamon bottle from the cabinet`
- navigate: `search for the dining counter`, `go to the dining counter`, `search for the cabinet`, `go to the tray on the dining counter`, `go to the cabinet`
