Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the sink faucet handle` | System1 once, then you | the hand is at the sink faucet handle, the one the task names - not a neighbouring one |
| 2 | `turn on the sink faucet handle` | System1 once, then you | the one the task names changed: the pointer turned, the light or display changed, or water runs |
| 3 | `retract from the sink faucet handle` | System1 once, then you | the one the task names changed: the pointer turned, the light or display changed, or water runs |
| 4 | `reach to the sink spout` | System1 once, then you | the hand is at the sink spout, the one the task names - not a neighbouring one |
| 5 | `grasp the sink spout` | System1 once, then you | the fingers are on the sink spout, the one the task names |
| 6 | `swivel the sink spout right` | System1 once, then you | the one the task names changed: the pointer turned, the light or display changed, or water runs |
| 7 | `swivel the sink spout left` | System1 once, then you | the one the task names changed: the pointer turned, the light or display changed, or water runs |

If a step goes wrong:

- `reach to the sink faucet handle` went to the wrong one or did not take: do it yourself, no retry with System1
- `turn on the sink faucet handle` went to the wrong one or did not take: do it yourself, no retry with System1
- `retract from the sink faucet handle` went to the wrong one or did not take: do it yourself, no retry with System1
- `grasp the sink spout` went to the wrong one or did not take: do it yourself, no retry with System1
- `swivel the sink spout right` went to the wrong one or did not take: do it yourself, no retry with System1
- a step still wrong after one retry: do it yourself, then give System1 the next step

One System1 step per cell, then look:

```python
r = robot.s1('reach to the sink faucet handle')
print(r)
print(robot.state())
robot.look()
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the sink faucet handle`, `reach to the sink spout`, `reach for the sink faucet handle`, `reach toward the sink spout`, `reach for the sink spout`
- grasp: `grasp the sink spout`, `grasp the sink faucet handle`
- pull: `pull the sink spout to the right`, `pull the sink spout to the left`, `slide the sink spout to the right`, `slide the sink spout to the left`, `slide the sink spout left`
- push: `push the sink spout to the left`, `push the sink spout to the right`, `push the sink spout right`, `push the sink faucet handle`, `push the sink spout left`
- lower / release: `release the sink faucet handle`, `release the handle`
- turn: `turn on the sink faucet handle`, `turn the sink faucet handle`
- retract: `retract from the sink faucet handle`, `retract the arm from the faucet handle`, `retract the arm from the sink faucet handle`, `retract the arm from the handle`, `retract the arm`
