Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `go to the fish` | you | the fish is about straight ahead of the base, in easy reach (skip this step when it already is) |
| 2 | `reach to the fish` | System1 | the open hand is at the fish on the shelf, the fingers either side of it, not pushing it back |
| 3 | `grasp the fish` | System1 | the fingers are closed around the fish with a width near its size (`state().holding`, the wrist picture) |
| 4 | `lift the fish out of the cabinet` | System1 | the fish is off the shelf and out of the cabinet, still in the fingers |
| 5 | `carry the fish to the counter` | System1 | the fish is still held over a bare spot of the counter below - not over a tray, a board or another object |
| 6 | `lower the fish onto the counter` | System1 | the fish is down on the bare counter top, still in the fingers |
| 7 | `release the fish` | System1 | the fingers are open and the fish stayed on the counter |
| 8 | `retract the arm` | System1 | the hand is well away from the fish, nothing came with it; the task usually ends here |

If a step goes wrong:

- `reach to the fish` stopped partway: `continue to reach to the fish`
- `grasp the fish` missed, or closed on far less than its width: open the fingers, then `grasp the fish again`
- `lift the fish out of the cabinet` stopped partway: `continue to lift the fish out of the cabinet`
- `carry the fish to the counter` stopped partway: `continue to carry the fish to the counter`
- `lower the fish onto the counter` stopped partway: `continue to lower the fish onto the counter`
- the fish is over a tray or another object: carry it to a bare spot yourself, then give System1 the lower
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 2):

```json
{"thought": "<what the last step did>; next, reach to the fish, by System1: <why System1>", "judge": "subgoal_complete", "subgoal": "reach to the fish", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach up towards the cabinet`, `reach toward the lemon wedge`, `reach towards the ice cube in the cabinet`, `reach toward the mug in the cabinet`, `reach toward the bread in the cabinet`
- grasp: `grasp the boxed drink`, `grasp the lemon wedge`, `grasp the steak`, `grasp the ice cube`, `grasp the bread`
- pull: `pull the kebab skewer out of the cabinet`, `pull the cabinet door open`, `pull the can out of the cabinet`, `pull the apple out of the cabinet`, `pull the milk carton out of the cabinet`
- lift: `lift the egg`, `lift the steak out of the cabinet`, `lift the cake out of the cabinet`, `lift the peach out of the cabinet`, `lift the shaker off the shelf`
- carry: `carry the pear to the counter`, `carry the fish to the counter`, `carry the orange to the counter`, `carry the bread to the counter`, `carry the hotdog bun to the counter`
- lower / release: `release the cabinet door handle`, `lower the lemon to the counter`, `release the paprika`, `lower the water bottle onto the counter`, `lower the turmeric onto the counter`
- turn: `turn to the counter`
- retract: `retract the arm`, `retract the arm from the steak`, `retract the arm from the boxed drink`, `retract the arm from the counter`, `retract the arm from the sweet potato`
- navigate: `go to the counter`, `reposition the base to face the counter`, `search for the counter`
