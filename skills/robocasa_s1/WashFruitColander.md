System1 has not done this task as a whole; it knows each of its steps from other tasks.

Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach for the colander` | System1 | the open hand is just at the colander, not touching or pushing it |
| 2 | `grasp the colander` | System1 | the fingers are closed around the colander (`state().holding`, the wrist picture) |
| 3 | `carry the colander to the sink` | System1 | the colander is still held and near the sink - not yet in place: the next step puts it there |
| 4 | `lower the colander in the sink` | System1 | the colander is down inside the sink, still in the fingers |
| 5 | `release the colander` | System1 | the fingers are open and the colander stayed where it was set |
| 6 | `reach to the apple` | System1 | the open hand is just at the apple, not touching or pushing it |
| 7 | `grasp the apple` | System1 | the fingers are closed around the apple (`state().holding`, the wrist picture) |
| 8 | `lift the apple` | System1 | the apple is clear of what it stood on, still in the fingers |
| 9 | `carry the apple to the colander` | System1 | the apple is still held and near the colander - not yet in place: the next step puts it there |
| 10 | `lower the apple into the colander` | System1 | the apple is down inside the colander, still in the fingers |
| 11 | `release the apple` | System1 | the fingers are open and the apple stayed where it was set |
| 12 | `retract the arm from the colander` | System1 | the hand is clear of the fixture, nothing came with it |
| 13 | `reach to the sink faucet handle` | System1 once, then you | the hand is at the sink faucet handle, the one the task names - not a neighbouring one |
| 14 | `grasp the sink faucet handle` | System1 once, then you | the fingers are on the sink faucet handle, the one the task names |
| 15 | `turn on the sink faucet handle` | System1 once, then you | the one the task names changed: the pointer turned, the light or display changed, or water runs |

If a step goes wrong:

- `reach for the colander` stopped partway: `continue to reach for the colander`
- `grasp the colander` missed or slipped: open the fingers, then `grasp the colander again`
- `carry the colander to the sink` stopped partway: `continue to carry the colander to the sink`
- `lower the colander in the sink` stopped partway: `continue to lower the colander in the sink`
- `lift the apple` stopped partway: `continue to lift the apple`
- `reach to the sink faucet handle` went to the wrong one or did not take: do it yourself, no retry with System1
- `grasp the sink faucet handle` went to the wrong one or did not take: do it yourself, no retry with System1
- `turn on the sink faucet handle` went to the wrong one or did not take: do it yourself, no retry with System1
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the colander, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach for the colander", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the sink faucet handle`, `reach for the sink faucet handle`, `reach to the sink spout`, `reach for the apple`, `reach to the colander`
- grasp: `grasp the apple`, `grasp the sink faucet handle`, `grasp the colander`, `grasp the sink spout`, `grasp the cucumber in the sink`
- pull: `pull the apple out of the fridge`, `pull the sink faucet handle to turn on the water`, `pull the sink spout to the right`, `pull the sink faucet handle to turn it on`, `pull the sink faucet handle to turn it off`
- push: `push the sink spout to the left`, `push the sink faucet handle to turn it off`, `push the sink spout to the right`, `push the sink faucet handle`, `push the sink faucet handle to turn off the water`
- lift: `lift the apple`, `lift the colander`, `lift the fish out of the sink`, `lift the potato out of the sink`, `lift the pear out of the sink`
- carry: `carry the bowl to the sink`, `carry the pan to the sink`, `carry the mug to the sink`, `carry the sponge to the sink`, `carry the soap dispenser to the counter next to the sink`
- lower / release: `release the bowl in the sink`, `lower the bowl into the sink`, `release the sink faucet handle`, `release the mug in the sink`, `lower the cutting board into the sink`
- turn: `turn on the sink faucet handle`, `turn off the sink faucet handle`, `turn the sink faucet handle`, `turn the sink faucet handle off`, `turn the sink faucet handle to turn on the water`
- press: `press against the sink faucet handle`, `press the sink faucet handle down`
- retract: `retract the arm from the sink`, `retract from the sink faucet handle`, `retract the arm with the apple`, `retract the arm from the colander`, `retract the arm from the sink faucet`
- navigate: `go to the sink`, `search for the sink`, `search for the counter next to the sink`, `go to the counter next to the sink`, `go to the small bottle inside the sink`
