System1 has not done this task as a whole; it knows each of its steps from other tasks.

Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. est_len: three choices for
`robot.s1(est_len=...)` (see section 7).

| # | step | who | est_len choices | check after it |
|---|---|---|---|---|
| 1 | `back up the base` | System1 | 50 / 75 / 100 | the hand is clear of the fixture, nothing came with it |
| 2 | `reach to the right fridge door handle` | System1 | 50 / 75 / 100 | the open hand is just at the right fridge door handle, not touching or pushing it |
| 3 | `grasp the right fridge door handle` | System1 | 50 / 75 / 100 | the fingers are closed around the right fridge door handle (`state().holding`, the wrist picture) |
| 4 | `pull the right fridge door open` | System1 | 125 / 150 / 175 | the right fridge door is open wide |
| 5 | `reach to the left fridge door handle` | System1 | 50 / 75 / 100 | the open hand is just at the left fridge door handle, not touching or pushing it |
| 6 | `grasp the left fridge door handle` | System1 | 50 / 75 / 100 | the fingers are closed around the left fridge door handle (`state().holding`, the wrist picture) |
| 7 | `pull the left fridge door open` | System1 | 150 / 175 / 200 | the left fridge door is open wide |
| 8 | `move the base forward` | System1 | 50 / 75 / 100 | the open hand is just at the base forward, not touching or pushing it |
| 9 | `reach to the strawberry` | System1 | 50 / 75 / 100 | the open hand is just at the strawberry, not touching or pushing it |
| 10 | `grasp the strawberry` | System1, check closely | 50 / 75 / 100 | the fingers are closed around the strawberry (`state().holding`, the wrist picture) |
| 11 | `lift the strawberry` | System1 | 50 / 75 / 100 | the strawberry is clear of what it stood on, still in the fingers |
| 12 | `retract the strawberry` | System1 | 50 / 75 / 100 | the hand is clear of the fixture, nothing came with it |
| 13 | `search for the pancake on the dining counter` | System1 | 50 / 75 / 100 | the pancake is ahead of the base, in view of the cameras |
| 14 | `go to the pancake on the dining counter` | System1, check closely | 50 / 75 / 100 | the pancake is ahead of the base, in view of the cameras |
| 15 | `carry the strawberry to the pancake` | System1, check closely | 50 / 75 / 100 | the strawberry is still held and near the pancake - not yet in place: the next step puts it there |
| 16 | `lower the strawberry onto the pancake` | System1 | 50 / 75 / 100 | the strawberry is down on the pancake, still in the fingers |
| 17 | `release the strawberry` | System1 | 50 / 75 / 100 | the fingers are open and the strawberry stayed where it was set |
| 18 | `retract the arm` | System1 | 50 / 75 / 100 | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach to the right fridge door handle` stopped partway: `continue to reach to the right fridge door handle`
- `grasp the right fridge door handle` missed or slipped: open the fingers, then `grasp the right fridge door handle again`
- `pull the right fridge door open` stopped partway: `continue to pull the right fridge door open`
- `lift the strawberry` stopped partway: `continue to lift the strawberry`
- `search for the pancake on the dining counter` stopped partway: `continue to search for the pancake on the dining counter`
- `go to the pancake on the dining counter` stopped partway: `continue to go to the pancake on the dining counter`
- `carry the strawberry to the pancake` stopped partway: `continue to carry the strawberry to the pancake`
- `lower the strawberry onto the pancake` stopped partway: `continue to lower the strawberry onto the pancake`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, back up the base, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "back up the base", "code": "print(robot.s1(est_len=50))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len choices):

- reach: `reach to the right fridge door handle` (50 / 75 / 100), `reach to the left fridge door handle` (50 / 75 / 100), `reach to the right fridge door` (50 / 75 / 100), `reach to the left fridge door` (50 / 75 / 100), `reach for the left fridge door handle` (50 / 75 / 100)
- grasp: `grasp the left fridge door handle` (50 / 75 / 100), `grasp the right fridge door handle` (50 / 75 / 100), `grasp the strawberry` (50 / 75 / 100), `grasp the fridge door handle` (50 / 75 / 100)
- pull: `pull the left fridge door open` (150 / 175 / 200), `pull the right fridge door open` (125 / 150 / 175), `pull the left fridge door wider open` (50 / 75 / 125), `pull the right fridge door wider` (50 / 75 / 125), `pull the left fridge door closed` (50 / 75 / 125)
- push: `push the right fridge door closed` (50 / 75 / 100), `push the left fridge door closed` (50 / 75 / 100), `push the left fridge door the rest of the way open` (50 / 75 / 125), `push the right fridge door the rest of the way open` (50 / 75 / 100), `push the right fridge door wider open` (50 / 150)
- lift: `lift the blender pitcher off the base to carry it to the counter` (50 / 75 / 100)
- carry: `carry the pizza cutter to the dining counter` (50 / 75 / 100), `carry the candle to the dining counter` (50 / 75 / 100), `carry the ice cube tray to the dining counter` (50 / 75), `carry the tongs to the dining counter next to the tray` (50 / 75 / 100), `carry the liquor to the dining counter` (75 / 100 / 125)
- lower / release: `lower the candle to the dining counter` (75 / 100 / 150), `release the pizza cutter on the dining counter` (50 / 75), `lower the bowl to the dining counter` (50), `release the ice cube tray on the dining counter` (50 / 75), `lower the liquor to the dining counter` (50 / 75 / 100)
- turn: `turn to face the strawberry on the pancake` (50 / 75 / 100)
- retract: `back the base up slightly` (50 / 75 / 100), `back the base up` (50 / 75 / 100), `retract the arm from the right fridge door` (50), `back the base up to prepare to close the doors` (50 / 75 / 125), `retract the arm from the left fridge door` (50 / 100)
- navigate: `search for the dining counter` (50 / 75 / 100), `go to the dining counter` (50 / 75 / 100), `go to the tray on the dining counter` (50 / 75 / 100), `go to the plate on the dining counter` (50 / 75 / 100), `search for the plate on the dining counter` (100 / 125 / 175)
