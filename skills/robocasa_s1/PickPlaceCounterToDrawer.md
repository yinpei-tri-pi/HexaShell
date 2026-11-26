Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the pizza cutter` | System1 | the open hand is just above the pizza cutter, across its narrow part near the middle of its length |
| 2 | `grasp the pizza cutter` | System1, check closely | the fingers are closed around the pizza cutter with a width near its size across them (`state().holding`, the wrist picture) - a narrow pinch or a slanted hand drops it in the lift |
| 3 | `lift the pizza cutter` | System1 | the pizza cutter is clear of the counter, still in the fingers, the gap as at the grasp |
| 4 | `carry the pizza cutter to the drawer` | System1 | the pizza cutter is held over the open gap of the drawer, its length along the drawer front - not across the gap |
| 5 | `lower the pizza cutter into the drawer` | System1, check closely | all of it is below the counter's edge, between the drawer's walls, no end resting on the counter or the drawer front |
| 6 | `release the pizza cutter in the drawer` | System1 | the fingers are open and the pizza cutter lies inside the drawer |
| 7 | `retract the arm from the drawer` | System1 | the hand is out of the drawer and well away, nothing came with it; the task usually ends here |

If a step goes wrong:

- `reach to the pizza cutter` stopped partway: `continue to reach to the pizza cutter`
- `grasp the pizza cutter` missed: open the fingers, then `grasp the pizza cutter again`
- the pizza cutter fell out in the lift: grasp it again yourself (from above, across its narrow side, as the notes say), then give System1 `lift the pizza cutter again`
- `carry the pizza cutter to the drawer` stopped partway: `continue to carry the pizza cutter to the drawer`
- `lower the pizza cutter into the drawer` stopped high, or it lies across the gap: turn it along the drawer front and lower it yourself (the notes), then give System1 the release
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the pizza cutter, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the pizza cutter", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach for the ladle`, `reach for the tongs`, `reach to the wooden spoon`, `reach for the dish brush`, `reach for the aluminum foil`
- grasp: `grasp the tongs`, `grasp the pizza cutter`, `grasp the wooden spoon`, `grasp the dish brush`, `grasp the ladle`
- pull: `pull the drawer open`, `pull the drawer wider`, `pull the drawer wider open`
- lift: `lift the pizza cutter`, `lift the ladle`, `lift the aluminum foil`, `lift the wooden spoon`, `lift the measuring cup`
- carry: `carry the wooden spoon to the drawer`, `carry the tongs to the drawer`, `carry the dish brush to the drawer`, `carry the ladle to the drawer`, `carry the pizza cutter to the drawer`
- lower / release: `release the ladle in the drawer`, `release the pizza cutter in the drawer`, `release the measuring cup in the drawer`, `lower the pizza cutter into the drawer`, `lower the wooden spoon into the drawer`
- retract: `retract the arm`, `retract the arm from the drawer`, `retract the arm from the open drawer`, `retract the arm away from the open drawer`
- navigate: `go to the open drawer`, `go to the rolling pin on the counter`, `search for the peeler on the counter`, `go to the peeler on the counter`, `search for the open drawer`
