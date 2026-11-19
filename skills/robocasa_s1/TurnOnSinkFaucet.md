Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the sink faucet handle` | System1 once, then you | the hand is at the sink faucet handle, the one the task names - not a neighbouring one |
| 2 | `turn on the sink faucet handle` | System1 once, then you | the one the task names changed: the pointer turned, the light or display changed, or water runs |

If a step goes wrong:

- `reach to the sink faucet handle` went to the wrong one or did not take: do it yourself, no retry with System1
- `turn on the sink faucet handle` went to the wrong one or did not take: do it yourself, no retry with System1
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the sink faucet handle, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the sink faucet handle", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the sink faucet handle`, `reach for the sink faucet handle`, `reach toward the sink faucet handle`, `reach the sink faucet handle`, `reach towards the sink faucet handle`
- grasp: `grasp the sink faucet handle`
- pull: `pull the sink faucet handle to turn on the water`, `pull the sink faucet handle to turn it on`, `pull the sink faucet handle to turn it off`, `pull the sink faucet handle backward`, `pull the sink faucet handle to turn off the water`
- push: `push the sink faucet handle to turn it off`, `push the sink faucet handle`, `push the sink faucet handle to turn off the water`, `push the sink faucet handle backward`, `push the sink faucet handle to the right`
- lower / release: `release the sink faucet handle`
- turn: `turn on the sink faucet handle`, `turn off the sink faucet handle`, `turn the sink faucet handle`, `turn the sink faucet handle off`, `turn the sink faucet handle to turn on the water`
- press: `press against the sink faucet handle`, `press the sink faucet handle down`
- retract: `retract from the sink faucet handle`, `retract the arm from the sink faucet handle`, `retract the arm`, `retract the arm from the faucet`
- navigate: `reposition the base to align with the sink faucet handle`, `reposition the base to line up with the sink faucet handle`, `go to the sink faucet handle`
