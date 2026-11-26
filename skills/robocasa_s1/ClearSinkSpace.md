Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach for the sponge in the sink` | System1 | the open hand is just above the sponge, low in the basin, not touching or pushing it (a thin thing: it often stops high - see below) |
| 2 | `grasp the sponge` | System1, check closely | the fingers are closed around the sponge (`state().holding`, the wrist picture); a thin thing held reads under a centimetre, a much wider gap is an edge pinch or a miss |
| 3 | `lift the sponge out of the sink` | System1 | the sponge is above the sink's rim, still in the fingers (look: a thin thing held can read `holding` False) |
| 4 | `carry the sponge to the counter next to the sink` | System1, often needs one `continue to` | the sponge is held over bare counter, wholly clear of the basin's edge and of the produce there - not yet down |
| 5 | `lower the sponge to the counter` | System1 | the sponge is just above the countertop, still in the fingers |
| 6 | `release the sponge on the counter` | System1 | the fingers are open and the sponge lies on the countertop by itself, not on the rim or on produce |
| 7 | `retract the arm` | System1 | the hand is well away from every object it moved; another object still in the basin: steps 1-7 for it |

If a step goes wrong:

- `reach for the sponge in the sink` stopped high above it: `continue to reach for the sponge in the sink` once; still high, bring the open hand down to it yourself, then give System1 the grasp
- `grasp the sponge` missed or slipped: open the fingers, then `grasp the sponge again`
- `lift the sponge out of the sink` came up empty: grasp it yourself (fingers across it, at the height it lies on), then lift, carry, lower and release it yourself too
- System1 refused a lift or carry because `holding` reads False, though the wrist picture shows the thing in the fingers: carry, lower and release it yourself
- `carry the sponge to the counter next to the sink` stopped with it over the basin's edge: `continue to carry the sponge to the counter next to the sink`
- `lower the sponge to the counter` stopped high: `continue to lower the sponge to the counter`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the sponge in the sink, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach for the sponge in the sink", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach for the ice cube in the sink`, `reach for the glass cup in the sink`, `reach down to the soap dispenser`, `reach down to the tongs`, `reach for the soap dispenser`
- grasp: `grasp the soap dispenser`, `grasp the bar soap`, `grasp the dish brush`, `grasp the measuring cup`, `grasp the tongs`
- lift: `lift the glass cup`, `lift the tongs out of the sink`, `lift the soap dispenser out of the sink`, `lift the sponge`, `lift the soap dispenser`
- carry: `carry the soap dispenser to the counter next to the sink`, `carry the bar soap to the counter next to the sink`, `carry the dish brush to the counter next to the sink`, `carry the tongs to the counter`, `carry the cup to the counter`
- lower / release: `lower the cup to the counter next to the sink`, `lower the soap dispenser onto the counter`, `release the sponge on the counter next to the sink`, `release the tupperware on the counter`, `release the soap dispenser on the counter`
- retract: `retract the arm`, `retract the arm from the counter next to the sink`, `retract the arm from the counter`, `retract the arm from the sponge`, `retract the arm from the cup`
