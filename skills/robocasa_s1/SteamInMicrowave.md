Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the eggplant` | System1, check closely | the open hand is just at the eggplant, not touching or pushing it |
| 2 | `grasp the eggplant` | System1, check closely | the fingers are closed around the eggplant (`state().holding`, the wrist picture) |
| 3 | `lift the eggplant` | System1 | the eggplant is clear of what it stood on, still in the fingers |
| 4 | `carry the eggplant to the bowl` | System1 | the eggplant is still held and near the bowl - not yet in place: the next step puts it there |
| 5 | `lower the eggplant into the bowl` | System1 | the eggplant is down inside the bowl, still in the fingers |
| 6 | `release the eggplant` | System1 | the fingers are open and the eggplant stayed where it was set |
| 7 | `reach to the bowl` | System1 | the open hand is just at the bowl, not touching or pushing it |
| 8 | `grasp the bowl` | System1 | the fingers are closed around the bowl (`state().holding`, the wrist picture) |
| 9 | `lift the bowl` | System1 | the bowl is clear of what it stood on, still in the fingers |
| 10 | `search for the microwave` | System1 | the microwave is ahead of the base, in view of the cameras |
| 11 | `go to the microwave` | System1 | the microwave is ahead of the base, in view of the cameras |
| 12 | `carry the bowl into the microwave` | System1 | the bowl is still held and near the microwave - not yet in place: the next step puts it there |
| 13 | `lower the bowl` | System1 | the bowl is down |
| 14 | `release the bowl` | System1 | the fingers are open and the bowl stayed where it was set |
| 15 | `retract the arm from the microwave` | System1 | the hand is clear of the fixture, nothing came with it |
| 16 | `reach to the microwave door` | System1 | the open hand is just at the microwave door, not touching or pushing it |
| 17 | `push the microwave door closed` | you | the microwave door is fully shut, no gap |
| 18 | `retract the arm from the door` | System1 | the hand is clear of the fixture, nothing came with it |
| 19 | `reach to the microwave start button` | System1 once, then you | the hand is at the microwave start button, the one the task names - not a neighbouring one |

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
{"thought": "next, reach to the eggplant, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the eggplant", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the microwave start button`, `reach to the microwave door`, `reach for the microwave start button`, `reach for the microwave door`, `reach to the microwave door handle`
- grasp: `grasp the bowl`, `grasp the corn`, `grasp the bell pepper`, `grasp the lime`, `grasp the avocado`
- push: `push the microwave door closed`
- lift: `lift the bowl`, `lift the tomato`, `lift the cucumber`, `lift the sweet potato`, `lift the avocado`
- carry: `carry the bowl into the microwave`, `carry the carrot to the bowl`, `carry the tomato to the bowl`, `carry the sweet potato to the bowl`, `carry the bowl to the microwave`
- lower / release: `release the bowl in the microwave`, `place the bowl in the microwave`, `place the bowl into the microwave`, `release the bowl`, `release the carrot into the bowl`
- press: `press the microwave start button`, `press the start button`
- retract: `retract the arm from the microwave`, `retract the arm`, `retract the arm from the bowl`, `retract the arm from the microwave door`, `retract the arm from the door`
- navigate: `go to the microwave`, `search for the microwave`, `search for the microwave in the kitchen`, `go to the microwave in the kitchen`, `search for the microwave above the stove`
