Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the sink faucet handle` | System1 once, then you | the open fingers are either side of the thin lever stick just right of the spout (zoom the wrist picture), not at the spout, a cabinet handle or a paper-towel holder |
| 2 | `turn off the sink faucet handle` | System1 once, then you | the stream under the spout has stopped (zoom on it); the stick's top moved a little to the left |

If a step goes wrong:

- `reach to the sink faucet handle` went to something else: do it yourself, no retry with System1
- `turn off the sink faucet handle` left the water running: push the stick's top a little to the left yourself, short and slow, no retry with System1
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the sink faucet handle, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the sink faucet handle", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the sink faucet handle`, `reach for the sink faucet handle`, `reach toward the sink faucet handle`, `reach the sink faucet handle`, `reach towards the sink faucet handle`
- grasp: `grasp the sink faucet handle`
- pull: `pull the sink faucet handle to turn it off`, `pull the sink faucet handle to turn off the water`, `pull the sink faucet handle backward`
- push: `push the sink faucet handle to turn it off`, `push the sink faucet handle`, `push the sink faucet handle to turn off the water`, `push the sink faucet handle backward`, `push the sink faucet handle left`
- lower / release: `release the sink faucet handle`
- turn: `turn off the sink faucet handle`, `turn the sink faucet handle off`, `turn the sink faucet handle`, `turn off the faucet handle`, `turn the faucet handle off`
- press: `press against the sink faucet handle`, `press the sink faucet handle down`
- retract: `retract from the sink faucet handle`, `retract the arm from the sink faucet handle`, `retract the arm`
- navigate: `reposition the base to align with the sink faucet handle`, `reposition the base to line up with the sink faucet handle`, `go to the sink faucet handle`
