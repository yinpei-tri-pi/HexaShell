Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the left cabinet door handle` | System1 | the open hand is just at the left door's handle of the cabinet ahead (a single door: say `the cabinet door handle`, and skip the right door's steps) |
| 2 | `grasp the left cabinet door handle` | System1 | the fingers are closed around the handle (`state().holding`, the wrist picture) |
| 3 | `pull the left cabinet door open` | System1, often needs one `continue to` | the left door swung wide open, clear of the shelf, and the hand let go |
| 4 | `reach to the right cabinet door handle` | System1 | the open hand is just at the right door's handle - not the left one |
| 5 | `grasp the right cabinet door handle` | System1 | the fingers are closed around the right handle |
| 6 | `pull the right cabinet door open` | System1, often needs one `continue to` | the right door swung wide open - check that it is this door that moved |
| 7 | `reach to the beer in the cabinet` | System1, check closely | the open hand is level in front of the bottle's body, not at a door |
| 8 | `grasp the beer` | System1, check closely | holding around the bottle's body (the wrist picture), not only the neck or cap |
| 9 | `pull the beer out of the cabinet` | System1 | the bottle is out of the cabinet, still in the fingers, the gap unchanged |
| 10 | `carry the beer to the dining counter` | System1, check closely | the base drove to the dining counter (stools or chairs along it) and the bottle is held over its top, the gap unchanged |
| 11 | `lower the beer to the dining counter` | System1, often needs one `continue to` | the bottle's bottom is on the counter, not above it, still in the fingers |
| 12 | `release the beer` | System1 | the fingers are open and the bottle rests on the dining counter |
| 13 | `retract the arm from the beer` | System1 | the hand is clear of the bottle, nothing came with it |
| 14 | `go to the cabinet` | System1 | the base is back in front of the cabinet, the candle in view; the doors still open |
| 15 | `reach to the candle in the cabinet` | System1 | the open hand is around the candle or its holder, not pushing it |
| 16 | `grasp the candle` | System1 | the fingers are closed around the candle or its holder |
| 17 | `pull the candle out of the cabinet` | System1 | the candle and its holder are out of the cabinet, still in the fingers |
| 18 | `carry the candle to the dining counter` | System1 | the base is at the dining counter and the candle is held over clear top beside the bottle |
| 19 | `lower the candle to the dining counter` | System1, often needs one `continue to` | the candle's foot is on the counter, not above it |
| 20 | `release the candle` | System1 | the fingers are open and the candle stands on the dining counter |
| 21 | `retract the arm from the candle` | System1 | the hand is well away from both things |

If a step goes wrong:

- `reach to the left cabinet door handle` stopped partway: `continue to reach to the left cabinet door handle`
- `grasp the left cabinet door handle` missed or slipped: open the fingers, then `grasp the left cabinet door handle again`
- `pull the left cabinet door open` left the door short: `continue to pull the left cabinet door open`
- `pull the right cabinet door open` left the door short: `continue to pull the right cabinet door open` once; if the left door moved instead, or it is still short: finish it yourself, the fingers on its handle, an arc about its hinge
- `reach to the beer in the cabinet` went to a door: move the open hand yourself, level, in front of the bottle's body, then give System1 the grasp
- `grasp the beer` closed on the neck or the cap only: open the fingers, then `grasp the beer again`, lower on the body
- `pull the beer out of the cabinet` dropped it: find it and pick it yourself; do not give System1 the recovery
- `carry the beer to the dining counter` moved only the hand: `go to the dining counter` once; else back the base straight out from the counter and drive yourself in short legs
- `lower the beer to the dining counter` stopped above the counter: `continue to lower the beer to the dining counter`
- `go to the cabinet` went elsewhere: drive yourself back to the start pose; a door that swung shut: open it again first
- `reach to the candle in the cabinet` stopped short: `continue to reach to the candle in the cabinet`
- `lower the candle to the dining counter` stopped above the counter: `continue to lower the candle to the dining counter`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the left cabinet door handle, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the left cabinet door handle", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the candle`, `reach to the right cabinet door handle`, `reach to the left cabinet door handle`, `reach to the beer`, `reach to the liquor`
- grasp: `grasp the candle`, `grasp the beer`, `grasp the liquor`, `grasp the right cabinet door handle`, `grasp the left cabinet door handle`
- pull: `pull the left cabinet door open`, `pull the right cabinet door open`, `pull the candle out of the cabinet`, `pull the cabinet door open`, `pull the liquor out of the cabinet`
- push: `push the left cabinet door the rest of the way open`, `push the right cabinet door the rest of the way open`, `push the cabinet door the rest of the way open`
- lift: `lift the candle out of the cabinet`, `lift the candle`, `lift the liquor out of the cabinet`, `lift the beer`, `lift the candle off the shelf`
- carry: `carry the candle to the dining counter`, `carry the liquor to the dining counter`, `carry the beer to the dining counter`, `carry the candle over the dining counter`, `carry the wine to the dining counter`
- lower / release: `release the candle`, `release the beer`, `lower the candle to the dining counter`, `release the liquor`, `release the candle on the dining counter`
- retract: `retract the arm`, `retract the arm from the candle`, `retract the arm from the beer`, `retract the arm from the liquor`, `retract the arm with the candle`
- navigate: `search for the dining counter`, `go to the dining counter`, `search for the cabinet`, `go to the cabinet`, `go back to the cabinet`
