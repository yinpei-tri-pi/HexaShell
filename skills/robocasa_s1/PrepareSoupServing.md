Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the left cabinet door handle` | System1 | the hand is at the left door's handle, not the right one beside it; it often closes on it already (`state().holding`) |
| 2 | `grasp the left cabinet door handle` | System1 | the fingers are closed snugly around the left cabinet door handle (skip this step when the reach already holds it) |
| 3 | `pull the left cabinet door open` | System1 | the left cabinet door stands wide open and the hand has let go of it |
| 4 | `reach to the right cabinet door handle` | System1 | the hand is at the right door's handle; it often closes on it already (`state().holding`) |
| 5 | `grasp the right cabinet door handle` | System1 | the fingers are closed snugly around the right cabinet door handle (skip this step when the reach already holds it) |
| 6 | `pull the right cabinet door open` | System1 | the right cabinet door stands wide open and the whole ladle is in view |
| 7 | `reach to the ladle inside the cabinet` | System1 | the open hand is just at the ladle's handle or scoop on the shelf, not pushing it |
| 8 | `grasp the ladle` | System1 | the fingers are closed around the ladle (`state().holding`, the wrist picture) |
| 9 | `lift the ladle` | System1 | the ladle is up and out of the cabinet, still in the fingers |
| 10 | `search for the pot on the stove` | System1, check closely | the pot on the stove is in view |
| 11 | `go to the pot on the stove` | System1, check closely | the base faces the pot, close in front of the stove, the ladle still held |
| 12 | `carry the ladle to the pot on the stove` | System1 | the ladle is still held, its scoop above the pot's opening - not yet down: the next step puts it there |
| 13 | `lower the ladle into the pot on the stove` | System1, often needs one `continue to` | the scoop is down inside the pot toward its middle, not on the rim, still in the fingers |
| 14 | `release the ladle into the pot` | System1 | the fingers are open and the ladle lies in the pot, its scoop inside |
| 15 | `retract the arm from the pot` | System1 | the hand is clear of the pot, nothing came with it |
| 16 | `go back to the cabinet` | System1, check closely | the base is back square in front of the open cabinet, where it stood to open it |
| 17 | `reach to the left cabinet door` | System1 | the open hand is at the outside of the open left door, near its free edge |
| 18 | `push the left cabinet door closed` | System1 | the left cabinet door is shut, flush with the cabinet front |
| 19 | `reach to the right cabinet door` | System1 | the open hand is at the outside of the open right door, near its free edge |
| 20 | `push the right cabinet door closed` | System1 | the right cabinet door is shut, flush with the cabinet front |
| 21 | `retract the arm from the cabinet` | System1, check closely | the hand is clear, and both doors lie flush at the seam - neither one a crack open |

If a step goes wrong:

- `reach to the left cabinet door handle` stopped partway: `continue to reach to the left cabinet door handle`
- `grasp the left cabinet door handle` missed or slipped: open the fingers, then `grasp the left cabinet door handle again`
- `pull the left cabinet door open` left it partway: `continue to pull the left cabinet door open`
- `pull the right cabinet door open` left it partway: `continue to pull the right cabinet door open`
- `grasp the ladle` missed or slipped: open the fingers, then `grasp the ladle again`
- `lift the ladle` stopped with the ladle still inside the cabinet: `continue to lift the ladle`
- `go to the pot on the stove` stopped elsewhere or the pot is not ahead: drive there yourself in straight legs, backing clear of the open doors before any turn
- `lower the ladle into the pot on the stove` stopped above the pot: `continue to lower the ladle into the pot on the stove`; the scoop over the rim: move it yourself a few centimetres toward the pot's middle, then release
- `go back to the cabinet` stopped elsewhere: drive yourself back to where the base stood to open the doors
- a door is still a crack open after its push (it stands proud of its neighbour at the seam): press it shut yourself, the closed hand moved onto its face beside the handle
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the left cabinet door handle, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the left cabinet door handle", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the left cabinet door`, `reach to the right cabinet door`, `reach to the ladle`, `reach to the right cabinet door handle`, `reach to the left cabinet door handle`
- grasp: `grasp the ladle`, `grasp the cabinet door handle`, `grasp the right cabinet door handle`, `grasp the left cabinet door handle`, `grasp the handle`
- pull: `pull the left cabinet door open`, `pull the right cabinet door open`, `pull the cabinet door open`, `pull the ladle out of the cabinet`, `pull the cabinet left door open`
- push: `push the left cabinet door closed`, `push the right cabinet door closed`, `push the cabinet door closed`, `push the cabinet door the rest of the way open`, `push the cabinet left door closed`
- lift: `lift the ladle out of the cabinet`, `lift the ladle`
- carry: `carry the ladle to the pot`, `carry the ladle to the pot on the stove`, `carry the ladle out of the cabinet`, `carry the ladle out of the cabinet toward the pot`, `carry the ladle over the pot`
- lower / release: `release the ladle into the pot`, `place the ladle onto the pot`
- retract: `retract the arm from the pot`, `retract the arm`, `retract the arm from the right cabinet door`, `retract the ladle from the cabinet`, `retract the arm from the pot on the stove`
- navigate: `go to the pot on the stove`, `search for the pot on the stove`, `search for the cabinet`, `go to the cabinet`, `go back to the cabinet`
