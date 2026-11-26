Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach for the apple` | System1, check closely | the open hand is over the apple on the plate - not another fruit, not one already in a bowl |
| 2 | `grasp the apple` | System1 | the fingers are closed around the apple (`state().holding`, the wrist picture) |
| 3 | `lift the apple` | System1 | the apple is clear of the plate and the other fruits, still in the fingers |
| 4 | `carry the apple to the bowl on the right` | System1 | the apple is held over the middle of the opening of the bowl on the right - not yet in it: the next step lowers it |
| 5 | `lower the apple into the bowl on the right` | System1 | the apple is down inside the bowl on the right, below its rim, beside any fruit already there, still in the fingers |
| 6 | `release the apple` | System1 | the fingers are open and the apple rests inside the bowl on the right |
| 7 | `retract the arm from the bowl on the right` | System1 | the hand is clear of the bowl on the right, nothing came with it |
| 8 | `reach for the peach` | System1, check closely | the open hand is over the peach on the plate - not another fruit, not one already in a bowl |
| 9 | `grasp the peach` | System1 | the fingers are closed around the peach (`state().holding`, the wrist picture) |
| 10 | `lift the peach` | System1 | the peach is clear of the plate and the other fruits, still in the fingers |
| 11 | `carry the peach to the bowl on the right` | System1 | the peach is held over the middle of the opening of the bowl on the right - not yet in it: the next step lowers it |
| 12 | `lower the peach into the bowl on the right` | System1 | the peach is down inside the bowl on the right, below its rim, beside any fruit already there, still in the fingers |
| 13 | `release the peach` | System1 | the fingers are open and the peach rests inside the bowl on the right |
| 14 | `retract the arm from the bowl on the right` | System1 | the hand is clear of the bowl on the right, nothing came with it |
| 15 | `reach for the orange` | System1, check closely | the open hand is over the orange on the plate - not another fruit, not one already in a bowl |
| 16 | `grasp the orange` | System1 | the fingers are closed around the orange (`state().holding`, the wrist picture) |
| 17 | `lift the orange` | System1 | the orange is clear of the plate and the other fruits, still in the fingers |
| 18 | `pan the base left to the bowl on the left` | System1 | the base stands square in front of the bowl on the left, within easy reach, the orange still held |
| 19 | `carry the orange to the bowl on the left` | System1 | the orange is held over the middle of the opening of the bowl on the left - not yet in it: the next step lowers it |
| 20 | `lower the orange into the bowl on the left` | System1 | the orange is down inside the bowl on the left, below its rim, beside any fruit already there, still in the fingers |
| 21 | `release the orange` | System1 | the fingers are open and the orange rests inside the bowl on the left |
| 22 | `retract the arm from the bowl on the left` | System1 | the hand is clear of the bowl on the left, nothing came with it |
| 23 | `pan the base right to the plate` | System1 | the base stands in front of the plate again, the fruit left on it within easy reach |
| 24 | `reach for the kiwi` | System1, check closely | the open hand is over the kiwi on the plate - not another fruit, not one already in a bowl |
| 25 | `grasp the kiwi` | System1 | the fingers are closed around the kiwi (`state().holding`, the wrist picture) |
| 26 | `lift the kiwi` | System1 | the kiwi is clear of the plate and the other fruits, still in the fingers |
| 27 | `pan the base left to the bowl on the left` | System1 | the base stands square in front of the bowl on the left, within easy reach, the kiwi still held |
| 28 | `carry the kiwi to the bowl on the left` | System1 | the kiwi is held over the middle of the opening of the bowl on the left - not yet in it: the next step lowers it |
| 29 | `lower the kiwi into the bowl on the left` | System1 | the kiwi is down inside the bowl on the left, below its rim, beside any fruit already there, still in the fingers |
| 30 | `release the kiwi` | System1 | the fingers are open and the kiwi rests inside the bowl on the left |
| 31 | `retract the arm from the bowl on the left` | System1 | the hand is well away from all four fruits; the episode ends here when each bowl holds two |

If a step goes wrong:

- `reach for the apple` went to another fruit or to one already in a bowl: move the open hand yourself over the apple (a short `goto` to its measured centre), then give System1 `grasp the apple`
- `grasp the apple` missed or slipped: open the fingers, then `grasp the apple again`
- `lift the apple` stopped partway: `continue to lift the apple`
- `carry the apple to the bowl on the right` stopped over the rim: `continue to carry the apple to the bowl on the right`
- `lower the apple into the bowl on the right` stopped above the rim: `continue to lower the apple into the bowl on the right`, or finish it yourself with a short move in and down
- `pan the base left to the bowl on the left` stopped short, overshot or turned the base: drive yourself sideways (`robot.drive(left=...)`) until the bowl is straight ahead
- `pan the base right to the plate` stopped short or overshot: drive yourself sideways back in front of the plate
- a fruit fell outside a bowl: pick it up yourself from where it lies, then give System1 the next step
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the apple, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach for the apple", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach for the kiwi`, `reach for the mango`, `reach for the peach`, `reach for the apple`, `reach for the tangerine`
- grasp: `grasp the kiwi`, `grasp the mango`, `grasp the peach`, `grasp the apple`, `grasp the orange`
- lift: `lift the peach`, `lift the tangerine`, `lift the pear`, `lift the mango`, `lift the orange`
- carry: `carry the apple to the bowl on the right`, `carry the kiwi to the bowl on the right`, `carry the tangerine to the bowl on the right`, `carry the banana to the bowl on the left`, `carry the orange to the bowl on the left`
- lower / release: `place the apple into the bowl on the left`, `release the tangerine into the bowl on the right`, `place the mango into the bowl on the left`, `place the pear into the bowl on the right`, `place the mango into the bowl on the right`
- retract: `retract the arm`, `retract the arm from the bowl on the right`, `retract the arm from the right bowl`, `retract the arm from the bowl on the left`, `retract the arm from the left bowl`
- navigate: `search for a bowl on the dining counter`, `go to the bowl on the dining counter`, `search for the plate on the dining counter`, `go to the plate on the dining counter`, `go back to the plate on the dining counter`
