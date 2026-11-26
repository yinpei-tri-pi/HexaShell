Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `go to the left drawer` | you | the drawer the task names (beside the base on that side, under the board) is straight ahead, its handle in view |
| 2 | `reach to the left drawer handle` | System1 | the open hand is just at that drawer's handle, not at the next drawer's |
| 3 | `grasp the left drawer handle` | System1, check closely | the fingers are closed on the handle (`state().holding`), not closed beside a small knob |
| 4 | `pull the left drawer open` | System1 | the drawer is pulled well out: the knife and the peeler wholly out from under the counter top |
| 5 | `reach to the knife in the drawer` | System1 | the open hand is just above the knife's handle, not pressing on the drawer |
| 6 | `grasp the knife` | System1, check closely | the fingers are closed around the handle (`state().holding`), the gap near the handle's thickness - not a thin pinch |
| 7 | `lift the knife out of the drawer` | System1, check closely | the knife is above the drawer, still in the fingers, the gap as at the grasp |
| 8 | `carry the knife to the cutting board` | System1, often needs one `continue to` | the knife is still held and its whole length over the board - not yet in place: the next step puts it there |
| 9 | `lower the knife onto the cutting board` | System1 | the knife is down flat on one half of the board, its middle near the board's centre line, still in the fingers |
| 10 | `release the knife on the cutting board` | System1 | the fingers are open and the knife lies on the board where it was set |
| 11 | `reach to the peeler in the drawer` | System1 | the open hand is just above the peeler's handle, not pressing on the drawer |
| 12 | `grasp the peeler` | System1, check closely | the fingers are closed around the handle (`state().holding`), the gap near the handle's thickness - not a thin pinch |
| 13 | `lift the peeler out of the drawer` | System1, check closely | the peeler is above the drawer, still in the fingers, the gap as at the grasp |
| 14 | `carry the peeler to the cutting board` | System1, often needs one `continue to` | the peeler is still held over the board's other half, beside the knife - not yet in place: the next step puts it there |
| 15 | `lower the peeler onto the cutting board` | System1 | the peeler is down on the board beside the knife, not on it, still in the fingers |
| 16 | `release the peeler on the cutting board` | System1 | the fingers are open and both tools lie on the board, their middles well inside it |
| 17 | `retract the arm from the cutting board` | System1 | the hand is well clear above the board, the tools stayed where they were |

If a step goes wrong:

- `reach to the left drawer handle` stopped partway: `continue to reach to the left drawer handle`
- `grasp the left drawer handle` closed on nothing (a small knob): grasp it yourself (the notes say how), then give System1 the pull
- `pull the left drawer open` left the tools under the counter top: `pull the left drawer further open`, or pull it yourself (the hand inside against its front panel, no grasp, pulled straight out)
- `grasp the knife` held only a thin pinch: open the fingers and grasp it yourself, deeper, then lift it straight up yourself
- `lift the knife out of the drawer` dropped it into the drawer: grasp it again yourself, deeper
- `carry the knife to the cutting board` stopped partway: `continue to carry the knife to the cutting board`
- `grasp the peeler` held only a thin pinch: open the fingers and grasp it yourself, deeper, then lift it straight up yourself
- `lift the peeler out of the drawer` dropped it into the drawer: grasp it again yourself, deeper
- `carry the peeler to the cutting board` stopped partway: `continue to carry the peeler to the cutting board`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 2):

```json
{"thought": "<what the last step did>; next, reach to the left drawer handle, by System1: <why System1>", "judge": "subgoal_complete", "subgoal": "reach to the left drawer handle", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the drawer handle`, `reach to the knife in the drawer`, `reach to the peeler in the drawer`, `reach to the peeler`, `reach to the knife`
- grasp: `grasp the knife`, `grasp the peeler`, `grasp the drawer handle`, `grasp the drawer edge`
- pull: `pull the drawer open`, `pull the drawer wider open`, `pull the drawer further open`, `pull the drawer partially open`, `pull the drawer wider`
- lift: `lift the knife`, `lift the peeler`, `lift the knife out of the drawer`, `lift the peeler out of the drawer`, `lift the peeler out of the drawer toward the cutting board`
- carry: `carry the knife to the cutting board`, `carry the peeler to the cutting board`, `carry the knife over the cutting board`, `carry the peeler over the cutting board`
- lower / release: `release the knife on the cutting board`, `release the peeler on the cutting board`, `release the knife onto the cutting board`, `release the peeler onto the cutting board`, `release the drawer handle`
- retract: `retract the arm`, `retract the arm from the cutting board`, `retract the arm from the knife`, `retract the arm from the drawer handle`, `retract the arm from the drawer`
- navigate: `go to the cutting board on the counter`, `search for the cutting board on the counter`, `search for the open drawer`, `go to the open drawer`, `reposition the base to the cutting board`
