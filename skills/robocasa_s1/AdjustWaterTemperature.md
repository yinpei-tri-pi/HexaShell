Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the sink faucet handle` | System1 once, then you | the open fingers are either side of the thin lever stick just right of the spout (zoom the wrist picture), not beside it; the stream still runs |
| 2 | `grasp the sink faucet handle` | System1 once, then you | the fingers hold the stick (`state().holding`, a small width) and the stream still runs |
| 3 | `turn the sink faucet handle` | System1 once, then you | the stream still runs AND the stick's top is tipped the other way, clearly past upright: toward the robot for hot, away from it for cold |

If a step goes wrong:

- `reach to the sink faucet handle` stopped beside the stick: move the open hand onto it yourself (up, over, down, the same angles), no retry with System1
- `grasp the sink faucet handle` closed on nothing: grasp it yourself, no retry with System1
- `turn the sink faucet handle` stopped the water (the stick came upright): press its top back to the right yourself while it is held, then tip it yourself
- `turn the sink faucet handle` kept the water on but tipped it too little or the wrong way: tip it yourself, no retry with System1
- the arm is stretched out straight after a step (your moves are refused): do not drive while holding the stick; only `robot.home()` moves it
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the sink faucet handle, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the sink faucet handle", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the sink faucet handle`, `reach for the sink faucet handle`, `reach the sink faucet handle`, `reach to the left side of the sink faucet handle`, `reach toward the sink faucet handle`
- grasp: `grasp the sink faucet handle`
- pull: `pull the faucet handle backward`
- push: `push the faucet handle to the right`, `push the sink faucet handle to the right`, `push the sink faucet handle backward`, `push the faucet handle to the left`, `push the sink faucet handle forward`
- turn: `turn the sink faucet handle`, `turn the sink faucet handle to the right`, `turn the faucet handle`, `turn the faucet handle to the right`, `turn the sink faucet handle backward`
- press: `press against the sink faucet handle`
- retract: `retract the arm from the faucet handle`
