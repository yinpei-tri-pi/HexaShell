Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `go to the pot` | you | the pot is straight ahead of the base, both its handles in view |
| 2 | `reach to the right pot handle` | System1 | the open hand is just at the pot's handle on the side away from the sink, not pushing the pot |
| 3 | `grasp the right pot handle` | System1 | the fingers are closed on the handle (`state().holding`) and the pot did not move |
| 4 | `lift the pot` | System1 | the pot is clear of the counter, level, the tomato still inside |
| 5 | `go to the sink` | you | the base is back in front of the basin, the pot still held and level |
| 6 | `carry the pot over the sink` | System1 | the pot is held over the open middle of the basin, not over its rim or the faucet |
| 7 | `tilt the pot to dump the tomato into the sink` | System1, often needs one `continue to` | the tomato lies in the basin and the pot is empty (the wrist picture) |
| 8 | `tilt the pot back upright` | you | the pot hangs level again, opening up, still held - the hand back at the angles it had at the grasp |
| 9 | `go to the counter next to the sink` | you | the pot, level and still held, is over bare counter just beside the basin |
| 10 | `lower the pot onto the counter` | System1, check closely | the pot stands upright on the counter, still in the fingers - not tipped |
| 11 | `release the pot` | System1 | the fingers are open and the pot stands upright where it was set |
| 12 | `retract the arm from the pot` | System1 | the hand is clear of the pot, nothing came with it |
| 13 | `go to the sink faucet` | you | the base is square in front of the sink, the lever stick right of the spout in view |
| 14 | `reach to the sink faucet handle` | System1 once, then you | the hand is at the thin lever stick right of the spout - not at the spout |
| 15 | `turn on the sink faucet` | System1 once, then you | water runs (a blue stream) with the tomato in the basin; hold still a little with `robot.wait` before the next step |
| 16 | `turn off the sink faucet` | System1 once, then you | the stream is gone and the stick stands upright again |
| 17 | `reach to the tomato in the sink` | System1 | the open hand is just above the tomato, the fingers either side of it, not on the rim or the spout |
| 18 | `grasp the tomato in the sink` | you | the fingers are closed around the tomato (`state().holding`, the wrist picture), not a thin pinch at its edge |
| 19 | `lift the tomato out of the sink` | System1, check closely | the tomato is above the counter, still in the fingers, the hand clear of the spout and the rim |
| 20 | `carry the tomato to the pot` | System1 | the tomato is still held and over the pot's opening - not yet in place: the next step puts it there |
| 21 | `lower the tomato into the pot` | System1 | the tomato is down inside the pot, below its rim, still in the fingers |
| 22 | `release the tomato into the pot` | System1 | the fingers are open and the tomato rests inside the pot, not on its rim |

If a step goes wrong:

- `reach to the right pot handle` stopped partway: `continue to reach to the right pot handle`
- `grasp the right pot handle` missed or slipped: open the fingers, then `grasp the right pot handle again`
- `tilt the pot to dump the tomato into the sink` left the tomato in the pot: `continue to tilt the pot to dump the tomato into the sink`, then hold still a little with `robot.wait`
- `lower the pot onto the counter` tipped the pot instead: level the hand yourself and lower it straight down
- `reach to the sink faucet handle` went to the spout or closed beside the stick: do it yourself, no retry with System1
- `turn on the sink faucet` gave no stream: do it yourself, no retry with System1
- `turn off the sink faucet` left the stream running: do it yourself, no retry with System1
- `reach to the tomato in the sink` stopped high, on the rim or under the spout: reach it yourself from straight above
- `lift the tomato out of the sink` stopped low under the spout: move it sideways off the spout, then straight up, yourself
- `carry the tomato to the pot` stopped partway: `continue to carry the tomato to the pot`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 2):

```json
{"thought": "<what the last step did>; next, reach to the right pot handle, by System1: <why System1>", "judge": "subgoal_complete", "subgoal": "reach to the right pot handle", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the sink faucet handle`, `reach to the pot`, `reach for the sink faucet handle`, `reach for the pot`, `reach to the bell pepper in the sink`
- grasp: `grasp the pot`, `grasp the sink faucet handle`, `grasp the tomato`, `grasp the broccoli`, `grasp the bell pepper`
- tilt: `tilt the pot to dump the bell pepper`, `tilt the pot to dump the broccoli`, `tilt the pot to dump the lemon`, `tilt the pot to dump the squash into the sink`, `tilt the pot back upright`
- pull: `pull the faucet handle to turn on the water`, `pull the sink faucet handle to turn on the water`, `pull the handle to turn on the water`, `pull the faucet handle forward to turn off the water`, `pull the faucet handle to turn off the water`
- push: `push the faucet handle to turn off the water`, `push the sink faucet handle to turn off the water`, `push the sink faucet handle to turn it off`, `push the faucet handle to turn on the water`, `push the sink faucet handle`
- lift: `lift the pot`, `lift the sweet potato`, `lift the corn out of the sink`, `lift the tomato out of the sink`, `lift the mushroom`
- carry: `carry the pot to the counter`, `carry the pot to the sink`, `carry the pot back to the counter`, `carry the pot over the sink`, `carry the tomato to the pot`
- lower / release: `release the pot`, `release the sink faucet handle`, `release the pot on the counter`, `lower the pot into the sink`, `lower the pot to the counter`
- turn: `turn the sink faucet handle`, `turn the sink faucet handle to turn on the water`, `turn the sink faucet handle off`, `turn the sink faucet handle to turn off the water`, `turn off the sink faucet`
- retract: `retract the arm`, `retract the arm from the faucet`, `retract the arm from the pot`, `retract from the faucet handle`, `retract the arm from the sink faucet handle`
