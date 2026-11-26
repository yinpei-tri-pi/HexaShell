Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the avocado` | System1 | the open hand is just at the avocado, not touching or pushing it |
| 2 | `grasp the avocado` | System1 | the fingers are closed around the avocado (`state().holding`, the wrist picture) |
| 3 | `lift the avocado` | System1 | the avocado is clear of the counter, still in the fingers |
| 4 | `carry the avocado to the plate` | System1 | the avocado is still held, over one half of the plate - not yet in place: the next step puts it there |
| 5 | `lower the avocado onto the plate` | System1 | the avocado is down on the plate, inside its rim, still in the fingers |
| 6 | `release the avocado` | System1, often needs one `continue to` | the fingers are open and the avocado rests on the plate, inside its rim |
| 7 | `retract the arm from the plate` | System1 | the hand is clear of the plate, nothing came with it |
| 8 | `reach to the bread` | System1 | the open hand is just at the bread, not touching or pushing it |
| 9 | `grasp the bread` | System1 | the fingers are closed around the bread (`state().holding`, the wrist picture) |
| 10 | `lift the bread` | System1 | the bread is clear of the counter, still in the fingers |
| 11 | `carry the bread to the plate` | System1 | the bread is still held, over the free half of the plate beside the avocado - not yet in place: the next step puts it there |
| 12 | `lower the bread onto the plate` | System1 | the bread is down on the plate beside the avocado, not on it, still in the fingers |
| 13 | `release the bread` | System1, often needs one `continue to` | the fingers are open (`state().gripper`) and the bread rests on the plate beside the avocado, inside the rim |
| 14 | `retract the arm from the plate` | System1 | the hand is clear of the plate, nothing came with it |
| 15 | `reach to the jam in the cabinet` | System1 | the open hand is just at the jam on the shelf - not at the thing behind or beside it -, not touching or pushing it |
| 16 | `grasp the jam` | System1 | the fingers are closed around the jam (`state().holding`, the wrist picture) |
| 17 | `lift the jam` | System1 | the jam is off the shelf, still in the fingers |
| 18 | `carry the jam to the counter next to the plate` | System1 | the jam is still held, over bare counter just outside the plate's rim - not yet in place: the next step puts it there |
| 19 | `lower the jam next to the plate` | System1, often needs one `continue to` | the jam is down on the counter right beside the plate, off the plate, still in the fingers |
| 20 | `release the jam` | System1, often needs one `continue to` | the fingers are open and the jam stands on the counter beside the plate |
| 21 | `retract the arm from the jam` | System1 | the hand is clear of the jam and the plate, nothing came with it |
| 22 | `reach to the left cabinet door` | System1 | the open hand is at the left cabinet door's free edge, on its outer face, not behind it |
| 23 | `push the left cabinet door closed` | System1 | the left cabinet door is fully shut, no gap |
| 24 | `reach to the right cabinet door` | System1 | the hand is at the right cabinet door's free edge, on its outer face, the left door still shut |
| 25 | `push the right cabinet door closed` | System1 | both cabinet doors are fully shut, no gap |

If a step goes wrong:

- `reach to the avocado` stopped partway: `continue to reach to the avocado`
- `grasp the avocado` missed or slipped: open the fingers, then `grasp the avocado again`
- `lower the avocado onto the plate` stopped partway: `continue to lower the avocado onto the plate`
- `reach to the bread` stopped partway: `continue to reach to the bread`
- `grasp the bread` missed or slipped: open the fingers, then `grasp the bread again`
- `carry the bread to the plate` stopped partway: `continue to carry the bread to the plate`
- `lower the bread onto the plate` stopped with the bread still in the air: `continue to lower the bread onto the plate`, then the last few cm yourself
- `release the bread` ended with the fingers still closed: `release the bread again`
- `grasp the jam` missed or slipped: open the fingers, then `grasp the jam again`
- `carry the jam to the counter next to the plate` stopped partway: `continue to carry the jam to the counter next to the plate`
- `lower the jam next to the plate` stopped with the jam still in the air: `continue to lower the jam next to the plate`, then the last few cm yourself
- `push the left cabinet door closed` left a gap: `continue to push the left cabinet door closed` once, then finish it yourself: the closed hand level on the door's face near its free edge, a short straight push in
- `push the right cabinet door closed` left a gap: the same, with `continue to push the right cabinet door closed`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the avocado, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the avocado", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the right cabinet door`, `reach to the left cabinet door`, `reach to the avocado`, `reach to the bread`, `reach to the jam in the cabinet`
- grasp: `grasp the jam`, `grasp the bread`, `grasp the avocado`, `grasp the jam jar`
- pull: `pull the jam out of the cabinet`
- push: `push the right cabinet door closed`, `push the left cabinet door closed`, `close the right cabinet door`, `close the left cabinet door`, `push the left cabinet door the rest of the way open`
- lift: `lift the avocado`, `lift the bread`, `lift the jam`
- carry: `carry the avocado to the plate`, `carry the bread to the plate`, `carry the jam to the counter next to the plate`, `carry the jam to the plate`, `carry the jam next to the plate`
- lower / release: `place the jam next to the plate`, `place the bread on the plate`, `place the avocado on the plate`, `release the jam next to the plate`, `place the avocado onto the plate`
- press: `press against the cabinet doors`
- retract: `retract the arm from the plate`, `retract the arm`, `retract the arm from the jam`, `retract the arm with the jam`, `retract the arm from the right cabinet door`
- navigate: `go to the jam in the cabinet`, `search for the jam in the cabinet`, `search for the plate on the counter`, `go to the plate on the counter`, `search for the cabinet doors`
