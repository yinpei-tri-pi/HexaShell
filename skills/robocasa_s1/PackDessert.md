Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach toward the cupcake` | System1 | the open hand is just above the cupcake, the fingers either side of it, and the arm is not stretched out (no note of a joint at the end of its travel) |
| 2 | `grasp the cupcake` | System1, check closely | the fingers are closed around the cupcake's body with a width near its size (`state().holding`, the wrist picture); a narrow pinch on its top slips on the lift |
| 3 | `lift the cupcake` | System1 | the cupcake is clear of the counter, still in the fingers |
| 4 | `carry the cupcake to the tupperware containing the kebab skewer` | System1 | the cupcake is still held, above the free part of that tupperware, beside the food - not yet down |
| 5 | `lower the cupcake into the tupperware containing the kebab skewer` | System1 | the cupcake is low inside the tupperware over its floor, beside the food and not on it, still in the fingers |
| 6 | `release the cupcake` | System1 | the fingers are open and the cupcake lies inside the tupperware, the food still in it, the tupperware upright |
| 7 | `retract the arm` | System1 | the hand is well away from the cupcake, nothing came with it |

If a step goes wrong:

- the cupcake lies far across the counter, beyond easy reach: before the reach, drive the base closer yourself (`go to the cupcake on the counter`), then give System1 the reach
- `reach toward the cupcake` stopped partway: `continue to reach toward the cupcake`
- `reach toward the cupcake` left the arm stretched out: `robot.home()`, drive closer if the counter lets the base in, then reach again, by hand if the base cannot get closer
- `grasp the cupcake` missed or slipped: open the fingers, then `grasp the cupcake again`
- `lift the cupcake` came up empty: it is still on the counter; grasp it yourself, lower on its body, then lift it yourself
- `carry the cupcake to the tupperware containing the kebab skewer` stopped partway: `continue to carry the cupcake to the tupperware containing the kebab skewer`
- `lower the cupcake into the tupperware containing the kebab skewer` stopped partway: `continue to lower the cupcake into the tupperware containing the kebab skewer`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach toward the cupcake, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach toward the cupcake", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach for the marshmallow`, `reach toward the cupcake`, `reach toward the cookie dough ball`, `reach toward the marshmallow`, `reach for the cookie dough ball`
- grasp: `grasp the cookie dough ball`, `grasp the cupcake`, `grasp the marshmallow`, `grasp the cake`, `grasp the donut`
- lift: `lift the cookie dough ball`, `lift the cake`, `lift the marshmallow`, `lift the donut`, `lift the cupcake`
- carry: `carry the cookie dough ball to the tupperware containing the kebab skewer`, `carry the donut to the tupperware`, `carry the cupcake to the tupperware`, `carry the cupcake to the tupperware containing the kebab skewer`, `carry the cake to the tupperware containing the hot dog`
- lower / release: `release the cookie dough ball into the tupperware containing the kebab skewer`, `lower the cupcake into the tupperware containing the kebab skewer`, `release the cookie dough ball into the tupperware`, `release the cupcake into the tupperware containing the kebab skewer`, `release the cake into the tupperware`
- retract: `retract the arm`, `retract the arm from the tupperware`, `retract the arm from the tupperware containing the hot dog`, `retract the arm from the tupperware containing the kebab skewer`, `retract the arm from the left tupperware`
- navigate: `search for the marshmallow in the sink`, `search for the cookie dough ball on the counter`, `go to the cookie dough ball on the counter`, `search for a donut on the counter`, `go to the donut on the counter`
