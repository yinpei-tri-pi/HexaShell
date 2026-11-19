System1 has not done this task as a whole; it knows each of its steps from other tasks.

Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach for the dark bottle` | System1 | the open hand is just at the dark bottle, not touching or pushing it |
| 2 | `grasp the dark bottle` | System1 | the fingers are closed around the dark bottle (`state().holding`, the wrist picture) |
| 3 | `carry the dark bottle to the plastics group` | System1 | the dark bottle is still held and near the plastics group - not yet in place: the next step puts it there |
| 4 | `lower the dark bottle` | System1 | the dark bottle is down |
| 5 | `release the dark bottle` | System1 | the fingers are open and the dark bottle stayed where it was set |
| 6 | `reach for the tall bottle on the right` | System1 | the open hand is just at the tall bottle, not touching or pushing it |
| 7 | `grasp the tall bottle` | System1 | the fingers are closed around the tall bottle (`state().holding`, the wrist picture) |
| 8 | `lift the tall bottle` | System1 | the tall bottle is clear of what it stood on, still in the fingers |
| 9 | `carry the tall bottle to the glass group` | System1 | the tall bottle is still held and near the glass group - not yet in place: the next step puts it there |
| 10 | `lower the tall bottle` | System1 | the tall bottle is down |
| 11 | `release the tall bottle` | System1 | the fingers are open and the tall bottle stayed where it was set |
| 12 | `retract the arm` | System1 | the hand is clear of the fixture, nothing came with it |
| 13 | `reach for the leftmost bottle` | System1 | the open hand is just at the leftmost bottle, not touching or pushing it |
| 14 | `grasp the leftmost bottle` | System1 | the fingers are closed around the leftmost bottle (`state().holding`, the wrist picture) |
| 15 | `lift the leftmost bottle` | System1 | the leftmost bottle is clear of what it stood on, still in the fingers |
| 16 | `carry the leftmost bottle to the glass group` | System1 | the leftmost bottle is still held and near the glass group - not yet in place: the next step puts it there |
| 17 | `lower the leftmost bottle to the glass group` | System1 | the leftmost bottle is down on the glass group, still in the fingers |
| 18 | `release the leftmost bottle` | System1 | the fingers are open and the leftmost bottle stayed where it was set |
| 19 | `retract the arm` | System1 | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach for the dark bottle` stopped partway: `continue to reach for the dark bottle`
- `grasp the dark bottle` missed or slipped: open the fingers, then `grasp the dark bottle again`
- `carry the dark bottle to the plastics group` stopped partway: `continue to carry the dark bottle to the plastics group`
- `lower the dark bottle` stopped partway: `continue to lower the dark bottle`
- `lift the tall bottle` stopped partway: `continue to lift the tall bottle`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the dark bottle, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach for the dark bottle", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the right cabinet door handle`, `reach to the right cabinet door`, `reach to the right fridge door handle`, `reach to the bowl on the right`, `reach to the right fridge door`
- grasp: `grasp the right cabinet door handle`, `grasp the bowl on the right`, `grasp the right fridge door handle`, `grasp the right drawer handle`, `grasp the pan on the right`
- pull: `pull the right cabinet door open`, `pull the right fridge door open`, `pull the right drawer open`, `pull the right drawer further open`, `pull the sink spout to the right`
- push: `push the right cabinet door closed`, `push the right fridge door closed`, `push the right cabinet door the rest of the way open`, `push the sink spout to the right`, `push the right drawer closed`
- lift: `lift the right tupperware`, `lift the egg on the right`, `lift the right bowl`, `lift the bowl on the right`, `lift the wine glass on the right`
- carry: `carry the wine glass to the plate on the right`, `carry the spoon to the right side of the plate`, `carry the bowl to the plate on the right`, `carry the pan to the right burner`, `carry the hot dog to the right tupperware container`
- lower / release: `release the hot dog into the right tupperware container`, `release the dumpling into the right tupperware`, `release the right bowl`, `place the dumpling into the right tupperware`, `release the right tupperware in the fridge`
- turn: `turn the sink faucet handle to the right`, `turn the sink spout to the right`, `turn the faucet handle to the right`, `rotate the pan to the right`, `turn off the right sink faucet handle`
- press: `press the kiwi against the right reamer`
- retract: `retract the arm from the right cabinet door`, `retract the arm from the right door`, `retract the arm from the right plate`, `retract the arm from the right tupperware`, `retract the arm from the right cabinet`
- navigate: `reposition the base to the right`, `go to the right cabinet`, `search for the right cabinet`, `go to the right plate on the counter`, `go to the plate on the right`
