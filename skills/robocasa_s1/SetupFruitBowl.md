Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the left fridge door handle` | System1 | the open hand is just at the left fridge door handle, not touching or pushing it (it sometimes closes on it already: then go to the pull) |
| 2 | `grasp the left fridge door handle` | System1 | the fingers are closed around the left fridge door handle (`state().holding`, the wrist picture) |
| 3 | `pull the left fridge door open` | System1 | the left fridge door is open wide and stays there |
| 4 | `reach to the right fridge door handle` | System1 | the open hand is just at the right fridge door handle (a one-door fridge: skip to step 7) |
| 5 | `grasp the right fridge door handle` | System1 | the fingers are closed around the right fridge door handle (`state().holding`, the wrist picture) |
| 6 | `pull the right fridge door open` | System1 | the right fridge door is open wide; both fruits are in view |
| 7 | `move the base forward` | System1, check closely | the base stands square between the open doors, the fruit on the top shelf within easy reach ahead, no door touched |
| 8 | `reach to the peach on the upper fridge shelf` | System1 | the open hand is just at the first fruit the task names (on the top shelf), not pushing it |
| 9 | `grasp the peach` | System1 | the fingers are closed around the fruit's body (`state().holding`, the wrist picture) |
| 10 | `lift the peach` | System1 | the fruit is out of the fridge near the base, still in the fingers |
| 11 | `search for the bowl on the dining table` | you | the base has backed straight out from the fridge, and the bowl is in a picture and measured |
| 12 | `go to the bowl on the dining table` | you | the base stands square to the bowl from the stools' side, the bowl within easy reach ahead; the fruit still held |
| 13 | `carry the peach to the bowl on the dining table` | System1 | the fruit is still held and above the bowl - not yet in it: the next step puts it there |
| 14 | `lower the peach into the bowl` | System1, often needs one `continue to` | the fruit is down inside the bowl, over its middle, below the rim, still in the fingers |
| 15 | `release the peach` | System1 | the fingers are open and the fruit lies inside the bowl |
| 16 | `retract the arm from the bowl` | System1 | the hand is well up and back from the bowl, nothing came with it |
| 17 | `go back to the fridge` | you | the base is back where the first fruit was picked, the second fruit within easy reach ahead |
| 18 | `reach to the pear on the lower fridge shelf` | System1 | the open hand is just at the second fruit the task names (on the shelf below), not pushing it |
| 19 | `grasp the pear` | System1 | the fingers are closed around the fruit's body (`state().holding`, the wrist picture) |
| 20 | `lift the pear` | System1 | the fruit is out of the fridge near the base, still in the fingers |
| 21 | `go to the bowl on the dining table` | you | the base is back at the pose of the first placement, the bowl within easy reach ahead |
| 22 | `carry the pear to the bowl on the dining table` | System1 | the fruit is still held and above the bowl, beside the first fruit - not yet in it |
| 23 | `lower the pear into the bowl` | System1, often needs one `continue to` | the fruit is down inside the bowl, below the rim, still in the fingers |
| 24 | `release the pear` | System1 | the fingers are open and both fruits lie inside the bowl |
| 25 | `retract the arm from the bowl` | System1 | the hand is well away from the bowl (the task ends here once both are in) |

If a step goes wrong:

- `reach to the left fridge door handle` stopped partway: `continue to reach to the left fridge door handle`
- `grasp the left fridge door handle` missed or slipped: open the fingers, then `grasp the left fridge door handle again`
- `pull the left fridge door open` stopped partway: `continue to pull the left fridge door open`
- `move the base forward` stopped short, went too far or turned the base: drive it yourself (`robot.drive`)
- `grasp the peach` missed or slipped: open the fingers, then `grasp the peach again`
- `lift the peach` stopped partway: `continue to lift the peach`
- `carry the peach to the bowl on the dining table` stopped partway: `continue to carry the peach to the bowl on the dining table`
- `lower the peach into the bowl` stopped over the rim: `continue to lower the peach into the bowl`
- a fruit dropped: pick it up yourself, not with System1
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the left fridge door handle, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the left fridge door handle", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the right fridge door handle`, `reach to the left fridge door handle`, `reach to the peach`, `reach to the fridge door handle`, `reach to the banana`
- grasp: `grasp the peach`, `grasp the banana`, `grasp the apple`, `grasp the orange`, `grasp the tangerine`
- pull: `pull the left fridge door open`, `pull the right fridge door open`, `pull the fridge door open`, `pull the apple out of the fridge`, `pull the orange out of the fridge`
- push: `push the left fridge door the rest of the way open`, `push the fridge door the rest of the way open`, `push the right fridge door the rest of the way open`
- lift: `lift the peach`, `lift the pear`, `lift the banana`, `lift the kiwi`, `lift the tangerine`
- carry: `carry the banana to the bowl`, `carry the peach to the bowl`, `carry the orange to the bowl`, `carry the tangerine to the bowl`, `carry the kiwi to the bowl`
- lower / release: `place the orange into the bowl`, `place the kiwi into the bowl`, `place the pear into the bowl`, `place the banana into the bowl`, `release the apple into the bowl`
- retract: `retract the arm`, `retract the arm from the bowl`, `retract the arm with the peach`, `retract the arm with the banana`, `retract the arm with the kiwi`
- navigate: `go to the bowl on the dining table`, `search for the bowl on the dining table`, `search for the fridge`, `go to the fridge`, `go back to the fridge`
