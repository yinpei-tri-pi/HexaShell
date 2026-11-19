Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the pan` | System1, check closely | the open hand is just at the pan, not touching or pushing it |
| 2 | `grasp the pan` | System1 | the fingers are closed around the pan (`state().holding`, the wrist picture) |
| 3 | `pull the pan out of the cabinet` | System1 | the pan came out |
| 4 | `search for the stove` | System1 | the stove is ahead of the base, in view of the cameras |
| 5 | `go to the stove` | System1, check closely | the stove is ahead of the base, in view of the cameras |
| 6 | `carry the pan to the front right burner` | System1 | the pan is still held and near the front right burner - not yet in place: the next step puts it there |
| 7 | `lower the pan onto the burner` | System1 | the pan is down on the burner, still in the fingers |
| 8 | `release the pan` | System1 | the fingers are open and the pan stayed where it was set |
| 9 | `reach to the shrimp on the plate` | System1 | the open hand is just at the shrimp, not touching or pushing it |
| 10 | `grasp the shrimp` | System1 | the fingers are closed around the shrimp (`state().holding`, the wrist picture) |
| 11 | `lift the shrimp` | System1 | the shrimp is clear of what it stood on, still in the fingers |
| 12 | `carry the shrimp to the pan` | System1, check closely | the shrimp is still held and near the pan - not yet in place: the next step puts it there |
| 13 | `lower the shrimp onto the pan` | System1 | the shrimp is down on the pan, still in the fingers |
| 14 | `release the shrimp` | System1 | the fingers are open and the shrimp stayed where it was set |
| 15 | `retract the arm from the pan` | System1 | the hand is clear of the fixture, nothing came with it |
| 16 | `reach for the stove front-right knob` | System1 once, then you | the hand is at the stove front-right knob, the one the task names - not a neighbouring one |
| 17 | `grasp the stove front-right knob` | System1 once, then you | the fingers are on the stove front-right knob, the one the task names |
| 18 | `turn on the stove front-right knob counterclockwise` | System1 once, then you | the one the task names changed: the pointer turned, the light or display changed, or water runs |

If a step goes wrong:

- `reach to the pan` stopped partway: `continue to reach to the pan`
- `grasp the pan` missed or slipped: open the fingers, then `grasp the pan again`
- `pull the pan out of the cabinet` stopped partway: `continue to pull the pan out of the cabinet`
- `search for the stove` stopped partway: `continue to search for the stove`
- `go to the stove` stopped partway: `continue to go to the stove`
- `carry the pan to the front right burner` stopped partway: `continue to carry the pan to the front right burner`
- `lower the pan onto the burner` stopped partway: `continue to lower the pan onto the burner`
- `lift the shrimp` stopped partway: `continue to lift the shrimp`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the pan, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the pan", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the pan`, `reach for the pan`, `reach to the pan in the cabinet`, `reach for the pan in the cabinet`, `reach to the stove rear-right knob`
- grasp: `grasp the pan`, `grasp the fish`, `grasp the chicken drumstick`, `grasp the steak`, `grasp the shrimp`
- pull: `pull the pan out of the cabinet`, `pull the pan out of the shelf`, `pull the pan out of the cabinet toward the rear right burner`, `pull the pan from the shelf`, `pull the pan from the cabinet shelf`
- lift: `lift the chicken drumstick`, `lift the fish`, `lift the steak`, `lift the fish off the plate`, `lift the shrimp`
- carry: `carry the chicken drumstick to the pan`, `carry the pan to the rear right burner`, `carry the steak to the pan`, `carry the pan to the rear left burner`, `carry the shrimp to the pan`
- lower / release: `release the pan`, `release the pan onto the burner`, `release the chicken drumstick onto the pan`, `release the fish onto the pan`, `release the steak onto the pan`
- turn: `turn on the stove front-left knob counterclockwise`, `turn on the stove rear-right knob counterclockwise`, `turn on the stove rear-left knob counterclockwise`, `turn on the stove front-right knob counterclockwise`, `turn on the knob counterclockwise`
- retract: `retract the arm from the pan`, `retract the arm`, `retract the pan from the cabinet`, `retract the arm with the pan`, `retract the arm from the stove`
- navigate: `go to the stove`, `search for the stove`, `go to the rear right burner on the stove`, `search for the rear right burner on the stove`, `search for the fish on the counter`
