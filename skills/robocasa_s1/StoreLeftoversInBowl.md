Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. est_len: three choices for
`robot.s1(est_len=...)` (see section 7).

| # | step | who | est_len choices | check after it |
|---|---|---|---|---|
| 1 | `reach for the carrot` | System1 | 50 / 75 / 100 | the open hand is just at the carrot, not touching or pushing it |
| 2 | `grasp the carrot` | System1 | 50 / 75 / 100 | the fingers are closed around the carrot (`state().holding`, the wrist picture) |
| 3 | `lift the carrot` | System1 | 50 / 75 / 100 | the carrot is clear of what it stood on, still in the fingers |
| 4 | `carry the carrot to the bowl` | System1 | 50 / 75 / 125 | the carrot is still held and near the bowl - not yet in place: the next step puts it there |
| 5 | `lower the carrot into the bowl` | System1 | 50 / 75 / 100 | the carrot is down inside the bowl, still in the fingers |
| 6 | `release the carrot` | System1 | 50 | the fingers are open and the carrot stayed where it was set |
| 7 | `reach for the chicken drumstick` | System1 | 75 / 100 / 125 | the open hand is just at the chicken drumstick, not touching or pushing it |
| 8 | `grasp the chicken drumstick` | System1 | 50 / 75 / 100 | the fingers are closed around the chicken drumstick (`state().holding`, the wrist picture) |
| 9 | `lift the chicken drumstick` | System1 | 50 / 75 / 100 | the chicken drumstick is clear of what it stood on, still in the fingers |
| 10 | `carry the chicken drumstick to the bowl` | System1 | 50 / 75 / 125 | the chicken drumstick is still held and near the bowl - not yet in place: the next step puts it there |
| 11 | `lower the chicken drumstick into the bowl` | System1 | 50 / 75 / 100 | the chicken drumstick is down inside the bowl, still in the fingers |
| 12 | `release the chicken drumstick` | System1 | 50 / 75 | the fingers are open and the chicken drumstick stayed where it was set |
| 13 | `reach for the bowl` | System1 | 50 / 75 / 125 | the open hand is just at the bowl, not touching or pushing it |
| 14 | `grasp the bowl` | System1 | 50 / 75 / 100 | the fingers are closed around the bowl (`state().holding`, the wrist picture) |
| 15 | `lift the bowl` | System1 | 50 / 75 / 100 | the bowl is clear of what it stood on, still in the fingers |
| 16 | `search for the fridge` | System1 | 50 / 75 / 100 | the fridge is ahead of the base, in view of the cameras |
| 17 | `go to the open fridge` | System1, often needs one `continue to` | 50 / 75 / 100 | the open fridge is ahead of the base, in view of the cameras |
| 18 | `carry the bowl into the fridge` | you |  | the bowl is still held and near the fridge - not yet in place: the next step puts it there |
| 19 | `lower the bowl onto the shelf` | System1 | 50 / 75 / 100 | the bowl is down on the shelf, still in the fingers |
| 20 | `release the bowl` | System1 | 50 / 75 / 100 | the fingers are open and the bowl stayed where it was set |
| 21 | `retract the arm from the fridge` | System1 | 50 / 75 / 100 | the hand is clear of the fixture, nothing came with it |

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
{"thought": "next, reach for the carrot, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach for the carrot", "code": "print(robot.s1(est_len=50))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len choices):

- reach: `reach for the chicken drumstick` (75 / 100 / 125), `reach for the bowl` (50 / 75 / 125), `reach to the chicken drumstick` (75 / 100 / 125), `reach to the bowl` (50 / 75 / 100), `reach toward the chicken drumstick` (50 / 75 / 100)
- grasp: `grasp the chicken drumstick` (50 / 75 / 100), `grasp the bowl` (50 / 75 / 100), `grasp the bell pepper` (50 / 75 / 100), `grasp the lime` (50 / 75 / 100), `grasp the lemon wedge` (50 / 75 / 100)
- lift: `lift the bowl` (50 / 75 / 100), `lift the chicken drumstick` (50 / 75 / 100), `lift the bowl off the counter` (50 / 75 / 100), `lift the tomato` (50 / 75 / 100), `lift the bowl off the table` (75 / 100 / 125)
- carry: `carry the bowl into the fridge` (50 / 75 / 100), `carry the chicken drumstick to the bowl` (50 / 75 / 125), `carry the bowl into the open fridge` (50 / 75 / 100), `carry the corn to the bowl` (50 / 75 / 100), `carry the lime to the bowl` (50 / 75 / 100)
- lower / release: `release the bowl in the fridge` (50), `release the chicken drumstick into the bowl` (50), `release the bowl on the fridge shelf` (50 / 75), `release the bowl` (50 / 75 / 100), `place the bowl on the fridge shelf` (50 / 75 / 150)
- retract: `retract the arm from the fridge` (50 / 75 / 100), `retract the arm` (50 / 75 / 100), `retract the arm from the bowl` (50 / 75 / 100), `retract the arm from the open fridge` (50), `retract the arm from the drumstick` (50 / 75 / 100)
- navigate: `search for the fridge` (50 / 75 / 100), `go to the fridge` (50 / 75 / 100), `search for the open fridge` (50 / 75 / 100), `go to the open fridge` (50 / 75 / 100), `go to the chicken drumstick on the counter` (50 / 75 / 100)
