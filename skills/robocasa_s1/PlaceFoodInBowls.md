Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the bowl on the left` | System1 | the open hand is just at the near rim of the left bowl on the shelf, not touching or pushing it |
| 2 | `grasp the bowl on the left` | System1 | the fingers pinch the bowl's rim, one inside and one outside (`state().holding`, the wrist picture) |
| 3 | `lift the bowl` | System1 | the bowl is up off the shelf, level, still in the fingers |
| 4 | `carry the bowl to the counter` | System1 | the bowl is still held, level, over bare counter with a gap to every food - not yet down: the next step puts it there |
| 5 | `lower the bowl onto the counter` | System1 | the bowl is down flat on the counter, still in the fingers |
| 6 | `release the bowl` | System1 | the fingers are open and the bowl stands flat by itself, not tilted on a food |
| 7 | `retract the arm from the bowl` | System1 | the hand is clear of the bowl, nothing came with it |
| 8 | `reach to the bowl on the right` | System1 | the open hand is just at the near rim of the right bowl on the shelf, not touching or pushing it |
| 9 | `grasp the bowl on the right` | System1 | the fingers pinch the bowl's rim, one inside and one outside (`state().holding`, the wrist picture) |
| 10 | `lift the bowl` | System1 | the bowl is up off the shelf, level, still in the fingers |
| 11 | `carry the bowl to the counter` | System1 | the bowl is still held, level, over bare counter apart from the first bowl and the foods - not yet down |
| 12 | `lower the bowl onto the counter` | System1 | the bowl is down flat on the counter, still in the fingers |
| 13 | `release the bowl` | System1 | the fingers are open and the bowl stands flat by itself |
| 14 | `retract the arm from the bowl` | System1 | the hand is clear of both bowls, nothing came with it |
| 15 | `reach to the corn` | System1 | the open hand is just above the corn, not touching or pushing it |
| 16 | `grasp the corn` | you | the fingers hold the corn lightly across its body (`gripper('light')`), the width near its size |
| 17 | `lift the corn` | you | the corn came up with the hand, the gap unchanged |
| 18 | `carry the corn to the bowl on the left` | System1, check closely | the corn is still held, over the middle of the left bowl - not yet down: the next step puts it there |
| 19 | `lower the corn into the bowl on the left` | System1 | the corn is low inside the left bowl, below its rim, still in the fingers |
| 20 | `release the corn` | System1 | the fingers are open and the corn lies inside the left bowl, not on its rim |
| 21 | `retract the arm from the bowl on the left` | System1 | the hand is clear of the bowl, nothing came with it |
| 22 | `reach to the cookie dough ball` | System1 | the open hand is just above the cookie dough ball, not touching or pushing it |
| 23 | `grasp the cookie dough ball` | you | the fingers hold the cookie dough ball lightly across its body (`gripper('light')`), the width near its size |
| 24 | `lift the cookie dough ball` | you | the cookie dough ball came up with the hand, the gap unchanged |
| 25 | `carry the cookie dough ball to the bowl on the right` | System1, check closely | the cookie dough ball is still held, over the middle of the right bowl - not yet down |
| 26 | `lower the cookie dough ball into the bowl on the right` | System1 | the cookie dough ball is low inside the right bowl, below its rim, still in the fingers |
| 27 | `release the cookie dough ball` | System1 | the fingers are open and the cookie dough ball lies inside the right bowl, not on its rim |
| 28 | `retract the arm` | System1 | the hand is well away from both bowls and both foods |

If a step goes wrong:

- `reach to the bowl on the left` stopped partway: `continue to reach to the bowl on the left`
- `grasp the bowl on the left` missed or slipped: open the fingers, then `grasp the bowl on the left again`
- `carry the bowl to the counter` stopped partway: `continue to carry the bowl to the counter`
- `lower the bowl onto the counter` stopped partway: `continue to lower the bowl onto the counter`
- `release the bowl` left the bowl tilted on a food or touching one: pinch its rim yourself and set it on bare counter a little away
- `reach to the corn` stopped partway: `continue to reach to the corn`
- `grasp the corn` stopped short above it or closed on a thin edge: open, rise a little, look at the wrist picture and come down where both fingers clear it; a bowl rim in the way: move the base so the food is straight ahead
- `carry the corn to the bowl on the left` let it fall: find it, grasp and lift it yourself again (light), then `carry the corn to the bowl on the left` once more or carry it yourself
- a food fell into the bowl you meant for the other one: leave it there and put the other food in the other bowl
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the bowl on the left, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the bowl on the left", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the bowl on the left`, `reach to the bowl on the right`, `reach for the bowl on the right`, `reach for the bowl on the left`, `reach to the left bowl`
- grasp: `grasp the bowl`, `grasp the bowl on the left`, `grasp the bowl on the right`, `grasp the right bowl`, `grasp the left bowl`
- pull: `pull the bowl out of the cabinet`
- lift: `lift the bowl`, `lift the pear`, `lift the white bowl`, `lift the red bowl`, `lift the cheese`
- carry: `carry the bowl to the counter`, `carry the right bowl to the counter`, `carry the left bowl to the counter`, `carry the bowl down to the counter`, `carry the bowl on the left to the counter`
- lower / release: `release the bowl on the counter`, `release the bowl`, `release the bowl onto the counter`, `release the right bowl on the counter`, `release the left bowl on the counter`
- retract: `retract the arm`, `retract the arm from the bowl`, `retract the arm from the left bowl`, `retract the arm from the right bowl`, `retract the arm from the bowl on the right`
- navigate: `go to the counter`, `search for the counter`, `go to the bowl in the cabinet`, `search for a red bowl in the cabinet`, `go to the red bowl in the cabinet`
