Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach for the sponge` | you | the open hand is just at the sponge, not touching or pushing it |
| 2 | `grasp the sponge` | System1 | the fingers are closed around the sponge (`state().holding`, the wrist picture) |
| 3 | `carry the sponge to the cutting board` | System1 | the sponge is still held and near the cutting board - not yet in place: the next step puts it there |
| 4 | `scrub the cutting board` | System1 | it did what the words say |
| 5 | `move the sponge on the counter` | System1 | the open hand is just at the sponge, not touching or pushing it |
| 6 | `release the sponge on the counter` | System1 | the fingers are open and the sponge stayed where it was set |
| 7 | `retract the arm` | System1 | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `grasp the sponge` missed or slipped: open the fingers, then `grasp the sponge again`
- `carry the sponge to the cutting board` stopped partway: `continue to carry the sponge to the cutting board`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 2):

```json
{"thought": "<what the last step did>; next, grasp the sponge, by System1: <why System1>", "judge": "subgoal_complete", "subgoal": "grasp the sponge", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach for the sponge`, `reach toward the sponge`, `reach to the sponge`, `move the sponge to the cutting board`, `reach for the sponge on the counter`
- grasp: `grasp the sponge`, `close the gripper on the sponge`
- lift: `lift the sponge`, `lift the sponge off the cutting board`
- carry: `carry the sponge to the cutting board`, `carry the sponge to the counter`, `carry the sponge to the coffee machine lid`, `carry the sponge away from the cutting board`, `carry the sponge to the left cutting board`
- lower / release: `release the sponge`, `lower the sponge to the cutting board`, `release the sponge on the cutting board`, `release the sponge on the counter`, `lower the sponge onto the cutting board`
- press: `press the sponge against the cutting board`
- retract: `retract the arm`, `retract the arm from the sponge`, `retract the arm from the cutting board`, `retract the arm away from the cutting board`, `retract the arm from the sponge on the counter`
- navigate: `go to the cutting board on the counter`, `go to the cutting board`, `reposition the base`, `reposition the base to face the cutting board`, `search for the cutting board on the counter`
