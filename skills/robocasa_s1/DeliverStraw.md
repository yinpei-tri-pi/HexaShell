Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reposition the base to face the drawer` | System1 | it did what the words say |
| 2 | `reach to the drawer handle` | System1 | the open hand is just at the drawer handle, not touching or pushing it |
| 3 | `grasp the drawer handle` | System1 | the fingers are closed around the drawer handle (`state().holding`, the wrist picture) |
| 4 | `pull the drawer open` | System1 | the drawer is open wide |
| 5 | `release the handle` | System1 | the fingers are open and the handle stayed where it was set |
| 6 | `reach to the straw inside the drawer` | System1, check closely | the open hand is just at the straw, not touching or pushing it |
| 7 | `grasp the straw` | System1, check closely | the fingers are closed around the straw (`state().holding`, the wrist picture) |
| 8 | `lift the straw out of the drawer` | System1 | the straw is clear of what it stood on, still in the fingers |
| 9 | `search for the glass cup on the dining counter` | System1 | the glass cup is ahead of the base, in view of the cameras |
| 10 | `go to the glass cup on the dining counter` | System1 | the glass cup is ahead of the base, in view of the cameras |
| 11 | `carry the straw to the glass cup` | System1, check closely | the straw is still held and near the glass cup - not yet in place: the next step puts it there |
| 12 | `lower the straw into the glass cup` | System1 | the straw is down inside the glass cup, still in the fingers |
| 13 | `release the straw` | System1 | the fingers are open and the straw stayed where it was set |
| 14 | `retract the arm` | System1 | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach to the drawer handle` stopped partway: `continue to reach to the drawer handle`
- `grasp the drawer handle` missed or slipped: open the fingers, then `grasp the drawer handle again`
- `pull the drawer open` stopped partway: `continue to pull the drawer open`
- `lift the straw out of the drawer` stopped partway: `continue to lift the straw out of the drawer`
- `search for the glass cup on the dining counter` stopped partway: `continue to search for the glass cup on the dining counter`
- `go to the glass cup on the dining counter` stopped partway: `continue to go to the glass cup on the dining counter`
- `carry the straw to the glass cup` stopped partway: `continue to carry the straw to the glass cup`
- `lower the straw into the glass cup` stopped partway: `continue to lower the straw into the glass cup`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reposition the base to face the drawer, by System1: <why System1>", "judge": "task_begin", "subgoal": "reposition the base to face the drawer", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the drawer handle`, `reach to the straw`, `reach into the drawer to the straw`, `reach to the straw in the drawer`, `reach to the straw inside the drawer`
- grasp: `grasp the straw`, `grasp the drawer handle`
- pull: `pull the drawer open`, `pull the drawer wider open`, `pull the drawer further open`, `pull the drawer partially open`, `pull the drawer handle to open the drawer partially`
- lift: `lift the straw out of the drawer`, `lift the straw`, `lift the straw clear of the drawer`
- carry: `carry the straw to the glass cup`, `carry the straw to the glass cup on the dining counter`, `carry the straw over the glass cup`
- lower / release: `release the straw into the glass cup`, `lower the straw into the glass cup`, `release the drawer handle`, `release the straw inside the glass cup`, `release the straw`
- retract: `retract the arm`, `retract the arm from the glass cup`, `retract the arm from the drawer handle`, `retract the arm from the handle`, `retract the arm away from the glass cup`
- navigate: `go to the glass cup on the dining counter`, `search for the glass cup on the dining counter`, `reposition the base to face the drawer`, `search for a glass cup on the dining counter`, `reposition the base to align with the drawer`
