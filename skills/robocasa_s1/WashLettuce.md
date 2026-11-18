Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the sink faucet handle` | System1 once, then you | the hand is at the sink faucet handle, the one the task names - not a neighbouring one |
| 2 | `turn on the sink faucet handle` | System1 once, then you | the one the task names changed: the pointer turned, the light or display changed, or water runs |
| 3 | `retract the arm from the faucet` | System1 once, then you | the one the task names changed: the pointer turned, the light or display changed, or water runs |
| 4 | `reach to the colander` | System1 | the open hand is just at the colander, not touching or pushing it |
| 5 | `grasp the colander` | System1 | the fingers are closed around the colander (`state().holding`, the wrist picture) |
| 6 | `lift the colander` | System1 | the colander is clear of what it stood on, still in the fingers |
| 7 | `carry the colander to the sink` | System1 | the colander is still held and near the sink - not yet in place: the next step puts it there |
| 8 | `hold the colander under the running water` | you | what you wait for happened (look between `robot.wait(n)` calls of 50-100 steps) |

If a step goes wrong:

- `reach to the sink faucet handle` went to the wrong one or did not take: do it yourself, no retry with System1
- `turn on the sink faucet handle` went to the wrong one or did not take: do it yourself, no retry with System1
- `retract the arm from the faucet` went to the wrong one or did not take: do it yourself, no retry with System1
- `reach to the colander` stopped partway: `continue to reach to the colander`
- `grasp the colander` missed or slipped: open the fingers, then `grasp the colander again`
- `lift the colander` stopped partway: `continue to lift the colander`
- `carry the colander to the sink` stopped partway: `continue to carry the colander to the sink`
- a step still wrong after one retry: do it yourself, then give System1 the next step

One System1 step per cell, then look:

```python
r = robot.s1('reach to the sink faucet handle')
print(r)
print(robot.state())
robot.look()
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the sink faucet handle`, `reach to the colander`, `reach for the sink faucet handle`, `reach for the colander`, `reach for the colander on the counter`
- grasp: `grasp the colander`, `grasp the sink faucet handle`, `grasp the lettuce`, `grasp the faucet handle`
- pull: `pull the sink faucet handle`
- lift: `lift the colander`, `lift the colander to carry it to the running water in the sink`
- carry: `carry the colander to the sink`, `carry the colander to the running water in the sink`, `carry the colander under the running water in the sink`, `carry the colander under the running water`, `carry the colander to the running water`
- lower / release: `release the sink faucet handle`, `lower the colander under the running water in the sink`, `lower the colander under the running water`, `lower the colander into the sink under the running water`, `lower the colander into the sink`
- turn: `turn on the sink faucet handle`, `turn on the faucet handle`, `turn on the sink faucet`
- retract: `retract the arm from the faucet`, `retract from the sink faucet handle`, `retract from the sink faucet`, `retract the arm from the sink faucet`, `retract from the faucet`
