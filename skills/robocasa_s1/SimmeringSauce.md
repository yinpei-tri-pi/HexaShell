Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `go to the pan` | you | the pan's handle is ahead of the base, within easy reach |
| 2 | `reach for the pan handle` | System1 | the open hand is just at the pan's handle, not touching or pushing it |
| 3 | `grasp the pan handle` | System1 | the fingers are closed around the handle (`state().holding`, the wrist picture) |
| 4 | `lift the pan` | System1 | the pan is clear of the counter, level, still in the fingers |
| 5 | `go to the stove` | you | the burner the task names is ahead of the base, the pan still held |
| 6 | `carry the pan to the front right burner` | System1, check closely | the pan's bowl is over the burner the task names (count it on the whole cooktop), still held - not yet down |
| 7 | `lower the pan onto the front right burner` | System1 | the pan is down on that burner, its bowl centred on it, still in the fingers |
| 8 | `release the pan` | System1 | the fingers are open and the pan sits flat on that burner |
| 9 | `retract the arm from the pan` | System1 | the hand is clear of the handle, the pan did not move |
| 10 | `reach for the tomato` | System1 | the open hand is just at the tomato, not touching or pushing it |
| 11 | `grasp the tomato` | System1 | the fingers are closed around the tomato (`state().holding`, the wrist picture) |
| 12 | `lift the tomato` | System1 | the tomato is clear of the counter, still in the fingers |
| 13 | `carry the tomato to the pan` | System1 | the tomato is still held above the pan - not yet in it: the next step puts it there |
| 14 | `lower the tomato into the pan` | System1 | the tomato is down inside the pan near its middle, still in the fingers |
| 15 | `release the tomato` | System1 | the fingers are open and the tomato lies in the pan |
| 16 | `retract the arm from the pan` | System1 | the hand is clear, the tomato stayed in the pan |
| 17 | `reach for the onion` | System1 | the open hand is just at the onion, not touching or pushing it |
| 18 | `grasp the onion` | System1 | the fingers are closed around the onion (`state().holding`, the wrist picture) |
| 19 | `lift the onion` | System1 | the onion is clear of the counter, still in the fingers |
| 20 | `carry the onion to the pan` | System1 | the onion is still held above the pan - not yet in it: the next step puts it there |
| 21 | `lower the onion into the pan beside the tomato` | System1, check closely | the onion is down in the pan beside the tomato, not over it, still in the fingers |
| 22 | `release the onion` | System1 | the fingers are open; the onion and the tomato both lie in the pan, neither on the rim |
| 23 | `retract the arm from the pan` | System1 | the hand is clear, both vegetables stayed in the pan |
| 24 | `reach for the stove front-right knob` | System1 once, then you | the hand is at the knob of the burner the task names (its diagram's dot) - not a neighbouring knob or an oven dial |
| 25 | `grasp the stove front-right knob` | System1 once, then you | the fingers are closed on that knob |
| 26 | `turn on the stove front-right knob counterclockwise` | System1 once, then you | that knob's pointer turned well away from off, and its burner lit |

If a step goes wrong:

- `reach for the pan handle` stopped partway: `continue to reach for the pan handle`
- `grasp the pan handle` missed or slipped: open the fingers, then `grasp the pan handle again`
- `lift the pan` stopped partway: `continue to lift the pan`
- `carry the pan to the front right burner` went over another burner: shift the pan yourself to the named one, then `lower the pan onto the front right burner`
- `lower the pan onto the front right burner` stopped partway: `continue to lower the pan onto the front right burner`
- the tomato or the onion out of easy reach: `go to the onion` yourself, then the reach; with it lifted, `go to the pan` back
- `lower the onion into the pan beside the tomato` hovers over the tomato: lower it yourself a few cm toward the free side
- `reach for the stove front-right knob` went to the wrong one or did not take: do it yourself, no retry with System1; on a front panel it went wrong in every pilot try: reach it yourself there
- `grasp the stove front-right knob` went to the wrong one or did not take: do it yourself, no retry with System1
- `turn on the stove front-right knob counterclockwise` went to the wrong one or did not take: do it yourself, no retry with System1
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 2):

```json
{"thought": "<what the last step did>; next, reach for the pan handle, by System1: <why System1>", "judge": "subgoal_complete", "subgoal": "reach for the pan handle", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach for the pan`, `reach for the onion`, `reach for the tomato`, `reach to the pan`, `reach to the onion`
- grasp: `grasp the onion`, `grasp the tomato`, `grasp the pan`, `grasp the stove front-right knob`, `grasp the stove rear-right knob`
- lift: `lift the onion`, `lift the pan`, `lift the tomato`
- carry: `carry the tomato to the pan`, `carry the onion to the pan`, `carry the pan to the front right burner`, `carry the pan to the front left burner`, `carry the pan to the rear right burner`
- lower / release: `release the tomato into the pan`, `release the pan`, `release the onion into the pan`, `lower the onion into the pan`, `place the onion in the pan`
- turn: `turn on the stove front-right knob counterclockwise`, `turn on the stove front-left knob counterclockwise`, `turn on the stove rear-right knob counterclockwise`, `turn on the stove rear-left knob counterclockwise`, `turn on the stove rear-left knob`
- retract: `retract the arm from the pan`, `retract the arm`, `retract from the pan`, `retract the arm from the onion`
- navigate: `go to the onion on the counter`, `search for the onion on the counter`, `go back to the pan on the stove`, `search for the stove`, `go to the stove`
