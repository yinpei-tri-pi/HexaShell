Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach for the carrot` | System1 | the open hand is just at the carrot, not touching or pushing it |
| 2 | `grasp the carrot` | System1 | the fingers are closed around the carrot (`state().holding`, the wrist picture) |
| 3 | `lift the carrot` | System1 | the carrot is clear of what it stood on, still in the fingers |
| 4 | `carry the carrot to the bowl` | System1 | the carrot is still held and near the bowl - not yet in place: the next step puts it there |
| 5 | `lower the carrot into the bowl` | System1 | the carrot is down inside the bowl, still in the fingers |
| 6 | `release the carrot` | System1 | the fingers are open and the carrot stayed where it was set |
| 7 | `reach for the chicken drumstick` | System1 | the open hand is just at the chicken drumstick, not touching or pushing it |
| 8 | `grasp the chicken drumstick` | System1 | the fingers are closed around the chicken drumstick (`state().holding`, the wrist picture) |
| 9 | `lift the chicken drumstick` | System1 | the chicken drumstick is clear of what it stood on, still in the fingers |
| 10 | `carry the chicken drumstick to the bowl` | System1 | the chicken drumstick is still held and near the bowl - not yet in place: the next step puts it there |
| 11 | `lower the chicken drumstick into the bowl` | System1 | the chicken drumstick is down inside the bowl, still in the fingers |
| 12 | `release the chicken drumstick` | System1 | the fingers are open and the chicken drumstick stayed where it was set |
| 13 | `reach for the bowl` | System1 | the open hand is just at the bowl, not touching or pushing it |
| 14 | `grasp the bowl` | System1 | the fingers are closed around the bowl (`state().holding`, the wrist picture) |
| 15 | `lift the bowl` | System1 | the bowl is clear of what it stood on, still in the fingers |
| 16 | `search for the fridge` | System1 | the fridge is ahead of the base, in view of the cameras |
| 17 | `go to the open fridge` | System1, often needs one `continue to` | the open fridge is ahead of the base, in view of the cameras |
| 18 | `carry the bowl into the fridge` | you | the bowl is still held and near the fridge - not yet in place: the next step puts it there |
| 19 | `lower the bowl onto the shelf` | System1 | the bowl is down on the shelf, still in the fingers |
| 20 | `release the bowl` | System1 | the fingers are open and the bowl stayed where it was set |
| 21 | `retract the arm from the fridge` | System1 | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach for the carrot` stopped partway: `continue to reach for the carrot`
- `grasp the carrot` missed or slipped: open the fingers, then `grasp the carrot again`
- `lift the carrot` stopped partway: `continue to lift the carrot`
- `carry the carrot to the bowl` stopped partway: `continue to carry the carrot to the bowl`
- `lower the carrot into the bowl` stopped partway: `continue to lower the carrot into the bowl`
- `search for the fridge` stopped partway: `continue to search for the fridge`
- `go to the open fridge` stopped partway: `continue to go to the open fridge`
- `retract the arm from the fridge` stopped partway: finish it yourself (System1 seldom finishes it from there)
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the carrot, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach for the carrot", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach for the chicken drumstick`, `reach for the bowl`, `reach to the chicken drumstick`, `reach to the bowl`, `reach toward the chicken drumstick`
- grasp: `grasp the chicken drumstick`, `grasp the bowl`, `grasp the bell pepper`, `grasp the lime`, `grasp the lemon wedge`
- lift: `lift the bowl`, `lift the chicken drumstick`, `lift the bowl off the counter`, `lift the tomato`, `lift the bowl off the table`
- carry: `carry the bowl into the fridge`, `carry the chicken drumstick to the bowl`, `carry the bowl into the open fridge`, `carry the corn to the bowl`, `carry the lime to the bowl`
- lower / release: `release the bowl in the fridge`, `release the chicken drumstick into the bowl`, `release the bowl on the fridge shelf`, `release the bowl`, `place the bowl on the fridge shelf`
- retract: `retract the arm from the fridge`, `retract the arm`, `retract the arm from the bowl`, `retract the arm from the open fridge`, `retract the arm from the drumstick`
- navigate: `search for the fridge`, `go to the fridge`, `search for the open fridge`, `go to the open fridge`, `go to the chicken drumstick on the counter`
