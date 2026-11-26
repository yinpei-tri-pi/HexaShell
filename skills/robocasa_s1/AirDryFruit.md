Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach for the kiwi in the sink` | System1 | the open hand is just above the kiwi (the one this step names, when there are several), not touching or pushing it |
| 2 | `grasp the kiwi` | System1 | the fingers are closed around the kiwi at a width near its size (`state().holding`, the wrist picture) |
| 3 | `lift the kiwi out of the sink` | System1 | the kiwi is above the sink's rim, still in the fingers |
| 4 | `carry the kiwi to the cutting board` | System1 | the kiwi is still held and over the cutting board - not yet down: the next step puts it there |
| 5 | `lower the kiwi to the cutting board` | System1, often needs one `continue to` | the kiwi nearly touches the board, well inside its edges and clear of the fruit already there, still in the fingers (it often stops high: compare with the board's measured top) |
| 6 | `release the kiwi on the cutting board` | System1 | the fingers are open and the kiwi rests on the board by itself, not rolling, not on another fruit |
| 7 | `retract the arm from the cutting board` | System1 | the hand is well away from the board and the fruit stayed; another fruit named still in the sink: steps 1-7 for it, else step 8 |
| 8 | `reach to the sink faucet handle` | System1 once, then you | the thin lever stick right of the spout is between the open fingers - not the spout or another handle |
| 9 | `push the sink faucet handle to turn off the water` | System1 once, then you | the blue stream under the spout is gone (zoom on it) and the stick stands upright |

If a step goes wrong:

- `reach for the kiwi in the sink` stopped partway: `continue to reach for the kiwi in the sink`
- `grasp the kiwi` missed or slipped: open the fingers, then `grasp the kiwi again`
- `lift the kiwi out of the sink` stopped partway: `continue to lift the kiwi out of the sink`
- `carry the kiwi to the cutting board` stopped partway: `continue to carry the kiwi to the cutting board`
- `lower the kiwi to the cutting board` stopped high over the board: `continue to lower the kiwi to the cutting board`
- `release the kiwi on the cutting board` left it on the board's edge or on another fruit: move it onto bare board yourself
- a grasp you made with your own calls: lift, carry, lower and release that fruit yourself too - System1 let go of such holds
- `reach to the sink faucet handle` went to the spout or did not end at the stick: do it yourself, no retry with System1
- `push the sink faucet handle to turn off the water` left the stream on: push the stick's top left yourself (the notes), no retry with System1
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the kiwi in the sink, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach for the kiwi in the sink", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach for the pear in the sink`, `reach for the orange in the sink`, `reach for the peach`, `reach for the mango`, `reach for the sink faucet handle`
- grasp: `grasp the pear`, `grasp the peach`, `grasp the orange`, `grasp the mango`, `grasp the tangerine`
- lift: `lift the pear out of the sink`, `lift the kiwi`, `lift the orange`, `lift the banana`, `lift the tangerine`
- carry: `carry the pear to the cutting board`, `carry the mango to the cutting board`, `carry the tangerine to the cutting board`, `carry the orange to the cutting board`
- lower / release: `lower the peach to the cutting board`, `lower the mango to the cutting board`, `lower the pear onto the cutting board`, `release the mango on the cutting board`, `release the peach on the cutting board`
- push / turn: `push the sink faucet handle to turn it off`, `push the sink faucet handle off`, `push the sink faucet handle`, `turn off the sink faucet handle`, `turn off the left sink faucet handle`
- retract: `retract the arm from the cutting board`, `retract from the cutting board`, `retract the arm from the peach`, `retract the arm from the kiwi`, `retract the arm from the tangerine`
