Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. est_len: three choices for
`robot.s1(est_len=...)` (see section 7).

| # | step | who | est_len choices | check after it |
|---|---|---|---|---|
| 1 | `reposition the base to face the drawer` | System1 | 50 / 75 / 100 | it did what the words say |
| 2 | `reach to the drawer handle` | System1 | 50 / 75 / 100 | the open hand is just at the drawer handle, not touching or pushing it |
| 3 | `grasp the drawer handle` | System1 | 50 / 75 / 100 | the fingers are closed around the drawer handle (`state().holding`, the wrist picture) |
| 4 | `pull the drawer open` | System1 | 50 / 75 / 100 | the drawer is open wide |
| 5 | `release the handle` | System1 | 50 / 75 / 100 | the fingers are open and the handle stayed where it was set |
| 6 | `reach to the straw inside the drawer` | System1, check closely | 75 / 125 / 150 | the open hand is just at the straw, not touching or pushing it |
| 7 | `grasp the straw` | System1, check closely | 50 / 75 / 100 | the fingers are closed around the straw (`state().holding`, the wrist picture) |
| 8 | `lift the straw out of the drawer` | System1 | 50 / 75 / 100 | the straw is clear of what it stood on, still in the fingers |
| 9 | `search for the glass cup on the dining counter` | System1 | 125 / 200 / 250 | the glass cup is ahead of the base, in view of the cameras |
| 10 | `go to the glass cup on the dining counter` | System1 | 50 / 75 / 100 | the glass cup is ahead of the base, in view of the cameras |
| 11 | `carry the straw to the glass cup` | System1, check closely | 50 / 75 / 100 | the straw is still held and near the glass cup - not yet in place: the next step puts it there |
| 12 | `lower the straw into the glass cup` | System1 | 50 / 75 / 100 | the straw is down inside the glass cup, still in the fingers |
| 13 | `release the straw` | System1 | 50 / 75 / 100 | the fingers are open and the straw stayed where it was set |
| 14 | `retract the arm` | System1 | 50 / 75 / 100 | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach to the drawer handle` stopped partway: `continue to reach to the drawer handle`
- `grasp the drawer handle` missed or slipped: open the fingers, then `grasp the drawer handle again`
- `pull the drawer open` stopped partway: `continue to pull the drawer open`
- `lift the straw out of the drawer` stopped partway: `continue to lift the straw out of the drawer`
- `search for the glass cup on the dining counter` stopped partway: `continue to search for the glass cup on the dining counter`
- `go to the glass cup on the dining counter` stopped partway: `continue to go to the glass cup on the dining counter`
- `carry the straw to the glass cup` stopped partway: `continue to carry the straw to the glass cup`
- `lower the straw into the glass cup` stopped partway: `continue to lower the straw into the glass cup`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reposition the base to face the drawer, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reposition the base to face the drawer", "code": "print(robot.s1(est_len=50))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len choices):

- reach: `reach to the drawer handle` (50 / 75 / 100), `reach to the straw` (50 / 75 / 125), `reach into the drawer to the straw` (50 / 150 / 175), `reach to the straw in the drawer` (50 / 75 / 100), `reach to the straw inside the drawer` (75 / 125 / 150)
- grasp: `grasp the straw` (50 / 75 / 100), `grasp the drawer handle` (50 / 75 / 100)
- pull: `pull the drawer open` (50 / 75 / 100), `pull the drawer wider open` (50 / 75 / 100), `pull the drawer further open` (50 / 75 / 100), `pull the drawer partially open` (50 / 75 / 100), `pull the drawer handle to open the drawer partially` (50 / 75 / 125)
- lift: `lift the straw out of the drawer` (50 / 75 / 100), `lift the straw` (50 / 75 / 100), `lift the straw clear of the drawer` (50 / 75 / 100)
- carry: `carry the straw to the glass cup` (50 / 75 / 100), `carry the straw to the glass cup on the dining counter` (50 / 125), `carry the straw over the glass cup` (50 / 75 / 100)
- lower / release: `release the straw into the glass cup` (50), `lower the straw into the glass cup` (50 / 75 / 100), `release the drawer handle` (50 / 75 / 100), `release the straw inside the glass cup` (50 / 75 / 100), `release the straw` (50 / 75 / 100)
- retract: `retract the arm` (50 / 75 / 100), `retract the arm from the glass cup` (50 / 75 / 100), `retract the arm from the drawer handle` (50 / 75 / 100), `retract the arm from the handle` (50 / 75 / 125), `retract the arm away from the glass cup` (50)
- navigate: `go to the glass cup on the dining counter` (50 / 75 / 100), `search for the glass cup on the dining counter` (125 / 200 / 250), `reposition the base to face the drawer` (50 / 75 / 100), `search for a glass cup on the dining counter` (150 / 200 / 250), `reposition the base to align with the drawer` (50 / 75 / 100)
