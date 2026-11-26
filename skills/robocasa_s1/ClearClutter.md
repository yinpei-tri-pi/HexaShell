Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `go to the tomato` | you | the tomato (a produce item, not the other things there) is in front of the hand, within easy reach; skip this when it already is |
| 2 | `reach to the tomato on the counter` | System1 | the open hand is just above the tomato, not touching or pushing it or the thing beside it |
| 3 | `grasp the tomato` | System1 | the fingers are closed around the tomato at a width near its size, not pinching its edge (`state().holding`, the wrist picture) |
| 4 | `lift the tomato` | System1 | the tomato is clear of the counter, still in the fingers |
| 5 | `go to the sink` | you | the base stands in front of the sink, the tomato still held; skip this when the sink is within reach |
| 6 | `carry the tomato to the sink` | System1 | the tomato is still held and over the basin - not yet in it: the next step puts it there |
| 7 | `lower the tomato into the sink` | System1 | the tomato is down inside the basin, still in the fingers |
| 8 | `release the tomato` | System1 | the fingers are open and the tomato lies in the basin |
| 9 | `retract the arm from the sink` | System1 | the hand is clear of the sink; another produce item still on the counter: steps 1-9 for it, else step 10 |
| 10 | `reach to the sink faucet handle` | you | from the start pose, the open hand is around the thin lever stick right of the spout (the notes' two moves) |
| 11 | `push the sink faucet handle to turn it on` | you | the blue stream runs from the spout onto the produce, all of it in the basin and nothing else |
| 12 | `wait for the produce to rinse` | you | `robot.wait` with the stream on; the produce stays in the basin |
| 13 | `retract the arm from the sink faucet` | you | the hand is backed out of the faucet and homed; the stream still runs |
| 14 | `reach to the sink faucet handle` | System1 once, then you | the stick is between the open fingers - not the spout or the housing, the fingers not closed |
| 15 | `push the sink faucet handle to turn off the water` | System1 once, then you | the blue stream is gone (zoom on it) and the stick stands upright |
| 16 | `retract the arm from the sink faucet` | System1 | the hand is clear of the faucet; the stream is still off |
| 17 | `reach to the tomato in the sink` | System1 | the open hand is just above the tomato, not touching or pushing it |
| 18 | `grasp the tomato` | System1 | the fingers are closed around the tomato (`state().holding`, the wrist picture) |
| 19 | `lift the tomato out of the sink` | System1 | the tomato is above the sink's rim, still in the fingers |
| 20 | `go to the tray` | you | the base stands in front of the tray, the tomato still held; skip this when the tray is within reach |
| 21 | `carry the tomato to the tray` | System1 | the tomato is still held and over the tray - not yet on it |
| 22 | `lower the tomato onto the tray` | System1 | the tomato is down on the tray, well in from its rim and beside anything already there, still in the fingers |
| 23 | `release the tomato` | System1 | the fingers are open and the tomato rests on the tray by itself; another item still in the sink: back in front of the sink, steps 17-23 for it |

If a step goes wrong:

- `reach to the tomato on the counter` stopped partway: `continue to reach to the tomato on the counter`
- `grasp the tomato` missed, pinched an edge or slipped: open the fingers, then `grasp the tomato again`; missed again beside a tall thing: grasp it yourself (the notes: the hand tipped past straight down)
- a grasp you made with your own calls: lift, carry, lower and release that item yourself too - System1 let go of such holds
- `carry the tomato to the sink` stopped partway: `continue to carry the tomato to the sink`
- `lower the tomato into the sink` stopped high: `continue to lower the tomato into the sink`
- `push the sink faucet handle to turn it on` left the stream off: measure the stick's top again and redo the two moves and the push yourself (the notes)
- `reach to the sink faucet handle` (step 14) went to the spout or the housing, or closed the fingers: do it yourself, no retry with System1
- `push the sink faucet handle to turn off the water` left the stream on: push the stick's top left yourself (the notes), no retry with System1
- `lower the tomato onto the tray` stopped high: `continue to lower the tomato onto the tray`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 2):

```json
{"thought": "next, reach to the tomato on the counter, by System1: <why System1>", "judge": "subgoal_complete", "subgoal": "reach to the tomato on the counter", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the apple on the counter`, `reach to the lime on the counter`, `reach to the banana in the sink`, `reach to the eggplant in the sink`, `reach for the sink faucet handle`
- grasp: `grasp the avocado`, `grasp the apple`, `grasp the banana`, `grasp the eggplant`, `grasp the sink faucet handle`
- lift: `lift the pear`, `lift the onion`, `lift the onion out of the sink`, `lift the pear from the sink`, `lift the tomato`
- carry: `carry the potato to the sink`, `carry the apple to the sink`, `carry the avocado to the tray`, `carry the mushroom to the tray`, `carry the pear to the tray`
- lower / release: `lower the corn onto the tray`, `lower the orange onto the tray`, `release the banana in the sink`, `release the carrot in the sink`, `release the sweet potato onto the tray`
- push / turn: `turn the sink faucet handle on`, `turn on the sink faucet handle`, `push the sink faucet handle to turn it off`, `turn the sink faucet handle off`, `turn off the sink faucet handle`
- retract: `retract the arm`, `retract the arm from the sink`, `retract the arm from the tray`, `retract the arm from the faucet`, `retract the arm from the sink faucet`
- navigate: `go to the sink`, `go to the tomato`, `reposition the base to face the sink`, `reposition the base to face the tray`, `reposition the base to line up with the carrot`
