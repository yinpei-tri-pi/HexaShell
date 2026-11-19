System1 has not done this task as a whole; it knows each of its steps from other tasks.

Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the microwave door handle` | System1 | the open hand is just at the microwave door handle, not touching or pushing it |
| 2 | `grasp the microwave door handle` | System1 | the fingers are closed around the microwave door handle (`state().holding`, the wrist picture) |
| 3 | `pull the microwave door open` | System1 | the microwave door is open wide |
| 4 | `reach to the bowl with the waffle` | System1 | the open hand is just at the bowl, not touching or pushing it |
| 5 | `grasp the bowl` | System1 | the fingers are closed around the bowl (`state().holding`, the wrist picture) |
| 6 | `lift the bowl` | System1 | the bowl is clear of what it stood on, still in the fingers |
| 7 | `carry the bowl to the microwave` | System1 | the bowl is still held and near the microwave - not yet in place: the next step puts it there |
| 8 | `lower the bowl into the microwave` | System1 | the bowl is down inside the microwave, still in the fingers |
| 9 | `release the bowl` | System1 | the fingers are open and the bowl stayed where it was set |
| 10 | `retract the arm from the microwave` | System1 | the hand is clear of the fixture, nothing came with it |
| 11 | `reach to the microwave door` | System1 | the open hand is just at the microwave door, not touching or pushing it |
| 12 | `push the microwave door closed` | System1 | the microwave door is fully shut, no gap |
| 13 | `retract the arm from the microwave door` | System1 | the hand is clear of the fixture, nothing came with it |
| 14 | `reach to the microwave start button` | System1 once, then you | the hand is at the microwave start button, the one the task names - not a neighbouring one |
| 15 | `press the microwave start button` | you | the one the task names changed: the pointer turned, the light or display changed, or water runs |

If a step goes wrong:

- `reach to the microwave door handle` stopped partway: `continue to reach to the microwave door handle`
- `grasp the microwave door handle` missed or slipped: open the fingers, then `grasp the microwave door handle again`
- `pull the microwave door open` stopped partway: `continue to pull the microwave door open`
- `lift the bowl` stopped partway: `continue to lift the bowl`
- `carry the bowl to the microwave` stopped partway: `continue to carry the bowl to the microwave`
- `lower the bowl into the microwave` stopped partway: `continue to lower the bowl into the microwave`
- `push the microwave door closed` left a gap (the door not latched): one System1 try with `press the microwave door firmly closed`, then finish it yourself
- `reach to the microwave start button` went to the wrong one or did not take: do it yourself, no retry with System1
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the microwave door handle, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the microwave door handle", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the microwave start button`, `reach for the bowl`, `reach to the microwave door`, `reach to the bowl`, `reach to the microwave door handle`
- grasp: `grasp the bowl`, `grasp the bowl on the left`, `grasp the bowl on the right`, `grasp the microwave door handle`, `grasp the bowl with cake`
- pull: `pull the microwave door open`, `pull the bowl out of the cabinet`, `pull the bowl out of the microwave`, `pull the cup of tea out of the microwave`, `pull the potato out of the microwave`
- push: `push the microwave door closed`, `push the microwave door the rest of the way open`, `press the microwave door firmly closed`, `press the microwave door firmly shut`, `push the microwave door fully closed`
- lift: `lift the bowl`, `lift the bowl off the counter`, `lift the bowl out of the cabinet`, `lift the cup of tea out of the microwave`, `lift the potato out of the microwave`
- carry: `carry the bowl to the counter`, `carry the bowl into the fridge`, `carry the bowl into the microwave`, `carry the bowl to the sink`, `carry the tupperware into the microwave`
- lower / release: `release the bowl`, `release the bowl in the sink`, `release the bowl on the counter`, `lower the bowl into the sink`, `release the bowl in the open cabinet`
- turn: `turn to the bowl on the counter`, `turn back to the bowl on the counter`, `turn to face the microwave`, `turn to the bowl on the counter for the last time`, `rotate the bowl upright`
- press: `press the microwave start button`, `press the microwave stop button`, `press the start button on the microwave`, `press the stop button on the microwave`, `press the sponge against the bowl`
- retract: `retract the arm from the bowl`, `retract the arm from the microwave`, `retract the arm from the microwave door`, `retract the arm from the bowl on the right`, `retract the arm from the bowl on the left`
- navigate: `go to the microwave`, `go to the bowl on the counter`, `search for the microwave`, `search for the bowl on the counter`, `go to the bowl on the dining counter`
