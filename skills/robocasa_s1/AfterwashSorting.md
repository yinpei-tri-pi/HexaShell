Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach for the first tomato in the sink` | System1 | the open hand is just above one of the pair the task names (not the odd food), not touching or pushing it |
| 2 | `grasp the first tomato` | System1 | the fingers are closed around the tomato at a width near its size (`state().holding`, the wrist picture) |
| 3 | `lift the tomato out of the sink` | System1 | the tomato is above the sink's rim, still in the fingers |
| 4 | `carry the tomato to the bowl on the left` | System1 | the tomato is still held and over or at the bowl on the left - not yet in it: the next step puts it there |
| 5 | `lower the tomato into the bowl on the left` | System1 | the tomato is down inside the bowl, below its rim, still in the fingers |
| 6 | `release the tomato into the bowl` | System1 | the fingers are open and the tomato lies inside the bowl, not on its rim |
| 7 | `retract the arm from the bowl` | System1 | the hand is clear of the bowl, nothing came with it |
| 8 | `reach for the second tomato in the sink` | System1 | the open hand is just above the other one of the pair, not the odd food |
| 9 | `grasp the second tomato` | System1 | the fingers are closed around it at a width near its size (`state().holding`, the wrist picture) |
| 10 | `lift the tomato out of the sink` | System1 | the tomato is above the sink's rim, still in the fingers |
| 11 | `carry the tomato to the bowl on the left` | System1 | still held and over the same bowl as the first one - not yet in it |
| 12 | `lower the tomato into the bowl on the left` | System1 | down inside the bowl beside the first tomato, still in the fingers |
| 13 | `release the tomato into the bowl` | System1 | both tomatoes lie inside that bowl, this one beside the first, not on top of it or on the rim |
| 14 | `retract the arm from the bowl` | System1 | the hand is clear of the bowl, nothing came with it |
| 15 | `reach for the lime in the sink` | System1 | the open hand is just above the odd food, not touching or pushing it |
| 16 | `grasp the lime` | System1, check closely | closed around the lime at a width near its size; closed above it, on its edge or on nothing (a small food against the basin wall) is a miss |
| 17 | `lift the lime out of the sink` | System1 | the lime is above the sink's rim, still in the fingers |
| 18 | `carry the lime to the bowl on the right` | System1 | still held and over the OTHER bowl, not the pair's - not yet in it |
| 19 | `lower the lime into the bowl on the right` | System1 | down inside that bowl, still in the fingers |
| 20 | `release the lime into the bowl` | System1 | the fingers are open and the lime lies inside the other bowl, not on its rim |
| 21 | `retract the arm from the bowl` | System1 | the hand is clear of the bowl, nothing came with it |
| 22 | `reach to the sink faucet handle` | System1 once, then you | the thin lever stick right of the spout is between the open fingers - not the spout or another handle |
| 23 | `push the sink faucet handle to turn off the water` | System1 once, then you | the blue stream under the spout is gone (zoom on it) and the stick stands upright |

If a step goes wrong:

- `reach for the first tomato in the sink` stopped partway: `continue to reach for the first tomato in the sink`
- `grasp the first tomato` missed or slipped: open the fingers, then `grasp the first tomato again`
- `lower the tomato into the bowl on the left` stopped high over the bowl: `continue to lower the tomato into the bowl on the left`
- `release the tomato into the bowl` left it on the other tomato or the rim: move it inside yourself, beside the first
- `grasp the lime` missed: grasp it yourself (a food against the basin wall: the hand tipped past straight down, as in the notes); then lift, carry, lower and release it yourself too - System1 let go of a hold made by your own calls
- `carry the lime to the bowl on the right` stopped short of a far bowl: `go to the bowl on the right` by a drive of your own, holding it, then the lowering by System1
- `reach to the sink faucet handle` went to the spout or did not end at the stick: do it yourself, no retry with System1
- `push the sink faucet handle to turn off the water` left the stream on: push the stick's top left yourself (the notes), no retry with System1
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the first tomato in the sink, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach for the first tomato in the sink", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the tomato in the sink`, `reach to the broccoli in the sink`, `reach for the onion in the sink`, `reach for the sink faucet handle`, `reach toward the sink faucet handle`
- grasp: `grasp the second tomato`, `grasp the avocado`, `grasp the onion`, `grasp the lemon wedge`, `grasp the sweet potato`
- lift: `lift the peach out of the sink`, `lift the eggplant`, `lift the avocado`, `lift the sweet potato`, `lift the mushroom`
- carry: `carry the avocado to the bowl on the right`, `carry the sweet potato to the bowl on the left`, `carry the lime to the bowl on the right`, `carry the mushroom to the left bowl`
- lower / release: `lower the lime into the bowl`, `lower the onion into the bowl`, `release the kiwi into the bowl`, `release the lemon wedge into the bowl`, `place the bell pepper into the bowl on the right`
- push / turn: `push the sink faucet handle to turn it off`, `push the sink faucet handle off`, `turn off the sink faucet handle`, `turn off the left sink faucet handle`, `turn off the right sink faucet handle`
- retract: `retract the arm from the bowl on the right`, `retract the arm from the bowl on the left`, `retract the arm`, `retract the arm from the white bowl`, `retract the arm from the faucet`
- navigate: `go to the bowl on the right`, `go to the sink faucet`
