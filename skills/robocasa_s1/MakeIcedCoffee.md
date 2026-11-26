Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach for an ice cube in the bowl` | System1 | the open hand is just above one ice cube in the bowl, the fingers either side of it, not touching or pushing it |
| 2 | `grasp the ice cube` | System1 | the fingers are closed around the ice cube (`state().holding`, the wrist picture), the other cube left in the bowl |
| 3 | `lift the ice cube out of the bowl` | System1 | the ice cube is clear of the bowl's rim, still in the fingers |
| 4 | `carry the ice cube to the glass of coffee` | System1 | the ice cube is still held, right above the glass's opening - not yet in it |
| 5 | `lower the ice cube into the glass of coffee` | System1 | the ice cube is low over the opening, inside the rim's circle, still in the fingers |
| 6 | `release the ice cube into the glass of coffee` | System1 | the fingers are open and the ice cube is inside the glass, not on its rim or beside it |
| 7 | `retract the arm from the glass of coffee` | System1 | the hand is away from the glass and from the cube left in the bowl, nothing came with it |

If a step goes wrong:

- `reach for an ice cube in the bowl` stopped partway: `continue to reach for an ice cube in the bowl`
- `grasp the ice cube` missed or slipped: open the fingers, then `grasp the ice cube again`; missed again: grasp it yourself (a small thing)
- `lift the ice cube out of the bowl` stopped partway: `continue to lift the ice cube out of the bowl`
- `carry the ice cube to the glass of coffee` stopped partway: `continue to carry the ice cube to the glass of coffee`
- `lower the ice cube into the glass of coffee` stopped partway: `continue to lower the ice cube into the glass of coffee`
- the ice cube fell beside the glass or back in the bowl: take that one or the other again, from the reach (by hand if it sits awkwardly)
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for an ice cube in the bowl, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach for an ice cube in the bowl", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach for the ice cube`, `reach for an ice cube in the bowl`, `reach to the ice cube`, `reach toward the ice cube`, `reach for the ice cube in the bowl`
- grasp: `grasp the ice cube`, `grasp an ice cube`
- lift: `lift the ice cube`, `lift the ice cube out of the bowl`
- carry: `carry the ice cube to the glass of coffee`, `carry the ice cube to the glass of coffee on the left`, `carry the ice cube to the cup of coffee on the left`, `carry the ice cube to the glass of coffee on the right`, `carry the ice cube to the right glass of coffee`
- lower / release: `release the ice cube into the glass of coffee`, `release the ice cube into the glass`, `lower the ice cube into the glass of coffee`, `drop the ice cube into the glass of coffee`, `lower the ice cube over the glass of coffee`
- retract: `retract the arm`, `retract the arm from the glass of coffee`, `retract the arm from the glass`, `retract the arm away from the glass of coffee`, `retract the arm from the cup`
