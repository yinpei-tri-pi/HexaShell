Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the right cabinet door handle` | System1 | the open hand is just at the right door's handle of the cabinet straight ahead (a single door: say `the cabinet door handle`, and skip the left door's steps) |
| 2 | `grasp the right cabinet door handle` | System1 | the fingers are closed around the right cabinet door handle (`state().holding`, the wrist picture) |
| 3 | `pull the right cabinet door open` | System1 | the right cabinet door is open wide and the hand let go |
| 4 | `reach to the left cabinet door handle` | System1 | the open hand is just at the left door's handle - not the right one |
| 5 | `grasp the left cabinet door handle` | System1 | the fingers are closed around the left cabinet door handle (`state().holding`, the wrist picture) |
| 6 | `pull the left cabinet door open` | System1 | the left cabinet door is open wide and the hand let go |
| 7 | `reach to the ketchup` | System1 | the open hand is just at the ketchup's body, the bottle the task names, not pushing it |
| 8 | `grasp the ketchup` | System1, check closely | holding, with a width well under the fingers' full opening - nearly fully open is a wedge on the wide side |
| 9 | `lift the ketchup out of the cabinet` | System1 | the bottle is out of the cabinet, still in the fingers, the gap unchanged |
| 10 | `go to the dining counter` | System1, often needs one `continue to` | the base faces the dining counter (stools or chairs along it) near its edge; the gap unchanged |
| 11 | `carry the ketchup to the dining counter` | System1 | the bottle is held over bare counter top, inside the edge, clear of the things on it |
| 12 | `lower the ketchup onto the dining counter` | System1, often needs one `continue to` | the bottle's bottom is on the counter, not above it, still in the fingers |
| 13 | `release the ketchup` | System1 | the fingers are open and the bottle rests on the dining counter |
| 14 | `retract the arm from the ketchup` | System1 | the hand is clear of the bottle, nothing came with it |
| 15 | `go to the cabinet` | System1 | the base is back in front of the open cabinet, the mustard in view |
| 16 | `reach to the mustard` | System1 | the open hand is just at the mustard's body, not pushing it |
| 17 | `grasp the mustard` | System1, check closely | holding, with a width well under the fingers' full opening |
| 18 | `lift the mustard out of the cabinet` | System1 | the bottle is out of the cabinet, still in the fingers, the gap unchanged |
| 19 | `go to the dining counter` | System1, often needs one `continue to` | the base faces the dining counter near its edge; the gap unchanged |
| 20 | `carry the mustard to the dining counter` | System1 | the bottle is held over bare top beside the ketchup, inside the edge |
| 21 | `lower the mustard onto the dining counter` | System1, often needs one `continue to` | the bottle's bottom is on the counter, not above it, still in the fingers |
| 22 | `release the mustard` | System1 | the fingers are open and the bottle rests on the dining counter |
| 23 | `retract the arm from the mustard` | System1 | the hand is well away from both bottles |

If a step goes wrong:

- `reach to the right cabinet door handle` stopped partway: `continue to reach to the right cabinet door handle`
- `grasp the right cabinet door handle` missed or slipped: open the fingers, then `grasp the right cabinet door handle again`
- `pull the right cabinet door open` stopped partway: `continue to pull the right cabinet door open`
- `pull the left cabinet door open` stopped partway: `continue to pull the left cabinet door open`
- `grasp the ketchup` missed, or held it with the fingers nearly fully open: open the fingers, then `grasp the ketchup again`, across its narrow side
- `lift the ketchup out of the cabinet` stopped partway: `continue to lift the ketchup out of the cabinet`
- `go to the dining counter` turned but did not arrive: `continue to go to the dining counter`; still not there, or BLOCKED by the doors: back the base straight out from the cabinet and drive yourself
- `carry the ketchup to the dining counter` stopped short of the counter: drive the base closer yourself (`go to the dining counter`), then give System1 the lowering
- `lower the ketchup onto the dining counter` stopped above the counter: `continue to lower the ketchup onto the dining counter`
- `go to the cabinet` went elsewhere: drive yourself back to the start pose
- the gap between the fingers narrowed on a drive: close the fingers again (`robot.gripper('close')`) before going on
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the right cabinet door handle, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the right cabinet door handle", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the left cabinet door handle`, `reach to the right cabinet door handle`, `reach to the mustard`, `reach to the mayonnaise`, `reach to the shaker`
- grasp: `grasp the shaker`, `grasp the mustard`, `grasp the mayonnaise`, `grasp the condiment bottle`, `grasp the ketchup`
- pull: `pull the left cabinet door open`, `pull the right cabinet door open`, `pull the cabinet door open`, `pull the shaker out of the cabinet`, `pull the mustard out of the cabinet`
- push: `push the left cabinet door the rest of the way open`, `push the right cabinet door the rest of the way open`, `push the cabinet door the rest of the way open`
- lift: `lift the condiment bottle out of the cabinet`, `lift the shaker out of the cabinet`, `lift the ketchup out of the cabinet`, `lift the ketchup`, `lift the syrup bottle out of the cabinet`
- carry: `carry the mustard to the dining counter`, `carry the condiment bottle to the dining counter`, `carry the shaker to the dining counter`, `carry the mayonnaise to the dining counter`, `carry the shaker over the dining counter`
- lower / release: `release the shaker`, `release the ketchup`, `release the mayonnaise`, `release the mustard`, `release the condiment bottle`
- retract: `retract the arm`, `retract the arm from the shaker`, `retract the arm from the mayonnaise`, `retract the arm from the condiment bottle`, `retract the arm from the mustard`
- navigate: `search for the dining counter`, `go to the dining counter`, `search for the cabinet`, `go to the cabinet`, `go back to the cabinet`
