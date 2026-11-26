Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `go to the croissant on the counter` | you | the croissant on its plate is ahead of the base, within easy reach |
| 2 | `reach to the croissant` | System1 | the open hand is just above the croissant, not touching or pushing it |
| 3 | `grasp the croissant` | System1 | the fingers are closed around the croissant's middle, not the plate (`state().holding`, the wrist picture) |
| 4 | `lift the croissant` | System1 | the croissant is clear of the plate, the plate stayed down, still in the fingers |
| 5 | `go to the pan on the stove` | you | the pan is ahead of the base within easy reach, the croissant still held (skip this step when it already is) |
| 6 | `carry the croissant to the pan` | System1 | the croissant is still held above the pan's bowl - not yet in it: the next step puts it there |
| 7 | `lower the croissant onto the pan` | System1 | the croissant is down in the pan near its middle, still in the fingers |
| 8 | `release the croissant` | System1 | the fingers are open and the croissant lies in the pan, not on the rim or the handle |
| 9 | `retract the arm from the pan` | System1 | the hand is clear of the pan, the croissant stayed in it |
| 10 | `reposition the base to align with the stove knobs` | you | the base stands square to the stove, beside and behind the knob of the pan's burner, the arm reaching it with room to spare |
| 11 | `reach to the stove rear-right knob` | you | the open hand is at the knob of the burner under the pan (its diagram's dot) - not a neighbouring knob or an oven dial |
| 12 | `grasp the stove rear-right knob` | System1 once, then you | the fingers are closed on that knob |
| 13 | `turn on the stove rear-right knob counterclockwise` | System1 once, then you | that knob's pointer turned well away from off, and the burner under the pan lit |

If a step goes wrong:

- `reach to the croissant` stopped partway: `continue to reach to the croissant`
- `grasp the croissant` missed or slipped: open the fingers, then `grasp the croissant again`
- `lift the croissant` stopped partway: `continue to lift the croissant`
- `carry the croissant to the pan` stopped partway: `continue to carry the croissant to the pan`
- `lower the croissant onto the pan` stopped partway: `continue to lower the croissant onto the pan`
- `grasp the stove rear-right knob` went to the wrong one or did not take: do it yourself, no retry with System1
- `turn on the stove rear-right knob counterclockwise` went to the wrong one or did not take: do it yourself, no retry with System1
- the knob turned and the burner lit, but no SUCCESS: open the fingers, then `retract the arm from the stove knob` yourself, straight back
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 2):

```json
{"thought": "<what the last step did>; next, reach to the croissant, by System1: <why System1>", "judge": "subgoal_complete", "subgoal": "reach to the croissant", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the croissant`, `reach for the croissant`, `reach to the stove front-left knob`, `reach for the stove rear-right knob`, `reach to the stove front-right knob`
- grasp: `grasp the croissant`, `grasp the stove rear-right knob`, `grasp the stove rear-left knob`, `grasp the stove front-right knob`, `grasp the stove front-left knob`
- lift: `lift the croissant`
- carry: `carry the croissant to the pan`, `carry the croissant to the pan on the right burner`, `carry the croissant over the pan`, `carry the croissant to the pan on the stove`
- lower / release: `release the croissant onto the pan`, `lower the croissant onto the pan`, `place the croissant onto the pan`, `lower the croissant to the pan`, `release the croissant`
- turn: `turn on the stove front-left knob counterclockwise`, `turn on the stove front-right knob counterclockwise`, `turn on the stove rear-right knob counterclockwise`, `turn on the stove rear-left knob counterclockwise`, `turn on the stove rear-center knob counterclockwise`
- retract: `retract the arm from the pan`, `retract the arm`, `retract the arm from the stove knob`, `retract the arm from the knob`, `retract the arm from the pan on the stove`
- navigate: `search for the croissant on the counter`, `go to the croissant on the counter`, `search for the pan on the stove`, `go to the pan on the stove`, `reposition the base to align with the stove knobs`
