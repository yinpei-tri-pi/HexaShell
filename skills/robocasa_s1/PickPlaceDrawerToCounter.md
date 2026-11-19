Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reposition the base to align with the drawer` | System1 | it did what the words say |
| 2 | `reach to the drawer handle` | System1, often needs one `continue to` | the open hand is just at the drawer handle, not touching or pushing it |
| 3 | `pull the drawer open` | System1 | the drawer is open wide |
| 4 | `reach to the measuring cup` | System1 | the open hand is just at the measuring cup, not touching or pushing it |
| 5 | `grasp the measuring cup` | System1 | the fingers are closed around the measuring cup (`state().holding`, the wrist picture) |
| 6 | `lift the measuring cup out of the drawer` | System1 | the measuring cup is clear of what it stood on, still in the fingers |
| 7 | `carry the measuring cup to the counter` | System1 | the measuring cup is still held and near the counter - not yet in place: the next step puts it there |
| 8 | `lower the measuring cup to the counter` | System1 | the measuring cup is down on the counter, still in the fingers |
| 9 | `release the measuring cup` | System1 | the fingers are open and the measuring cup stayed where it was set |
| 10 | `retract the arm` | System1 | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach to the drawer handle` stopped partway: `continue to reach to the drawer handle`
- `pull the drawer open` stopped partway: `continue to pull the drawer open`
- `grasp the measuring cup` missed or slipped: open the fingers, then `grasp the measuring cup again`
- `lift the measuring cup out of the drawer` stopped partway: `continue to lift the measuring cup out of the drawer`
- `carry the measuring cup to the counter` stopped partway: `continue to carry the measuring cup to the counter`
- `lower the measuring cup to the counter` stopped partway: `continue to lower the measuring cup to the counter`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reposition the base to align with the drawer, by System1: <why System1>", "judge": "task_begin", "subgoal": "reposition the base to align with the drawer", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the drawer handle`, `reach to the drawer`, `reach for the drawer handle`, `reach to the whisk`, `reach to the wooden spoon`
- grasp: `grasp the dish brush`, `grasp the tongs`, `grasp the peeler`, `grasp the whisk`, `grasp the measuring cup`
- pull: `pull the drawer open`, `pull the drawer wider`, `pull the drawer further open`, `pull the drawer wider open`, `open the drawer wider`
- push: `push the drawer`, `push the drawer wider`
- lift: `lift the dish brush out of the drawer`, `lift the tongs out of the drawer`, `lift the wooden spoon`, `lift the ladle out of the drawer`, `lift the whisk out of the drawer`
- carry: `carry the tongs to the counter`, `carry the pizza cutter to the counter`, `carry the rolling pin to the counter`, `carry the dish brush to the counter`, `carry the whisk to the counter`
- lower / release: `release the drawer handle`, `lower the wooden spoon to the counter`, `release the wooden spoon`, `release the peeler onto the counter`, `release the peeler on the counter`
- retract: `retract the arm`, `retract from the drawer handle`, `back the base up slightly`, `retract the arm from the peeler`, `back the base up`
- navigate: `reposition the base to face the drawer`, `reposition the base to align with the drawer`, `rotate the base to face the drawer`, `reposition the base`, `go to the drawer`
