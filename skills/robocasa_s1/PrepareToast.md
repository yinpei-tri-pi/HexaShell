Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the bread` | System1, often needs one `continue to` | the open hand is just at the bread on the shelf - not at the jam beside it -, not touching or pushing it |
| 2 | `grasp the bread` | System1 | the fingers are closed around the bread (`state().holding`, the wrist picture) |
| 3 | `lift the bread` | System1 | the bread is off the shelf, still in the fingers |
| 4 | `carry the bread to the cutting board` | System1, often needs one `continue to` | the bread is still held, over the middle of the cutting board - not yet in place: the next step puts it there |
| 5 | `lower the bread onto the cutting board` | System1 | the bread is down on the board near its middle, still in the fingers |
| 6 | `release the bread` | System1 | the fingers are open and the bread lies on the board near its middle |
| 7 | `retract the arm from the bread` | System1 | the hand is clear of the bread, nothing came with it |
| 8 | `reach to the jam` | System1, often needs one `continue to` | the open hand is just at the jam on the shelf, not touching or pushing it |
| 9 | `grasp the jam` | System1 | the fingers are closed around the jam (`state().holding`, the wrist picture) |
| 10 | `lift the jam` | System1 | the jam is off the shelf, still in the fingers |
| 11 | `carry the jam to the counter` | System1 | the jam is still held, over bare counter beside the cutting board (not over the board or the knife) - not yet in place: the next step puts it there |
| 12 | `lower the jam onto the counter` | System1 | the jam stands on the bare counter, still in the fingers |
| 13 | `release the jam on the counter` | System1 | the fingers are open and the jam stays standing on the counter, off the board |
| 14 | `retract the arm from the jam` | System1 | the hand is clear of the jam, nothing came with it |
| 15 | `reach to the right cabinet door` | System1, check closely | the hand is at the outer face of the right door near its free edge - not behind it, not at the other door (one door only: `reach to the cabinet door`) |
| 16 | `push the right cabinet door closed` | System1 | the right cabinet door is fully shut, flush with the cabinet, no gap |
| 17 | `reach to the left cabinet door` | System1, check closely | the hand is at the outer face of the left door near its free edge, the right door still shut |
| 18 | `push the left cabinet door closed` | System1 | both cabinet doors are fully shut, flush, no gap |

If a step goes wrong:

- `reach to the bread` stopped partway: `continue to reach to the bread`; went to the jam beside it: move the open hand to the bread yourself, a short `goto` from where it is
- `grasp the bread` missed or slipped: open the fingers, then `grasp the bread again`
- `carry the bread to the cutting board` stopped partway: `continue to carry the bread to the cutting board`; still off the board's middle: move it over the middle yourself at that height
- `lower the bread onto the cutting board` stopped partway: `continue to lower the bread onto the cutting board`
- `reach to the jam` stopped partway: `continue to reach to the jam`
- `grasp the jam` missed or slipped: open the fingers, then `grasp the jam again`
- `carry the jam to the counter` stopped partway: `continue to carry the jam to the counter`
- `lower the jam onto the counter` stopped with the jam still in the air: `continue to lower the jam onto the counter`
- `reach to the right cabinet door` stopped at a joint limit or short of the door (its edge beside or behind the hand): drive the base back and toward that side yourself (`reposition the base to the right cabinet door`), then `reach to the right cabinet door again`
- `push the right cabinet door closed` left a gap: `continue to push the right cabinet door closed` once, then finish it yourself: from in front of the cabinet, the closed hand level on the door's face near its free edge, a short straight push in
- `push the left cabinet door closed` left a gap: the same, with `continue to push the left cabinet door closed`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the bread, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the bread", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the bread`, `reach to the jam`, `reach to the left cabinet door`, `reach to the right cabinet door`, `reach for the bread`
- grasp: `grasp the bread`, `grasp the jam`, `grasp the jam jar`, `grasp the bread loaf`
- pull: `pull the jam out of the cabinet`, `pull the bread out of the cabinet`
- push: `push the right cabinet door closed`, `push the left cabinet door closed`, `push the cabinet door closed`, `push the cabinet right door closed`, `push the cabinet left door closed`
- lift: `lift the jam`, `lift the bread`
- carry: `carry the bread to the cutting board`, `carry the jam to the counter`, `carry the jam jar to the counter`, `carry the jam out of the cabinet toward the counter`, `carry the bread out of the cabinet toward the cutting board`
- lower / release: `release the jam on the counter`, `release the bread on the cutting board`, `release the jam`, `release the bread`, `release the bread onto the cutting board`
- retract: `retract the arm from the jam`, `retract the arm from the bread`, `retract the arm`, `retract the arm from the right cabinet door`, `retract from the right cabinet door`
