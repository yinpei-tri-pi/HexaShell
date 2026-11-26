Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach for the first chicken drumstick` | System1 | the open hand is over the thick meaty end of one drumstick, a finger either side of it, not touching it |
| 2 | `grasp the first chicken drumstick` | System1, check closely | the fingers are closed around the meaty end (`state().holding`, the wrist picture), not pinching the thin bone or the tip |
| 3 | `lift the first chicken drumstick` | System1, check closely | the drumstick is up out of the pan, still in the fingers, the gap as wide as when they closed - a narrower gap means it is sliding out |
| 4 | `search for the plates on the dining counter` | System1, check closely | both plates on the dining counter are in view, the drumstick still held |
| 5 | `go to the plates on the dining counter` | System1, check closely | the base stands square in front of one plate, close enough to reach its middle, the drumstick still held |
| 6 | `carry the drumstick to the plate on the right` | System1, often needs one `continue to` | the drumstick is held over the middle of that plate, not over its rim - not yet down: the next step puts it there |
| 7 | `lower the drumstick onto the plate on the right` | System1 | the drumstick is down on the plate near its middle, still in the fingers (or let go there) |
| 8 | `release the drumstick` | System1 | the fingers are open and the drumstick lies on the plate near its middle, not on the rim |
| 9 | `retract the arm from the plate on the right` | System1 | the hand is well clear of the plate, nothing came with it |
| 10 | `go to the pan on the stove` | System1 | the base is back square in front of the stove, the pan with the other drumstick within reach |
| 11 | `reach for the second chicken drumstick` | System1 | the open hand is over the thick meaty end of the drumstick left in the pan, not touching it |
| 12 | `grasp the second chicken drumstick` | System1, check closely | the fingers are closed around the meaty end (`state().holding`, the wrist picture), not pinching the thin bone or the tip |
| 13 | `lift the second chicken drumstick` | System1, check closely | the drumstick is up out of the pan, still in the fingers, the gap as wide as when they closed |
| 14 | `go to the other plate on the dining counter` | System1, check closely | the base stands square in front of the empty plate, close enough to reach its middle, the drumstick still held |
| 15 | `carry the drumstick to the plate on the left` | System1, often needs one `continue to` | the drumstick is held over the middle of the empty plate, not over its rim - not yet down: the next step puts it there |
| 16 | `lower the drumstick onto the plate on the left` | System1 | the drumstick is down on that plate near its middle, still in the fingers (or let go there) |
| 17 | `release the drumstick` | System1 | the fingers are open and each plate holds one drumstick near its middle |
| 18 | `retract the arm from the plate on the left` | System1 | the hand is well away from both drumsticks; the episode ends here when both plates count |

If a step goes wrong:

- `reach for the first chicken drumstick` stopped partway: `continue to reach for the first chicken drumstick`
- `grasp the first chicken drumstick` missed or holds only the bone or the tip: open the fingers, then `grasp the first chicken drumstick again`; still wrong: grasp it yourself (the notes say how)
- `lift the first chicken drumstick` dropped it back into the pan: do not give it back to System1: grasp it yourself and lift it yourself straight up
- `lift the first chicken drumstick` left the gap narrower than at the close: set it down on the counter beside the stove, open, and grasp its thick end yourself
- `search for the plates on the dining counter` opened the fingers, or ended with no plates in view: pick the drumstick up again yourself if it fell; turn the base yourself, a look after each turn
- `go to the plates on the dining counter` stopped short, at a slant or against the counter: drive the last part yourself, square to the plate
- `carry the drumstick to the plate on the right` stopped over the rim: `continue to carry the drumstick to the plate on the right`
- `lower the drumstick onto the plate on the right` stopped high: `continue to lower the drumstick onto the plate on the right`
- `go to the pan on the stove` ended away from the stove: drive back to the start pose yourself
- `go to the other plate on the dining counter` went to the plate already holding a drumstick or stopped short: drive yourself to the empty plate you measured before
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the first chicken drumstick, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach for the first chicken drumstick", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach for the second chicken drumstick`, `reach toward the second chicken drumstick`, `reach for the first chicken drumstick`, `reach for the chicken drumstick on the right`, `reach toward the first chicken drumstick`
- grasp: `grasp the second chicken drumstick`, `grasp the chicken drumstick`, `grasp the first chicken drumstick`, `grasp the drumstick`, `grasp the right chicken drumstick`
- lift: `lift the chicken drumstick`, `lift the second chicken drumstick`, `lift the first chicken drumstick`, `lift the drumstick`, `lift the drumstick clear of the pan`
- carry: `carry the drumstick to the plate on the left`, `carry the drumstick to the plate on the right`, `carry the chicken drumstick to the plate on the left`, `carry the chicken drumstick to the plate on the right`, `carry the first chicken drumstick to the plate on the right`
- lower / release: `place the drumstick onto the plate on the right`, `place the drumstick onto the plate on the left`, `release the drumstick onto the plate on the left`, `place the chicken drumstick onto the plate on the right`, `release the chicken drumstick onto the plate`
- retract: `retract the arm from the plate`, `retract the arm`, `retract the arm from the plate on the right`, `retract the arm from the plate on the left`, `retract the arm with the chicken drumstick`
- navigate: `search for the pan on the stove`, `search for the plates on the dining counter`, `go to the plates on the dining counter`, `go to the pan on the stove`, `search for a plate on the dining counter`
