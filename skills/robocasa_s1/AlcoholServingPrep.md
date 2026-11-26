Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the left cabinet door handle` | System1 | the open hand is just at the left door's handle - not the right one beside it |
| 2 | `grasp the left cabinet door handle` | System1 | the fingers are closed around the left cabinet door handle (`state().holding`, the wrist picture) |
| 3 | `pull the left cabinet door open` | System1, often needs one `continue to` | the left door stands wide open and the shelf behind it is clear - not ajar with the hand let go |
| 4 | `reach to the right cabinet door handle` | System1 | the open hand is just at the right cabinet door handle, not touching or pushing it |
| 5 | `grasp the right cabinet door handle` | System1 | the fingers are closed around the right cabinet door handle (`state().holding`, the wrist picture) |
| 6 | `pull the right cabinet door open` | System1, often needs one `continue to` | the right door stands wide open and the shelf behind it is clear |
| 7 | `reach to the liquor` | System1 | the open hand is just at the bottle on the shelf, not touching or pushing it |
| 8 | `grasp the liquor` | System1, check closely | the fingers are closed across the bottle's body or neck with a width near its size - not a thin pinch, not closed fully |
| 9 | `lift the liquor out of the cabinet` | System1 | the bottle is out of the cabinet, upright, still in the fingers |
| 10 | `search for the dining counter with the jar` | System1, check closely | the counter with the stools and the jar the task names is in view |
| 11 | `go to the dining counter with the jar` | System1, check closely | the base is at that counter, facing it, its top within easy reach - not at another counter |
| 12 | `carry the liquor to the dining counter` | System1, often needs one `continue to` | the bottle is still held, over clear space on the dining counter - not yet down: the next step puts it there |
| 13 | `lower the liquor to the dining counter` | System1, often needs one `continue to` | the bottle stands on the dining counter, still in the fingers |
| 14 | `release the liquor` | System1 | the fingers are open and the bottle stands by itself |
| 15 | `retract the arm` | System1 | the hand is well away from the bottle, nothing came with it |
| 16 | `go to the open cabinet` | System1, check closely | the base is back square in front of the open cabinet, the mug within reach |
| 17 | `reach to the mug` | System1 | the open hand is just at the mug, not touching or pushing it |
| 18 | `grasp the mug` | System1 | the fingers are closed around the mug's body or handle (`state().holding`, the wrist picture) |
| 19 | `lift the mug out of the cabinet` | System1 | the mug is out of the cabinet, upright, still in the fingers |
| 20 | `search for the dining counter` | System1, check closely | the counter with the stools, the jar and the bottle is in view |
| 21 | `go to the dining counter` | System1, check closely | the base is at that counter, facing it, its top within easy reach |
| 22 | `carry the mug to the dining counter` | System1, often needs one `continue to` | the mug is still held, over clear space beside the bottle - not yet down: the next step puts it there |
| 23 | `lower the mug to the dining counter` | System1, often needs one `continue to` | the mug stands on the dining counter beside the bottle, still in the fingers |
| 24 | `release the mug` | System1 | the fingers are open and the mug stands by itself |
| 25 | `retract the arm` | System1 | the hand is well away from the mug and the bottle |

If a step goes wrong:

- `reach to the left cabinet door handle` stopped partway: `continue to reach to the left cabinet door handle`
- `grasp the left cabinet door handle` missed or slipped: open the fingers, then `grasp the left cabinet door handle again`
- `pull the left cabinet door open` let go with the door only partway open: `continue to pull the left cabinet door open` once; still partway: push it open yourself from inside its free edge (the task notes)
- `pull the right cabinet door open` let go with the door only partway open: `continue to pull the right cabinet door open` once; still partway: push it open yourself
- `grasp the liquor` closed on a thin pinch or on nothing: open the fingers, then `grasp the liquor again` once; then grasp it yourself, level, across its body or neck
- `go to the dining counter with the jar` stopped at another counter or partway: drive there yourself in short straight legs, the arm drawn in
- `carry the liquor to the dining counter` stopped short of the counter: `continue to carry the liquor to the dining counter`
- `lower the liquor to the dining counter` stopped above the counter: `continue to lower the liquor to the dining counter`
- `release the liquor` ended with the fingers still closed: `release the liquor again`
- `go to the open cabinet` stopped elsewhere: drive yourself back to where the base stood for the first object
- a Drive or Move says the gap between the fingers changed: set the thing down on the nearest counter and grasp it again before carrying on
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the left cabinet door handle, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the left cabinet door handle", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the left cabinet door handle`, `reach to the right cabinet door handle`, `reach to the mug`, `reach to the liquor`, `reach to the cup`
- grasp: `grasp the mug`, `grasp the liquor`, `grasp the cup`, `grasp the beer`, `grasp the left cabinet door handle`
- pull: `pull the right cabinet door open`, `pull the left cabinet door open`, `pull the mug out of the cabinet`, `pull the beer out of the cabinet`, `pull the wine out of the cabinet`
- push: `push the left cabinet door the rest of the way open`, `push the right cabinet door the rest of the way open`, `push the left cabinet door wider open`
- lift: `lift the mug`, `lift the liquor`, `lift the liquor out of the cabinet`, `lift the cup out of the cabinet`, `lift the wine out of the cabinet`
- carry: `carry the mug to the dining counter`, `carry the cup to the dining counter`, `carry the liquor to the dining counter`, `carry the wine to the dining counter`, `carry the liquor over the dining counter`
- lower / release: `release the mug`, `release the liquor`, `release the cup`, `release the beer`, `lower the mug to the dining counter`
- retract: `retract the arm`, `retract the arm from the beer`, `retract the arm from the mug`, `retract the arm from the cup`, `retract the arm from the liquor`
- navigate: `search for the cabinet`, `go to the cabinet`, `search for the dining counter with the candle`, `go to the dining counter with the candle`, `search for the dining counter`
