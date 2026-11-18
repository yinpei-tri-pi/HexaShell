System1 has not done this task as a whole; it knows each of its steps from other tasks.

Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `back the base up slightly` | System1 | the hand is clear of the fixture, nothing came with it |
| 2 | `reach to the fridge door handle` | System1, check closely | the open hand is just at the fridge door handle, not touching or pushing it |
| 3 | `grasp the fridge door handle` | System1 | the fingers are closed around the fridge door handle (`state().holding`, the wrist picture) |
| 4 | `pull the fridge door open` | System1, check closely | the fridge door is open wide |
| 5 | `move the base forward` | System1 | the open hand is just at the base forward, not touching or pushing it |
| 6 | `reach to the lemon wedge` | System1 | the open hand is just at the lemon wedge, not touching or pushing it |
| 7 | `grasp the lemon wedge` | System1 | the fingers are closed around the lemon wedge (`state().holding`, the wrist picture) |
| 8 | `lift the lemon wedge` | System1 | the lemon wedge is clear of what it stood on, still in the fingers |
| 9 | `retract the lemon wedge` | System1 | the hand is clear of the fixture, nothing came with it |
| 10 | `search for the glass of lemonade on the counter` | System1 | the glass of lemonade is ahead of the base, in view of the cameras |
| 11 | `go to the glass of lemonade on the counter` | System1, check closely | the glass of lemonade is ahead of the base, in view of the cameras |
| 12 | `carry the lemon wedge to the glass of lemonade` | you | the lemon wedge is still held and near the glass of lemonade - not yet in place: the next step puts it there |
| 13 | `lower the lemon wedge into the glass` | System1 | the lemon wedge is down inside the glass, still in the fingers |
| 14 | `release the lemon wedge` | System1 | the fingers are open and the lemon wedge stayed where it was set |
| 15 | `retract the arm from the glass` | System1 | the hand is clear of the fixture, nothing came with it |
| 16 | `reposition the base to the ice bowl` | System1 | it did what the words say |
| 17 | `reach to an ice cube` | System1 | the open hand is just at it, not touching or pushing it |
| 18 | `grasp the ice cube` | System1 | the fingers are closed around the ice cube (`state().holding`, the wrist picture) |
| 19 | `lift the ice cube` | System1 | the ice cube is clear of what it stood on, still in the fingers |
| 20 | `carry the ice cube to the glass of lemonade` | System1, check closely | the ice cube is still held and near the glass of lemonade - not yet in place: the next step puts it there |
| 21 | `lower the ice cube into the glass` | System1 | the ice cube is down inside the glass, still in the fingers |
| 22 | `release the ice cube` | System1 | the fingers are open and the ice cube stayed where it was set |
| 23 | `retract the arm` | System1 | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach to the fridge door handle` stopped partway: `continue to reach to the fridge door handle`
- `grasp the fridge door handle` missed or slipped: open the fingers, then `grasp the fridge door handle again`
- `pull the fridge door open` stopped partway: `continue to pull the fridge door open`
- `lift the lemon wedge` stopped partway: `continue to lift the lemon wedge`
- `search for the glass of lemonade on the counter` stopped partway: `continue to search for the glass of lemonade on the counter`
- `go to the glass of lemonade on the counter` stopped partway: `continue to go to the glass of lemonade on the counter`
- `lower the lemon wedge into the glass` stopped partway: `continue to lower the lemon wedge into the glass`
- `carry the ice cube to the glass of lemonade` stopped partway: `continue to carry the ice cube to the glass of lemonade`
- a step still wrong after one retry: do it yourself, then give System1 the next step

One System1 step per cell, then look:

```python
r = robot.s1('back the base up slightly')
print(r)
print(robot.state())
robot.look()
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the fridge door handle`, `reach to the lemon wedge`, `reach to the fridge door`, `reach for the lemon wedge`, `reach for the glass cup`
- grasp: `grasp the lemon wedge`, `grasp the glass cup`, `grasp the ice cube tray`, `grasp the ice cube`, `grasp the fridge door handle`
- pull: `pull the fridge door open`, `pull the ice cube tray out of the freezer`, `pull the lemon wedge out of the fridge`, `pull the glass cup out of the cabinet`, `pull the lemon wedge out of the freezer`
- push: `push the fridge door closed`, `push the fridge door the rest of the way open`, `press the fridge door firmly closed`, `press the fridge door firmly shut`, `close the fridge door`
- lift: `lift the ice cube tray`, `lift the glass cup`, `lift the lemon wedge`, `lift the bowl off the counter`, `lift the tupperware off the counter`
- carry: `carry the bowl to the counter`, `carry the jam to the counter`, `carry the yogurt to the counter`, `carry the honey bottle to the counter next to the mug`, `carry the bowl to the counter next to the milk`
- lower / release: `release the bowl on the counter`, `release the ice cube tray`, `lower the bowl to the counter`, `release the jam on the counter`, `lower the cup to the counter next to the sink`
- turn: `turn to the counter`, `turn to the tupperware on the counter`, `turn to the bowl on the counter`, `turn back to the bowl on the counter`, `turn back to the counter`
- retract: `back the base up slightly`, `back the base up`, `retract the arm from the counter`, `retract the arm from the glass cup`, `retract the arm with the lemon wedge`
- navigate: `go to the bowl on the counter`, `search for the bowl on the counter`, `go to the counter`, `go to the cutting board on the counter`, `go to the plate on the counter`
