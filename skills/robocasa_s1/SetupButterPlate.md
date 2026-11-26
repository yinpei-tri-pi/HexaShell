Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the left fridge door handle` | System1 | the open hand is just at the left fridge door handle, not touching or pushing it |
| 2 | `grasp the left fridge door handle` | System1 | the fingers are closed around the left fridge door handle (`state().holding`, the wrist picture) |
| 3 | `pull the left fridge door open` | System1 | the left fridge door is open wide and stays there |
| 4 | `reach to the right fridge door handle` | System1 | the open hand is just at the right fridge door handle (a one-door fridge: skip to step 7) |
| 5 | `grasp the right fridge door handle` | System1 | the fingers are closed around the right fridge door handle (`state().holding`, the wrist picture) |
| 6 | `pull the right fridge door open` | System1 | the right fridge door is open wide; the butter stick is in view |
| 7 | `move the base forward` | System1, check closely | the base stands square between the open doors, the butter stick within easy reach ahead, no door touched |
| 8 | `reach to the butter stick` | System1 | the open hand is just at the butter stick (not the other food), not pushing it |
| 9 | `grasp the butter stick` | System1, check closely | the fingers are closed across the butter stick's narrow side, not on an end (`state().holding` and the gap, the wrist picture) |
| 10 | `lift the butter stick` | System1 | the butter stick is clear of the shelf, still in the fingers |
| 11 | `retract the arm with the butter stick` | System1 | the butter stick is out of the fridge near the base, still held (skip if the lift already brought it out) |
| 12 | `search for the plate on the dining table` | you | the base has backed straight out from the fridge, and the plate is in a picture and measured |
| 13 | `go to the plate on the dining table` | you | the base stands behind the stool, square to the plate, the plate within easy reach ahead; the butter still held |
| 14 | `carry the butter stick to the plate` | System1 | the butter stick is still held and over the plate's middle - not yet down: the next step puts it there |
| 15 | `lower the butter stick onto the plate` | System1 | the butter stick lies on the plate near its middle, not on the rim, still in the fingers |
| 16 | `release the butter stick` | System1 | the fingers are open and the butter stayed on the plate |
| 17 | `retract the arm from the plate` | System1 | the hand is well up and back from the plate, nothing came with it |
| 18 | `go to the knife on the counter` | you | the base stands square to the counter beside the fridge, the knife within easy reach ahead |
| 19 | `reach to the knife` | System1 | the open hand is just over the knife's handle, not pushing it |
| 20 | `grasp the knife` | System1, check closely | the fingers are closed across the knife's handle (`state().holding` and the gap, the wrist picture) |
| 21 | `lift the knife` | System1 | the knife is clear of the counter, still in the fingers |
| 22 | `go back to the plate on the dining table` | you | the base is back at the pose of the butter's placement, the plate within easy reach ahead |
| 23 | `carry the knife to the plate` | System1, check closely | the knife is held over bare counter right beside the plate, level with its middle - not over the plate |
| 24 | `lower the knife near the plate` | System1, check closely | the knife lies flat on the counter beside the plate, not on it, still in the fingers |
| 25 | `release the knife` | System1 | the fingers are open and the knife stayed on the counter beside the plate |
| 26 | `retract the arm from the plate` | System1 | the hand is well away from the butter and the knife (the task ends here once both are in place) |

If a step goes wrong:

- `reach to the left fridge door handle` stopped partway: `continue to reach to the left fridge door handle`
- `grasp the left fridge door handle` missed or slipped: open the fingers, then `grasp the left fridge door handle again`
- `pull the left fridge door open` stopped partway: `continue to pull the left fridge door open`
- `move the base forward` stopped short, went too far or turned the base: drive it yourself (`robot.drive`)
- `grasp the butter stick` missed or slipped: open the fingers, then `grasp the butter stick again` once; still missing: grasp it yourself
- `lower the butter stick onto the plate` stopped partway: `continue to lower the butter stick onto the plate`
- `grasp the knife` missed or slipped: open the fingers, then `grasp the knife again` once; still missing: grasp it yourself
- `lower the knife near the plate` put it on the plate: lift it and set it beside the plate yourself
- something dropped: pick it up yourself, not with System1
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the left fridge door handle, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the left fridge door handle", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the butter stick`, `reach to the knife`, `reach to the butter knife`, `reach to the left fridge door handle`, `reach to the right fridge door handle`
- grasp: `grasp the butter stick`, `grasp the knife`, `grasp the butter knife`, `grasp the left fridge door handle`, `grasp the fridge door handle`
- pull: `pull the right fridge door open`, `pull the left fridge door open`, `pull the fridge door open`, `pull the butter stick out of the fridge`, `pull the right door open`
- push: `push the fridge door the rest of the way open`, `push the left fridge door the rest of the way open`, `push the right fridge door the rest of the way open`
- lift: `lift the knife`, `lift the butter stick`, `lift the butter knife`, `lift the knife off the counter`, `lift the butter knife off the counter`
- carry: `carry the butter stick to the plate`, `carry the knife to the plate`, `carry the butter knife to the plate`, `carry the butter stick over the plate`, `carry the butter knife near the plate`
- lower / release: `place the butter stick onto the plate`, `release the butter stick onto the plate`, `lower the knife near the plate`, `lower the butter knife near the plate`, `release the knife`
- retract: `retract the arm from the plate`, `retract the arm`, `back the base up slightly`, `retract the arm with the butter stick`, `retract the arm with the knife`
- navigate: `go to the plate on the dining table`, `search for the plate on the dining table`, `go to the knife on the counter`, `search for the knife on the counter`, `go to the butter knife on the counter`
