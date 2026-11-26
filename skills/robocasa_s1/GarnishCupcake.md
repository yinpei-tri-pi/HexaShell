Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the cinnamon bottle` | System1 | the open hand is just at the cinnamon bottle on the cabinet shelf, not the cup, mug or bowl beside it, not pushing it |
| 2 | `grasp the cinnamon bottle` | System1 | the fingers are closed around the cinnamon bottle (`state().holding`, a width about the bottle's, the wrist picture) |
| 3 | `lift the cinnamon bottle out of the cabinet` | System1 | the bottle is out of the cabinet, upright, still in the fingers, the hand drawn in near the base |
| 4 | `go to the plate with the cupcake on the dining table` | System1 once, then you | the base stands at the stools' side of the dining counter, square to its edge, the plate in easy reach ahead, the bottle still held |
| 5 | `carry the cinnamon bottle to the table next to the plate` | System1 | the bottle is still held, upright, over bare table just outside the plate's rim, not over the plate, not yet lowered |
| 6 | `lower the cinnamon bottle next to the plate` | System1 | the bottle stands on the table beside the plate, still in the fingers |
| 7 | `release the cinnamon bottle next to the plate` | System1 | the fingers are open and the bottle stands upright on the table beside the plate, not on it |
| 8 | `retract the arm from the cinnamon bottle` | System1 | the hand is clear of the bottle, the bottle still upright |
| 9 | `reach for the chocolate` | System1 | the open hand is just over the chocolate bar on the counter, not touching or pushing it |
| 10 | `grasp the chocolate` | System1, check closely | the fingers are closed across the bar (`state().holding`, the wrist picture) |
| 11 | `lift the chocolate` | System1 | the bar is clear of the counter, still in the fingers, the gap as at the grasp |
| 12 | `carry the chocolate to the cupcake plate` | System1, check closely | the bar is still held, over bare plate beside the cupcake - not over the cupcake or the rim, not yet lowered |
| 13 | `lower the chocolate onto the cupcake plate` | System1, check closely | the bar is just above or on the bare plate beside the cupcake, still in the fingers - not still several cm up |
| 14 | `release the chocolate onto the plate` | System1 | the fingers are open and the bar lies on the plate itself, beside the cupcake |
| 15 | `retract the arm from the cupcake plate` | System1 | the hand is up and well away from the plate and the bottle, nothing came with it; the episode should end here |

If a step goes wrong:

- `reach to the cinnamon bottle` stopped partway: `continue to reach to the cinnamon bottle`
- `grasp the cinnamon bottle` missed or slipped: open the fingers, then `grasp the cinnamon bottle again`
- `lift the cinnamon bottle out of the cabinet` stopped partway: `continue to lift the cinnamon bottle out of the cabinet`
- `go to the plate with the cupcake on the dining table` stopped at the near side or the end of the table: drive round to the stools' side yourself (notes), as its own turn `go to the plate with the cupcake on the dining table`; no retry with System1
- the bottle's gap narrowed during a drive, or a drive was refused as slipping: stand it on the nearest counter, open, regrasp it yourself lower down (notes)
- `carry the cinnamon bottle to the table next to the plate` stopped partway: `continue to carry the cinnamon bottle to the table next to the plate`
- `lower the cinnamon bottle next to the plate` stopped high: `continue to lower the cinnamon bottle next to the plate`
- `grasp the chocolate` missed or slipped: open the fingers, then `grasp the chocolate again`
- the chocolate dropped on the counter during the lift or the carry: grasp it again yourself from above (notes), then give System1 the lift
- `carry the chocolate to the cupcake plate` stopped partway: `continue to carry the chocolate to the cupcake plate`
- `lower the chocolate onto the cupcake plate` stopped several cm up: one `continue to lower the chocolate onto the cupcake plate`, then lower it yourself
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the cinnamon bottle, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the cinnamon bottle", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach for the chocolate`, `reach for the cinnamon bottle`, `reach to the chocolate`, `reach to the cinnamon bottle`, `reach for the chocolate on the dining counter`
- grasp: `grasp the chocolate`, `grasp the cinnamon bottle`
- pull: `pull the cinnamon bottle out of the cabinet`, `pull the cinnamon bottle off the shelf`, `pull the cabinet right door wider open`
- lift: `lift the cinnamon bottle`, `lift the cinnamon bottle out of the cabinet`, `lift the chocolate`, `lift the chocolate off the counter`, `lift the chocolate off the table`
- carry: `carry the chocolate to the cupcake plate`, `carry the cinnamon bottle to the dining table next to the plate`, `carry the cinnamon bottle to the table next to the plate`, `carry the cinnamon bottle next to the plate with the cupcake`, `carry the chocolate to the plate with the cupcake`
- lower / release: `release the cinnamon bottle next to the plate`, `release the cinnamon bottle`, `release the chocolate onto the plate`, `release the chocolate onto the plate with the cupcake`, `place the chocolate onto the plate`
- retract: `retract the arm`, `retract the arm from the plate`, `retract the arm from the cinnamon bottle`, `retract the arm with the cinnamon bottle`, `retract the cinnamon bottle from the cabinet`
- navigate: `go to the plate with the cupcake on the dining table`, `search for the plate with the cupcake on the dining table`, `search for the plate with the cupcake on the dining counter`, `go to the plate with the cupcake on the dining counter`, `search for the plate on the dining table`
