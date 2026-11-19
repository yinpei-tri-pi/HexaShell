System1 has not done this task as a whole; it knows each of its steps from other tasks.

Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach for the peeler in the drawer` | System1 | the open hand is just at the peeler, not touching or pushing it |
| 2 | `grasp the peeler` | System1, check closely | the fingers are closed around the peeler (`state().holding`, the wrist picture) |
| 3 | `lift the peeler` | System1 | the peeler is clear of what it stood on, still in the fingers |
| 4 | `carry the peeler to the cutting board` | System1 | the peeler is still held and near the cutting board - not yet in place: the next step puts it there |
| 5 | `lower the peeler onto the cutting board` | System1 | the peeler is down on the cutting board, still in the fingers |
| 6 | `release the peeler` | System1 | the fingers are open and the peeler stayed where it was set |
| 7 | `retract the arm` | System1 | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach for the peeler in the drawer` stopped partway: `continue to reach for the peeler in the drawer`
- `grasp the peeler` missed or slipped: open the fingers, then `grasp the peeler again`
- `lift the peeler` stopped partway: `continue to lift the peeler`
- `carry the peeler to the cutting board` stopped partway: `continue to carry the peeler to the cutting board`
- `lower the peeler onto the cutting board` stopped partway: `continue to lower the peeler onto the cutting board`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the peeler in the drawer, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach for the peeler in the drawer", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the drawer handle`, `reach to the knife in the drawer`, `reach to the drawer front`, `reach for the drawer handle`, `reach to the drawer`
- grasp: `grasp the drawer handle`, `grasp the peeler`, `grasp the cutting board`, `hook the cutting board outside`, `hook the drawer handle`
- pull: `pull the drawer open`, `pull the drawer further open`, `pull the drawer wider`, `pull the drawer wider open`, `pull the drawer fully open`
- push: `push the drawer closed`, `push the drawer wider open`, `press the drawer firmly closed`, `push the drawer`, `push the cutting board under the water`
- lift: `lift the straw out of the drawer`, `lift the cutting board`, `lift the tongs out of the drawer`, `lift the knife out of the drawer`, `lift the pizza cutter out of the drawer`
- carry: `carry the bread to the cutting board`, `carry the cheese to the cutting board`, `carry the knife to the cutting board`, `carry the potato to the cutting board`, `carry the onion to the cutting board`
- lower / release: `release the cutting board`, `release the drawer handle`, `release the bread on the cutting board`, `lower the cutting board into the sink`, `release the condiment bottle next to the cutting board`
- turn: `turn to the cutting board on the counter`, `rotate to face the drawer`, `turn to face the open drawer`
- press: `press the sponge against the cutting board`
- retract: `retract the arm from the cutting board`, `retract the arm from the drawer`, `retract the arm from the drawer handle`, `retract from the drawer handle`, `retract the arm away from the cutting board`
- navigate: `go to the cutting board on the counter`, `search for the cutting board on the counter`, `go to the drawer`, `search for the drawer`, `reposition the base to face the drawer`
