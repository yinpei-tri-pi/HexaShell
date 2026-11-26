Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the potato` | System1 | the open hand is just at the potato in the microwave, not touching or pushing it |
| 2 | `grasp the potato` | System1 | the fingers are closed around the potato (`state().holding`, the wrist picture) |
| 3 | `lift the potato out of the microwave` | System1 | the potato is out of the microwave, the hand drawn in over the base, still in the fingers |
| 4 | `search for the plate on the counter` | System1, check closely | the plate the task names is in view on a counter by the microwave; skip this step when the start pictures show it |
| 5 | `go to the plate on the counter` | System1 | the plate is ahead of the base in easy reach, the potato still held |
| 6 | `carry the potato to the plate on the counter` | System1 | the potato is held above the plate - not yet down |
| 7 | `lower the potato onto the plate on the counter` | System1 | the potato is down on the plate's middle, inside its rim, still in the fingers |
| 8 | `release the potato` | System1 | the fingers are open and the potato rests on the plate |
| 9 | `retract the arm from the plate` | System1 | the hand is well away from the plate, nothing came with it; the task usually ends here |

If a step goes wrong:

- `reach to the potato` stopped partway: `continue to reach to the potato`
- `grasp the potato` missed or slipped: open the fingers, then `grasp the potato again`
- `lift the potato out of the microwave` stopped partway: `continue to lift the potato out of the microwave`
- `search for the plate on the counter` shows no plate, or turned away from the counters by the microwave: turn the base yourself the other way and look (the notes), no `continue to`
- `go to the plate on the counter` stopped far from the plate or facing past it: drive to face it yourself (the notes)
- `carry the potato to the plate on the counter` stopped partway: `continue to carry the potato to the plate on the counter`
- `lower the potato onto the plate on the counter` stopped partway: `continue to lower the potato onto the plate on the counter`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the potato, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the potato", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the marshmallow`, `reach for the cheese`, `reach to the kebab skewer`, `reach for the hotdog bun`, `reach to the chicken drumstick`
- grasp: `grasp the corn`, `grasp the egg`, `grasp the hotdog bun`, `grasp the chicken drumstick`, `grasp the marshmallow`
- pull: `pull the garlic out of the microwave`, `pull the onion out of the microwave`, `pull the egg out of the microwave`, `pull the steak out of the microwave`, `pull the fish out of the microwave`
- lift: `lift the bell pepper out of the microwave`, `lift the marshmallow out of the microwave`, `lift the egg out of the microwave`, `lift the hotdog bun out of the microwave`, `lift the carrot`
- carry: `carry the garlic to the plate on the counter`, `carry the egg to the plate on the counter`, `carry the hotdog bun to the plate on the counter`, `carry the bell pepper to the plate on the counter`, `carry the chicken drumstick to the plate on the counter`
- lower / release: `release the potato onto the plate`, `release the onion onto the plate on the counter`, `release the hotdog bun onto the plate on the counter`, `lower the hot dog onto the plate on the counter`, `release the steak on the plate`
- retract: `retract the arm`, `retract the arm from the plate`, `retract the arm from the plate on the counter`, `retract the arm away from the plate on the counter`, `retract the marshmallow from the microwave`
- navigate: `go to the plate on the counter`, `search for the plate on the counter`, `search for a plate on the counter`, `navigate to the plate on the counter`, `go to a plate on the counter`
