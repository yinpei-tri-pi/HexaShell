Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the mango on the fridge shelf` | System1 | the open hand is just at the mango (the one the task names, not its neighbour), not touching or pushing it |
| 2 | `grasp the mango` | System1, often needs one `continue to` | the fingers are closed around the mango (`state().holding`, the wrist picture) |
| 3 | `lift the mango off the shelf` | System1, check closely | the mango is clear of the fridge shelf, still in the fingers, and `state()` shows the hold nearly as wide as when it closed (much narrower now: it is sliding out) |
| 4 | `carry the mango to the open freezer drawer` | System1 | the mango is still held, above the open freezer drawer (the one already out at the start) - not yet in place: the next step puts it there |
| 5 | `lower the mango into the middle of the open freezer drawer` | System1 | the mango is down inside the drawer, over its floor and inside its walls, still in the fingers |
| 6 | `release the mango` | System1 | the fingers are open and the mango lies on the drawer floor |
| 7 | `retract the arm from the freezer drawer` | System1 | the hand is out of the drawer, nothing came with it |
| 8 | `reach to the peach on the fridge shelf` | System1 | the open hand is just at the peach, not touching or pushing it |
| 9 | `grasp the peach` | System1, often needs one `continue to` | the fingers are closed around the peach (`state().holding`, the wrist picture) |
| 10 | `lift the peach off the shelf` | System1, check closely | the peach is clear of the fridge shelf, still in the fingers, and `state()` shows the hold nearly as wide as when it closed |
| 11 | `carry the peach to the open freezer drawer` | System1 | the peach is still held, above the open freezer drawer - not yet in place: the next step puts it there |
| 12 | `lower the peach into the middle of the open freezer drawer` | System1 | the peach is down inside the drawer beside the mango, still in the fingers |
| 13 | `release the peach` | System1 | the fingers are open and both things lie in the drawer |
| 14 | `retract the arm from the freezer drawer` | System1 | the hand is well away from both things; the drawer stays open (no need to close it) |

If a step goes wrong:

- `reach to the mango on the fridge shelf` stopped partway: `continue to reach to the mango on the fridge shelf`
- `reach to the mango on the fridge shelf` went to the thing beside it: move the open hand a few cm to the named one yourself, then give System1 the grasp
- `grasp the mango` ran out of budget or missed: `continue to grasp the mango` (open the fingers first if they closed on nothing)
- `lift the mango off the shelf` left the hold much narrower than when it closed (a stalk, a wedge's edge): it falls in the carry; lower it back onto the shelf and open yourself, then grasp it again across its widest part (the notes say how)
- a thin wedge still visibly pinched but not "held": System1 will not carry it; carry it to the drawer yourself, base still (the notes say how)
- `carry the mango to the open freezer drawer` stopped partway: `continue to carry the mango to the open freezer drawer`
- `lower the mango into the middle of the open freezer drawer` stopped over the drawer's front lip: `continue to lower the mango into the middle of the open freezer drawer`
- the base ended far from the shelf after a carry: drive it back in front of the shelf yourself (`go to the peach`), then give System1 the reach
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the mango on the fridge shelf, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the mango on the fridge shelf", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the left fridge door`, `reach for the lime`, `reach for the carrot`, `reach for the tangerine`, `reach for the potato`
- grasp: `grasp the potato`, `grasp the carrot`, `grasp the tangerine`, `grasp the lime`, `grasp the broccoli`
- pull: `pull the freezer drawer`, `pull the freezer drawer open`, `pull the freezer drawer wider open`, `pull the eggplant out of the shelf`, `pull the tangerine out of the shelf`
- push: `push the freezer drawer`, `push the freezer drawer closed`, `push the right fridge door`, `push the left fridge door`, `push the right fridge door wider open`
- lift: `lift the garlic`, `lift the lime`, `lift the garlic off the shelf`, `lift the mushroom`, `lift the sweet potato out of the fridge`
- carry: `carry the lime to the freezer drawer`, `carry the eggplant to the freezer drawer`, `carry the sweet potato to the freezer drawer`, `carry the broccoli to the freezer drawer`, `carry the mushroom to the freezer drawer`
- lower / release: `release the tangerine into the freezer drawer`, `release the sweet potato into the freezer drawer`, `release the garlic in the freezer drawer`, `release the lime into the freezer drawer`, `release the lime in the freezer drawer`
- press: `press against the freezer drawer`
- retract: `retract the arm from the freezer drawer`, `retract the arm`, `back the base up`, `retract the arm from the drawer`, `back the base up slightly`
- navigate: `reposition the base to align with the freezer drawer`, `reposition the base`, `reposition the base to face the freezer drawer`, `move the base forward`, `back up the base`
