Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the first bell pepper in the cabinet` | System1 | the open hand is just at the bell pepper you named (by its place), not the other one, not pushing it |
| 2 | `grasp the first bell pepper` | System1 | the fingers are closed around the bell pepper (`state().holding`, the wrist picture) |
| 3 | `lift the first bell pepper out of the cabinet` | System1, check closely | the bell pepper is out of the cabinet, still in the fingers; note the gap |
| 4 | `search for the bowls on the counter` | System1 | a bowl, better both, in view of the cameras, the bell pepper still held |
| 5 | `go to the bowls on the counter` | System1 | the bowl for the cabinet pair (the nearer one) is straight ahead of the base, within easy reach |
| 6 | `carry the first bell pepper to the bowl on the left` | System1 | the bell pepper is still held and over that bowl's middle - not yet in place: the next step puts it there |
| 7 | `lower the first bell pepper into the bowl on the left` | System1 | the bell pepper is down inside the bowl, still in the fingers |
| 8 | `release the first bell pepper` | System1 | the fingers are open and the bell pepper rests in the bowl |
| 9 | `retract the arm from the bowl` | System1 | the hand is clear of the bowl, nothing came with it |
| 10 | `go to the cabinet` | System1 | the open shelf is straight ahead, the second bell pepper in view and not behind a door |
| 11 | `reach to the second bell pepper in the cabinet` | System1 | the open hand is just at the second bell pepper, not pushing it |
| 12 | `grasp the second bell pepper` | System1 | the fingers are closed around the bell pepper (`state().holding`, the wrist picture) |
| 13 | `lift the second bell pepper out of the cabinet` | System1, check closely | the bell pepper is out of the cabinet, still in the fingers; note the gap |
| 14 | `go to the bowls on the counter` | System1 | the bowl with the first bell pepper is straight ahead of the base, within easy reach |
| 15 | `carry the second bell pepper to the bowl on the left` | System1 | over the same bowl as the first, beside it - not yet in place: the next step puts it there |
| 16 | `lower the second bell pepper into the bowl on the left` | System1 | the bell pepper is down inside the bowl beside the first, still in the fingers |
| 17 | `release the second bell pepper` | System1 | the fingers are open; both bell peppers rest in the bowl itself, not one on the other |
| 18 | `retract the arm from the bowl` | System1 | the hand is clear of the bowl, nothing came with it |
| 19 | `go to the sink` | System1 | the basin is straight ahead, the sweet potato in it within easy reach |
| 20 | `reach to the sweet potato in the sink` | System1 | the open hand is just at the sweet potato, not on the rim or the spout |
| 21 | `grasp the sweet potato` | System1 | the fingers are closed around the sweet potato (`state().holding`, the wrist picture) |
| 22 | `lift the sweet potato out of the sink` | System1, check closely | the sweet potato is above the counter in the fingers (a thin piece can hang there while the gripper reads empty: look) |
| 23 | `carry the sweet potato to the bowl on the right` | System1 | it is held over the OTHER bowl, the empty one - not yet in place: the next step puts it there |
| 24 | `lower the sweet potato into the bowl on the right` | System1 | the sweet potato is down inside that bowl, still in the fingers |
| 25 | `release the sweet potato` | System1 | the fingers are open and the sweet potato rests in the other bowl |

If a step goes wrong:

- `reach to the first bell pepper in the cabinet` went to the other one: correct it yourself with a short move, then give System1 the grasp
- `grasp the first bell pepper` missed or slipped: open the fingers, then `grasp the first bell pepper again`
- `lift the first bell pepper out of the cabinet` dropped it on the shelf: grasp it again; on the counter or the floor: off track, recover by hand
- `search for the bowls on the counter` stopped partway: `continue to search for the bowls on the counter`
- `go to the bowls on the counter` stopped partway or far from the bowl: drive to it yourself (`go to the bowl on the left`)
- `carry the first bell pepper to the bowl on the left` stopped partway: `continue to carry the first bell pepper to the bowl on the left`
- `go to the cabinet` ended with the second bell pepper behind a swung-back door: `reach to the right cabinet door handle`, `pull the right cabinet door open`, then the reach
- `go to the sink` stopped partway: `continue to go to the sink`
- `lift the sweet potato out of the sink` said it let go but it hangs in the fingers: lift it on yourself
- `carry the sweet potato to the bowl on the right` stopped partway or the bowl is far: drive to that bowl yourself, then `lower the sweet potato into the bowl on the right`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the first bell pepper in the cabinet, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the first bell pepper in the cabinet", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the potato in the sink`, `reach to the potato on the right`, `reach to the apple in the sink`, `reach for the mushroom in the sink`, `reach to the pear in the sink`
- grasp: `grasp the potato`, `grasp the pear`, `grasp the tangerine`, `grasp the mango`, `grasp the peach`
- pull: `pull the orange out of the cabinet`, `pull the second mango back from the shelf`, `pull the mushroom out of the cabinet`, `pull the second mushroom out of the cabinet`, `pull the first carrot out of the cabinet`
- lift: `lift the tangerine`, `lift the pear out of the sink`, `lift the tangerine out of the sink`, `lift the avocado out of the sink`, `lift the sweet potato out of the sink`
- carry: `carry the potato to the bowl on the left`, `carry the tangerine to the bowl on the left`, `carry the kiwi to the bowl on the left`, `carry the peach to the bowl on the right`, `carry the pear to the bowl on the left`
- lower / release: `release the avocado into the bowl on the left`, `lower the cucumber to the red bowl`, `release the cucumber into the red bowl`, `place the kiwi into the bowl on the left`, `place the first squash into the bowl on the left`
- retract: `retract the arm from the bowl`, `retract the arm`, `retract the arm from the left bowl`, `retract the arm from the bowl on the right`, `retract the arm from the bowl on the left`
- navigate: `search for the bowls on the counter`, `go to the bowls on the counter`, `search for the cabinet`, `go to the cabinet`, `go to the sink`
