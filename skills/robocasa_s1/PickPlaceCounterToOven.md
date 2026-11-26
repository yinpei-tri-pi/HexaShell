Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the sweet potato` | System1 | the open hand is just at the sweet potato, not touching or pushing it |
| 2 | `grasp the sweet potato` | System1 | the fingers are closed around the sweet potato (`state().holding`, the wrist picture) |
| 3 | `lift the sweet potato` | System1 | the sweet potato is clear of the plate, still in the fingers |
| 4 | `carry the sweet potato to the bottom rack of the oven` | System1, check closely | the sweet potato is held in the oven's opening above the tray on the pulled-out rack - not short of it at the door, not at a refrigerator's front |
| 5 | `lower the sweet potato onto the bottom rack of the oven` | System1, often needs one `continue to` | the sweet potato is low over the middle of the tray, inside its rim, still in the fingers |
| 6 | `release the sweet potato` | System1 | the fingers are open and the sweet potato lies in the tray |
| 7 | `retract the arm from the oven` | System1 | the hand is out of the oven and well away, nothing came with it; the task usually ends here |

If a step goes wrong:

- `reach to the sweet potato` stopped partway: `continue to reach to the sweet potato`
- `grasp the sweet potato` missed or slipped: open the fingers, then `grasp the sweet potato again`
- `lift the sweet potato` stopped partway: `continue to lift the sweet potato`
- `carry the sweet potato to the bottom rack of the oven` stopped in the oven's opening short of the tray: `continue to carry the sweet potato to the bottom rack of the oven`
- `carry the sweet potato to the bottom rack of the oven` stopped at a refrigerator's front, no oven in view: no `continue to`; drive to the oven and carry it over the tray yourself (notes, Flow 2), then System1 lowers
- `lower the sweet potato onto the bottom rack of the oven` stopped high over the tray: `continue to lower the sweet potato onto the bottom rack of the oven` once; still high, lower it yourself keeping the hand's angles; over the tray's near rim at a joint limit, drive the base a little toward the tray first; over the tray's middle, give System1 the release
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the sweet potato, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the sweet potato", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach for the potato`, `reach for the chicken drumstick`, `reach for the sweet potato`
- grasp: `grasp the sweet potato`, `grasp the chicken drumstick`, `grasp the eggplant`, `grasp the steak`
- lift: `lift the sweet potato`, `lift the chicken drumstick`, `lift the corn`, `lift the fish`
- carry: `carry the sweet potato to the bottom rack of the oven`, `carry the corn to the bottom rack of the oven`, `carry the potato to the rack of the oven`, `carry the eggplant to the rack of the oven`
- lower / release: `lower the steak onto the rack of the oven`, `lower the potato onto the rack of the oven`, `release the steak on the bottom rack of the oven`, `release the chicken drumstick on the rack of the oven`
- retract: `retract the arm from the oven`, `retract the arm`, `retract the arm away from the oven`
- navigate: `go to the oven`, `go to the bottom rack of the oven`, `search for the oven`
