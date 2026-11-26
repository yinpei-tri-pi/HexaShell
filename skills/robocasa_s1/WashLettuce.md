Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the sink faucet handle` | System1 once, then you | the hand is at the thin lever beside the spout, not the spout (measure the lever's top first) |
| 2 | `turn on the sink faucet handle` | System1 once, then you | a blue column runs from the spout into the basin |
| 3 | `retract the arm from the faucet` | System1 | the hand is clear, the water still runs (fingers on the lever: open them first) |
| 4 | `reach to the colander` | System1 | the open hand is at the colander's near rim, not over the lettuce |
| 5 | `grasp the colander` | System1, check closely | the fingers are closed on the rim (`state().holding`) |
| 6 | `lift the colander` | System1 | the colander, the lettuce in it, is clear of the counter |
| 7 | `carry the colander to the running water in the sink` | System1 | the colander is over the basin, the stream on the lettuce - the task often ends here |
| 8 | `lower the colander under the running water in the sink` | you | the lettuce's middle is under the stream, the colander held level in the basin |
| 9 | `hold the colander under the running water` | you | the task ended (look between `robot.wait(n)` calls of 50-100 steps) |

If a step goes wrong:

- `turn on the sink faucet handle` did not take: no System1 retry, only the notes' two fixes (fingers still on the lever: arc it over; else re-measure its top, then contact moves and push)
- `grasp the colander` missed: open the fingers, then `grasp the colander again`; missed again: grasp the rim yourself (the notes)
- `lift the colander` came up with the lettuce alone: carry on with it - held under the stream counts
- the colander slipped out: grasp its rim again yourself; the lettuce fell loose into the basin: push it under the stream, do not lift it
- the held colander BLOCKED in the basin: up a little, slide it level; never let go

A System1 turn (step 1):

```json
{"thought": "next, reach to the sink faucet handle, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the sink faucet handle", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach for the sink faucet handle`, `reach for the colander`, `reach for the colander on the counter`
- grasp: `grasp the sink faucet handle`, `grasp the lettuce`, `grasp the faucet handle`
- pull: `pull the sink faucet handle`
- lift: `lift the colander to carry it to the running water in the sink`
- carry: `carry the colander to the sink`, `carry the colander under the running water in the sink`, `carry the colander under the running water`, `carry the colander to the running water`
- lower / release: `release the sink faucet handle`, `lower the colander under the running water`, `lower the colander into the sink under the running water`, `lower the colander into the sink`
- turn: `turn on the faucet handle`, `turn on the sink faucet`
- retract: `retract from the sink faucet handle`, `retract from the sink faucet`, `retract the arm from the sink faucet`, `retract from the faucet`
