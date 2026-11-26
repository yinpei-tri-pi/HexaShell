Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the left cabinet door handle` | System1 | the open hand is just at the left cabinet door handle, not touching or pushing it |
| 2 | `grasp the left cabinet door handle` | System1 | the fingers are closed around the left cabinet door handle (`state().holding`, the wrist picture) |
| 3 | `pull the left cabinet door open` | System1, often needs one `continue to` | the left cabinet door is open wide and stays there; the bowl behind it is in view |
| 4 | `reach to the right cabinet door handle` | System1 | the open hand is just at the right cabinet door handle, not touching or pushing it |
| 5 | `grasp the right cabinet door handle` | System1 | the fingers are closed around the right cabinet door handle (`state().holding`, the wrist picture) |
| 6 | `pull the right cabinet door open` | System1, often needs one `continue to` | the right cabinet door is open wide - look which door moved: a `continue to` once swung the left one instead |
| 7 | `reach to the bowl on the left` | System1, often needs one `continue to` | the open hand is at the near rim of that bowl, one finger over its inside, one outside, not pushing it |
| 8 | `grasp the bowl on the left` | System1, check closely | the fingers pinch the bowl's wall, not just its lip (`state().holding` and the gap, the wrist picture) |
| 9 | `lift the bowl out of the cabinet` | System1, check closely | the bowl is out of the cabinet near the base, level, still held with the same gap |
| 10 | `search for the plates on the dining table` | you | both plates are in a picture and measured, and you know the way round to their stools' side |
| 11 | `go to the plates on the dining table` | you | the base stands behind the stools, square to an empty plate, the plate within easy reach ahead; the bowl still held |
| 12 | `carry the bowl to the plate on the left` | System1 | the bowl is still held and over the plate - not yet down: the next step puts it there |
| 13 | `lower the bowl onto the plate on the left` | System1 | the bowl is down on the plate near its middle, not on its rim, still in the fingers |
| 14 | `release the bowl` | System1 | the fingers are open and the bowl stayed on the plate |
| 15 | `retract the arm` | System1 | the hand is well up and back from the bowl, nothing came with it |
| 16 | `go to the cabinet` | you | the base is back where the first bowl was picked, the other bowl ahead within easy reach |
| 17 | `reach to the bowl on the right` | System1, often needs one `continue to` | the open hand is at the near rim of the bowl, one finger over its inside, one outside |
| 18 | `grasp the bowl on the right` | System1, check closely | the fingers pinch the bowl's wall, not just its lip (`state().holding` and the gap, the wrist picture) |
| 19 | `lift the bowl out of the cabinet` | System1, check closely | the bowl is out of the cabinet near the base, level, still held with the same gap |
| 20 | `go to the plates on the dining table` | you | the base is square to the empty plate, behind the stools, the plate within easy reach ahead |
| 21 | `carry the bowl to the plate on the right` | System1 | the bowl is still held and over the empty plate - not yet down |
| 22 | `lower the bowl onto the plate on the right` | System1 | the bowl is down on the plate near its middle, not on its rim, still in the fingers |
| 23 | `release the bowl` | System1 | the fingers are open and the bowl stayed on the plate |
| 24 | `retract the arm` | System1 | the hand is well away from both bowls (the task ends here once both sit on their plates) |

If a step goes wrong:

- `reach to the left cabinet door handle` stopped partway: `continue to reach to the left cabinet door handle`
- `grasp the left cabinet door handle` missed or slipped: open the fingers, then `grasp the left cabinet door handle again`
- `pull the left cabinet door open` (or the right) stopped partway: `continue to pull the left cabinet door open` once; if the other door moved instead or the handle slipped out again, open it yourself (the notes)
- `reach to the bowl on the left` stopped short of the rim: `continue to reach to the bowl on the left`; still short: bring the open hand to the rim yourself, then give System1 the grasp
- `grasp the bowl on the left` closed on the lip only or on nothing: open the fingers, then `grasp the bowl on the left again`, or pinch it yourself
- `lift the bowl out of the cabinet` lost the bowl: if it still stands on the shelf, grasp it yourself deeper (the notes); if it fell, recover it yourself, not with System1
- `carry the bowl to the plate on the left` stopped partway: `continue to carry the bowl to the plate on the left`
- `lower the bowl onto the plate on the left` stopped partway: `continue to lower the bowl onto the plate on the left`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the left cabinet door handle, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the left cabinet door handle", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the left cabinet door handle`, `reach to the right cabinet door handle`, `reach to the bowl on the left`, `reach to the bowl on the right`, `reach to the bowl in the cabinet`
- grasp: `grasp the bowl on the left`, `grasp the bowl`, `grasp the bowl on the right`, `grasp the right cabinet door handle`, `grasp the left cabinet door handle`
- pull: `pull the left cabinet door open`, `pull the right cabinet door open`, `pull the bowl out of the cabinet`, `pull the left cabinet door handle`, `pull the red bowl out of the cabinet`
- lift: `lift the bowl out of the cabinet`, `lift the bowl`, `lift the second bowl out of the cabinet`, `lift the bowl on the right`, `lift the bowl on the left`
- carry: `carry the bowl to the plate on the right`, `carry the bowl to the plate on the left`, `carry the bowl to the left plate`, `carry the bowl to the right plate`, `carry the red bowl to the plate on the left`
- lower / release: `place the bowl onto the plate on the left`, `place the bowl onto the plate on the right`, `release the bowl onto the plate`, `release the bowl onto the plate on the left`, `release the bowl onto the plate on the right`
- retract: `retract the arm`, `retract the arm from the bowl`, `retract the arm from the plate`, `retract the arm with the bowl`, `retract with the bowl`
- navigate: `search for the plates on the dining table`, `go to the plates on the dining table`, `search for the cabinet`, `go to the cabinet`, `go to the plate on the dining table`
