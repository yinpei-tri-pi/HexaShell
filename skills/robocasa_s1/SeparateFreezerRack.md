System1 has not done this task as a whole; it knows each of its steps from other tasks.

Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the vegetable container` | System1, check closely | the open hand is just at the vegetable container, not touching or pushing it |
| 2 | `grasp the vegetable container` | System1 | the fingers are closed around the vegetable container (`state().holding`, the wrist picture) |
| 3 | `lift the vegetable container` | System1 | the vegetable container is clear of what it stood on, still in the fingers |
| 4 | `search for the freezer` | System1 | the freezer is ahead of the base, in view of the cameras |
| 5 | `go to the freezer` | System1 | the freezer is ahead of the base, in view of the cameras |
| 6 | `carry the vegetable container to the highest rack of the freezer` | System1 | the vegetable container is still held and near the highest rack of the freezer - not yet in place: the next step puts it there |
| 7 | `lower the vegetable container onto the highest rack` | System1 | the vegetable container is down on the highest rack, still in the fingers |
| 8 | `release the vegetable container` | System1 | the fingers are open and the vegetable container stayed where it was set |
| 9 | `retract the arm from the freezer` | you | the hand is clear of the fixture, nothing came with it |
| 10 | `search for the counter` | System1 | the counter is ahead of the base, in view of the cameras |
| 11 | `go to the counter` | System1 | the counter is ahead of the base, in view of the cameras |
| 12 | `reach to the meat container` | System1, check closely | the open hand is just at the meat container, not touching or pushing it |
| 13 | `grasp the meat container` | System1, check closely | the fingers are closed around the meat container (`state().holding`, the wrist picture) |
| 14 | `lift the meat container` | System1 | the meat container is clear of what it stood on, still in the fingers |
| 15 | `search for the freezer` | System1 | the freezer is ahead of the base, in view of the cameras |
| 16 | `go back to the freezer` | System1 | the freezer is ahead of the base, in view of the cameras |
| 17 | `carry the meat container to the second highest rack of the freezer` | System1, check closely | the meat container is still held and near the second highest rack of the freezer - not yet in place: the next step puts it there |
| 18 | `lower the meat container onto the second highest rack` | System1 | the meat container is down on the second highest rack, still in the fingers |
| 19 | `release the meat container` | System1 | the fingers are open and the meat container stayed where it was set |
| 20 | `retract the arm from the freezer` | you | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach to the vegetable container` stopped partway: `continue to reach to the vegetable container`
- `grasp the vegetable container` missed or slipped: open the fingers, then `grasp the vegetable container again`
- `lift the vegetable container` stopped partway: `continue to lift the vegetable container`
- `search for the freezer` stopped partway: `continue to search for the freezer`
- `go to the freezer` stopped partway: `continue to go to the freezer`
- `carry the vegetable container to the highest rack of the freezer` stopped partway: `continue to carry the vegetable container to the highest rack of the freezer`
- `lower the vegetable container onto the highest rack` stopped partway: `continue to lower the vegetable container onto the highest rack`
- a step still wrong after one retry: do it yourself, then give System1 the next step

One System1 step per cell, then look:

```python
r = robot.s1('reach to the vegetable container')
print(r)
print(robot.state())
robot.look()
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the freezer door handle`, `reach to the freezer door`, `reach for the freezer door handle`, `reach to the sponge on the counter`, `reach for the freezer door`
- grasp: `grasp the freezer door handle`, `grasp the bowl on the counter`, `grasp the mug on the counter`, `grasp the can on the counter`, `grasp the steak in the freezer`
- pull: `pull the freezer door open`, `pull the ice cube tray out of the freezer`, `pull the bell pepper out of the freezer`, `pull the corn out of the freezer`, `pull the fish out of the freezer`
- push: `push the freezer door closed`, `push the freezer door the rest of the way open`, `push the freezer door wider open`, `push the freezer door fully closed`, `close the freezer door`
- lift: `lift the bowl off the counter`, `lift the tupperware off the counter`, `lift the mug off the counter`, `lift the pitcher off the counter`, `lift the pot off the counter`
- carry: `carry the bowl to the counter`, `carry the jam to the counter`, `carry the yogurt to the counter`, `carry the honey bottle to the counter next to the mug`, `carry the bowl to the counter next to the milk`
- lower / release: `release the bowl on the counter`, `lower the bowl to the counter`, `release the jam on the counter`, `lower the cup to the counter next to the sink`, `lower the bowl to the counter next to the sink`
- turn: `turn to the counter`, `turn back to the freezer`, `turn to the tupperware on the counter`, `turn to the bowl on the counter`, `turn back to the bowl on the counter`
- press: `press against the freezer drawer`
- retract: `retract the arm from the freezer`, `retract the arm from the counter`, `retract the arm from the freezer drawer`, `retract the arm from the plate on the counter`, `retract the arm from the bowl on the counter`
- navigate: `go to the bowl on the counter`, `search for the bowl on the counter`, `go to the counter`, `go to the cutting board on the counter`, `go to the plate on the counter`
