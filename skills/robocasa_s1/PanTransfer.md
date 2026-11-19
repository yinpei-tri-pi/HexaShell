System1 has not done this task as a whole; it knows each of its steps from other tasks.

Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach for the pan` | System1 | the open hand is just at the pan, not touching or pushing it |
| 2 | `grasp the pan` | System1 | the fingers are closed around the pan (`state().holding`, the wrist picture) |
| 3 | `lift the pan` | System1 | the pan is clear of what it stood on, still in the fingers |
| 4 | `carry the pan to the plate` | System1 | the pan is still held and near the plate - not yet in place: the next step puts it there |
| 5 | `dump the vegetables onto the plate` | System1 | it did what the words say |
| 6 | `lift the pan` | System1 | the pan is clear of what it stood on, still in the fingers |
| 7 | `carry the pan to the stove` | System1 | the pan is still held and near the stove - not yet in place: the next step puts it there |
| 8 | `lower the pan onto the stove` | System1 | the pan is down on the stove, still in the fingers |
| 9 | `release the pan` | System1 | the fingers are open and the pan stayed where it was set |
| 10 | `retract the arm` | System1, check closely | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach for the pan` stopped partway: `continue to reach for the pan`
- `grasp the pan` missed or slipped: open the fingers, then `grasp the pan again`
- `lift the pan` stopped partway: `continue to lift the pan`
- `carry the pan to the plate` stopped partway: `continue to carry the pan to the plate`
- `lower the pan onto the stove` stopped partway: `continue to lower the pan onto the stove`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the pan, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach for the pan", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the stove front-left knob`, `reach to the stove front-right knob`, `reach to the stove rear-left knob`, `reach to the stove rear-right knob`, `reach for the stove front-left knob`
- grasp: `grasp the stove front-left knob`, `grasp the stove front-right knob`, `grasp the stove rear-right knob`, `grasp the stove rear-left knob`, `grasp the stove rear-center knob`
- pull: `pull the plate out of the fridge`, `pull the ketchup out of the cabinet toward the counter next to the stove`, `pull the pan out of the cabinet, carrying it toward the stove`
- push: `push the cabinet door above the stove closed`, `push the right cabinet door above the stove closed`, `push the left cabinet door above the stove closed`, `push the right door of the cabinet above the stove closed`, `push the left door of the cabinet above the stove closed`
- lift: `lift the meat off the plate`, `lift the fish off the plate`, `lift the kettle off the stove`, `lift the pan off the stove`, `lift the steak off the plate`
- carry: `carry the steak to the plate`, `carry the wine glass to the plate on the left`, `carry the wine glass to the plate on the right`, `carry the croissant to the plate`, `carry the spoon to the right side of the plate`
- lower / release: `release the pan on the stove`, `lower the pan onto the stove`, `release the fish onto the plate`, `release the chicken drumstick onto the plate`, `release the steak onto the plate`
- turn: `turn on the stove front-left knob counterclockwise`, `turn on the stove front-right knob counterclockwise`, `turn on the stove rear-right knob counterclockwise`, `turn on the stove rear-left knob counterclockwise`, `turn off the stove rear-right knob clockwise`
- retract: `retract the arm from the plate`, `retract the arm from the plate on the left`, `retract the arm from the plate on the counter`, `retract the arm from the plate on the right`, `retract the arm from the stove`
- navigate: `go to the plate on the dining counter`, `search for the plate on the dining counter`, `go to the plate on the counter`, `go to the plate on the dining table`, `go to the stove`
