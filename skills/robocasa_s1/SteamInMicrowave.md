Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. est_len: three choices for
`robot.s1(est_len=...)` (see section 7).

| # | step | who | est_len choices | check after it |
|---|---|---|---|---|
| 1 | `reach to the eggplant` | System1, check closely | 50 / 75 / 100 | the open hand is just at the eggplant, not touching or pushing it |
| 2 | `grasp the eggplant` | System1, check closely | 50 / 75 / 100 | the fingers are closed around the eggplant (`state().holding`, the wrist picture) |
| 3 | `lift the eggplant` | System1 | 50 / 75 / 100 | the eggplant is clear of what it stood on, still in the fingers |
| 4 | `carry the eggplant to the bowl` | System1 | 50 / 75 / 125 | the eggplant is still held and near the bowl - not yet in place: the next step puts it there |
| 5 | `lower the eggplant into the bowl` | System1 | 50 / 75 / 100 | the eggplant is down inside the bowl, still in the fingers |
| 6 | `release the eggplant` | System1 | 50 | the fingers are open and the eggplant stayed where it was set |
| 7 | `reach to the bowl` | System1 | 50 / 75 / 100 | the open hand is just at the bowl, not touching or pushing it |
| 8 | `grasp the bowl` | System1 | 50 / 75 / 100 | the fingers are closed around the bowl (`state().holding`, the wrist picture) |
| 9 | `lift the bowl` | System1 | 50 / 75 / 100 | the bowl is clear of what it stood on, still in the fingers |
| 10 | `search for the microwave` | System1 | 50 / 75 / 100 | the microwave is ahead of the base, in view of the cameras |
| 11 | `go to the microwave` | System1 | 50 / 75 / 100 | the microwave is ahead of the base, in view of the cameras |
| 12 | `carry the bowl into the microwave` | System1 | 50 / 75 / 100 | the bowl is still held and near the microwave - not yet in place: the next step puts it there |
| 13 | `lower the bowl` | System1 | 50 / 75 / 100 | the bowl is down |
| 14 | `release the bowl` | System1 | 50 / 75 / 100 | the fingers are open and the bowl stayed where it was set |
| 15 | `retract the arm from the microwave` | System1 | 50 / 75 / 100 | the hand is clear of the fixture, nothing came with it |
| 16 | `reach to the microwave door` | System1 | 50 / 75 / 100 | the open hand is just at the microwave door, not touching or pushing it |
| 17 | `push the microwave door closed` | you |  | the microwave door is fully shut, no gap |
| 18 | `retract the arm from the door` | System1 | 50 / 75 / 100 | the hand is clear of the fixture, nothing came with it |
| 19 | `reach to the microwave start button` | System1 once, then you | 50 / 75 / 100 | the hand is at the microwave start button, the one the task names - not a neighbouring one |

If a step goes wrong:

- `reach to the eggplant` stopped partway: `continue to reach to the eggplant`
- `grasp the eggplant` missed or slipped: open the fingers, then `grasp the eggplant again`
- `lift the eggplant` stopped partway: `continue to lift the eggplant`
- `carry the eggplant to the bowl` stopped partway: `continue to carry the eggplant to the bowl`
- `lower the eggplant into the bowl` stopped partway: `continue to lower the eggplant into the bowl`
- `search for the microwave` stopped partway: `continue to search for the microwave`
- `go to the microwave` stopped partway: `continue to go to the microwave`
- `reach to the microwave start button` went to the wrong one or did not take: do it yourself, no retry with System1
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the eggplant, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach to the eggplant", "code": "print(robot.s1(est_len=50))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len choices):

- reach: `reach to the microwave start button` (50 / 75 / 100), `reach to the microwave door` (50 / 75 / 100), `reach for the microwave start button` (50 / 75 / 100), `reach for the microwave door` (50 / 75 / 100), `reach to the microwave door handle` (50 / 75 / 100)
- grasp: `grasp the bowl` (50 / 75 / 100), `grasp the corn` (50 / 75 / 100), `grasp the bell pepper` (50 / 75 / 100), `grasp the lime` (50 / 75 / 100), `grasp the avocado` (50 / 75 / 100)
- push: `push the microwave door closed` (50 / 75 / 100)
- lift: `lift the bowl` (50 / 75 / 100), `lift the tomato` (50 / 75 / 100), `lift the cucumber` (50 / 75 / 100), `lift the sweet potato` (50 / 75 / 100), `lift the avocado` (50 / 75 / 100)
- carry: `carry the bowl into the microwave` (50 / 75 / 100), `carry the carrot to the bowl` (50 / 75 / 125), `carry the tomato to the bowl` (50 / 75 / 100), `carry the sweet potato to the bowl` (50 / 75 / 125), `carry the bowl to the microwave` (50 / 75 / 100)
- lower / release: `release the bowl in the microwave` (50 / 75 / 100), `place the bowl in the microwave` (50 / 75 / 100), `place the bowl into the microwave` (75 / 100), `release the bowl` (50 / 75 / 100), `release the carrot into the bowl` (50)
- press: `press the microwave start button` (50 / 75 / 100), `press the start button` (50 / 75 / 100)
- retract: `retract the arm from the microwave` (50 / 75 / 100), `retract the arm` (50 / 75 / 100), `retract the arm from the bowl` (50 / 75 / 100), `retract the arm from the microwave door` (50 / 75 / 100), `retract the arm from the door` (50 / 75 / 100)
- navigate: `go to the microwave` (50 / 75 / 100), `search for the microwave` (50 / 75 / 100), `search for the microwave in the kitchen` (75 / 100 / 250), `go to the microwave in the kitchen` (50 / 75 / 100), `search for the microwave above the stove` (50 / 75 / 125)
