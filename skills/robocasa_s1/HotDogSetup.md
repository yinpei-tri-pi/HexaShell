Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the hotdog bun` | System1 | the open hand is just over the bun on its plate on the counter, not touching or pushing it |
| 2 | `grasp the hotdog bun` | System1, check closely | the fingers are closed across the bun's middle (`state().holding`, the wrist picture), not on one end |
| 3 | `lift the hotdog bun` | System1 | the bun is up off its plate, still in the fingers |
| 4 | `search for the plate on the dining table` | System1 | the big empty plate on the dining counter is in view of the cameras |
| 5 | `go to the plate on the dining table` | System1 once, then you | the base stands at the stools' side of the dining counter, square to its edge, the plate in easy reach ahead, the bun still held |
| 6 | `carry the hotdog bun to the plate` | System1 | the bun is still held, over one half of the plate, not yet lowered |
| 7 | `lower the hotdog bun onto the plate` | System1 | the bun is just above or on the plate, to one side of its middle, still in the fingers |
| 8 | `release the hotdog bun` | System1 | the fingers are open and the bun lies on the plate, room left beside it for the sausage |
| 9 | `retract the arm from the plate` | System1 | the hand is up and clear of the plate, nothing came with it |
| 10 | `go to the condiment bottle on the shelf` | you | the base is back where it started, facing the open cabinet over the bun's counter, the bottle in easy reach |
| 11 | `reach to the condiment bottle` | System1 | the open hand is just at the bottle the instruction names, on the cabinet shelf, not pushing it |
| 12 | `grasp the condiment bottle` | System1 | the fingers are closed around the bottle's body (`state().holding`, the wrist picture) |
| 13 | `lift the condiment bottle` | System1 | the bottle is off the shelf and out of the cabinet, upright, still in the fingers |
| 14 | `go to the plate on the dining table` | you | the base at the stand you used for the bun (drive the same legs), the plate in easy reach, the bottle still held |
| 15 | `carry the condiment bottle next to the plate` | System1 | the bottle is still held, upright, over bare table just outside the plate's rim, not yet lowered |
| 16 | `lower the condiment bottle next to the plate` | System1 | the bottle stands on the table beside the plate, not on it, still in the fingers |
| 17 | `release the condiment bottle next to the plate` | System1 | the fingers are open and the bottle stands upright on the table close beside the plate |
| 18 | `retract the arm from the condiment bottle` | System1 | the hand is clear of the bottle, the bottle still upright |
| 19 | `search for the fridge` | System1 | the fridge is in view of the cameras |
| 20 | `go to the fridge` | System1 once, then you | the base stands square in front of the fridge, close enough to reach its handles |
| 21 | `reach to the right fridge door handle` | System1 | the open hand is just at the right fridge door handle, not touching or pushing it |
| 22 | `grasp the right fridge door handle` | System1 | the fingers are closed around the right fridge door handle (`state().holding`, the wrist picture) |
| 23 | `pull the right fridge door open` | System1 | the right fridge door is open wide and the hand has let go of it |
| 24 | `reach to the left fridge door handle` | System1 | the open hand is just at the left fridge door handle, not touching or pushing it |
| 25 | `grasp the left fridge door handle` | System1 | the fingers are closed around the left fridge door handle (`state().holding`, the wrist picture) |
| 26 | `pull the left fridge door open` | System1 | the left fridge door is open wide and the hand has let go of it; the sausage is in clear view |
| 27 | `move the base forward to reach inside the fridge` | System1 | the base is square to the sausage's shelf, the sausage in easy reach, not touching either door |
| 28 | `reach to the sausage` | System1 | the open hand is just at the sausage, its middle between the fingers, not pushing it back |
| 29 | `grasp the sausage` | System1, check closely | the fingers are closed across the sausage's middle (`state().holding`, a width about its thickness, the wrist picture) |
| 30 | `lift the sausage` | System1 | the sausage is up off the shelf and the hand drawn back out of the fridge, still in the fingers |
| 31 | `go to the plate on the dining table` | you | the base at the stand you used before, clear of the fridge doors on the way, the sausage still held |
| 32 | `carry the sausage to the plate` | System1 | the sausage is still held, over bare plate beside the bun - not over the bun, not yet lowered |
| 33 | `lower the sausage onto the plate` | System1 | the sausage is just above or on the bare plate beside the bun, still in the fingers |
| 34 | `release the sausage` | System1 | the fingers are open and the sausage lies on the plate itself beside the bun, not in or on it |
| 35 | `retract the arm from the plate` | System1 | the hand is up and well away from the plate, the bun, the sausage and the bottle; the episode should end here |

If a step goes wrong:

- `reach to the hotdog bun` stopped partway: `continue to reach to the hotdog bun`
- `grasp the hotdog bun` missed or slipped: open the fingers, then `grasp the hotdog bun again`
- `lift the hotdog bun` stopped partway: `continue to lift the hotdog bun`
- `search for the plate on the dining table` stopped partway: `continue to search for the plate on the dining table`
- `go to the plate on the dining table` stopped at the near side or the end of the table: drive round to the stools' side yourself (notes); no retry with System1
- the held thing's gap narrowed during a drive, or a drive was refused as slipping: set it down on the nearest counter and regrasp it yourself (notes)
- `carry ... to the plate` or `... next to the plate` stopped partway: `continue to` that step
- `lower ...` stopped high: `continue to` that step
- `go to the fridge` stopped short or at a slant: drive the rest yourself, square to the fridge; no retry with System1
- `grasp the right fridge door handle` missed or slipped: open the fingers, then `grasp the right fridge door handle again`
- `pull the right fridge door open` left the door half open: `continue to pull the right fridge door open`
- `grasp the sausage` missed or slipped: open the fingers, then `grasp the sausage again`; a second miss: grasp it yourself (notes)
- the sausage landed on or in the bun: pick it up yourself and lay it on bare plate beside the bun
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the hotdog bun, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the hotdog bun", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the right fridge door handle`, `reach to the left fridge door handle`, `reach to the fridge door handle`, `reach to the hotdog bun`, `reach to the sausage`, `reach to the ketchup`, `reach to the mustard`
- grasp: `grasp the sausage`, `grasp the hotdog bun`, `grasp the condiment bottle`, `grasp the mustard`, `grasp the ketchup`
- pull: `pull the right fridge door open`, `pull the left fridge door open`, `pull the fridge door open`, `pull the sausage out of the fridge`, `pull the fridge right door open`
- push: `push the left fridge door the rest of the way open`, `push the right fridge door the rest of the way open`, `push the fridge door the rest of the way open`
- lift: `lift the hotdog bun`, `lift the sausage`, `lift the condiment bottle`, `lift the ketchup`, `lift the mustard`, `lift the sausage out of the fridge`
- carry: `carry the sausage to the plate`, `carry the sausage to the plate on the dining table`, `carry the hotdog bun to the plate on the dining table`, `carry the hotdog bun to the plate`, `carry the ketchup next to the plate`, `carry the mustard next to the plate`
- lower / release: `release the sausage onto the plate`, `release the mustard next to the plate`, `release the condiment bottle next to the plate`, `release the ketchup next to the plate`, `lower the hot dog bun onto the plate`
- retract: `retract the arm`, `retract the arm from the plate`, `retract the arm from the ketchup`, `retract the arm from the mustard`, `retract the arm from the condiment bottle`
- navigate: `go to the plate on the dining table`, `search for the plate on the dining table`, `search for the fridge`, `go to the fridge`, `go to the condiment bottle on the shelf`, `go to the ketchup on the shelf`, `go to the mustard in the cabinet`, `move the base forward to reach inside the fridge`
