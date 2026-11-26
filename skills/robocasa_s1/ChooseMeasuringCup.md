Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `go to the left drawer` | you | the base stands square in front of the drawer the task names, its handle straight ahead within reach |
| 2 | `reach to the left drawer handle` | System1, often needs one `continue to` | the open hand is just at the handle of the drawer the task names, not touching or pushing it |
| 3 | `grasp the left drawer handle` | System1 | the fingers are closed around the left drawer handle (`state().holding`, the wrist picture) |
| 4 | `pull the left drawer open` | System1 | the drawer is pulled well out and both measuring cups show inside it |
| 5 | `release the left drawer handle` | System1 | the fingers are open, off the handle, and the drawer stayed open |
| 6 | `reach to the smaller measuring cup` | System1, check closely | the open hand is above the cup the task names (smaller or larger), not the other one |
| 7 | `grasp the smaller measuring cup` | you | the fingers are closed across the cup's handle (`state().holding`, the wrist picture) |
| 8 | `lift the smaller measuring cup` | System1 | the cup is clear of the drawer, still in the fingers; the other cup stayed in the drawer |
| 9 | `go to the counter` | you | a clear patch of the counter top over the drawer is within reach ahead (skip this step when it already is) |
| 10 | `carry the smaller measuring cup to the counter` | System1 | the cup is still held, over a clear patch of the counter top - not yet down: the next step puts it there |
| 11 | `lower the measuring cup onto the counter` | System1 | the cup is down on the counter, still in the fingers |
| 12 | `release the measuring cup` | System1 | the fingers are open and the cup stayed on the counter |
| 13 | `retract the arm from the measuring cup` | System1 | the hand is well away from the cup, nothing came with it |

If a step goes wrong:

- `reach to the left drawer handle` stopped partway: `continue to reach to the left drawer handle`
- `grasp the left drawer handle` missed or slipped: open the fingers, then `grasp the left drawer handle again`
- `pull the left drawer open` stopped partway: `pull the drawer further open`
- `reach to the smaller measuring cup` went to the other cup: move the hand over the named one yourself, a short `goto` from where it is
- `grasp the smaller measuring cup` (yours) closed fully or slipped: go up over the handle pointing straight down, measure the handle again, come straight down
- `lift the smaller measuring cup` came up empty: the cup is still in the drawer: grasp it again yourself, then `lift the smaller measuring cup again`
- `carry the smaller measuring cup to the counter` stopped partway: `continue to carry the smaller measuring cup to the counter`
- `lower the measuring cup onto the counter` stopped partway: `continue to lower the measuring cup onto the counter`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 2):

```json
{"thought": "next, reach to the left drawer handle, by System1: <why System1>", "judge": "subgoal_complete", "subgoal": "reach to the left drawer handle", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the larger measuring cup`, `reach to the right drawer handle`, `reach to the left drawer handle`, `reach to the smaller measuring cup`, `reach to the drawer edge`
- grasp: `grasp the larger measuring cup`, `grasp the smaller measuring cup`, `grasp the drawer handle`, `grasp the right drawer handle`, `grasp the left drawer handle`
- pull: `pull the drawer open`, `pull the drawer further open`, `pull the drawer wider open`, `pull the drawer partially open`, `pull the drawer wider`
- push: `push the left drawer closed`, `push the drawer wider open`
- lift: `lift the measuring cup out of the drawer`, `lift the measuring cup`, `lift the larger measuring cup`, `lift the smaller measuring cup`, `lift the measuring cup out of the drawer toward the counter`
- carry: `carry the measuring cup to the counter`, `carry the larger measuring cup to the counter`, `carry the smaller measuring cup to the counter`, `carry the measuring cup over the counter`
- lower / release: `release the measuring cup on the counter`, `release the drawer handle`, `place the measuring cup on the counter`, `release the measuring cup`, `lower the measuring cup to the counter`
- retract: `retract the arm`, `retract the arm from the drawer handle`, `retract the arm from the measuring cup`, `retract from the drawer handle`, `retract the arm from the handle`
- navigate: `search for the left drawer on the island counter`, `go to the left drawer on the island counter`
