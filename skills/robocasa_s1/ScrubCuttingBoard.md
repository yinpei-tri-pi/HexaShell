Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. est_len: three choices for
`robot.s1(est_len=...)` (see section 7).

| # | step | who | est_len choices | check after it |
|---|---|---|---|---|
| 1 | `reach for the sponge` | you |  | the open hand is just at the sponge, not touching or pushing it |
| 2 | `grasp the sponge` | System1 | 50 / 75 / 100 | the fingers are closed around the sponge (`state().holding`, the wrist picture) |
| 3 | `carry the sponge to the cutting board` | System1 | 50 / 75 / 100 | the sponge is still held and near the cutting board - not yet in place: the next step puts it there |
| 4 | `scrub the cutting board` | System1 | 100 / 125 / 150 | it did what the words say |
| 5 | `move the sponge on the counter` | System1 | 50 / 75 / 100 | the open hand is just at the sponge, not touching or pushing it |
| 6 | `release the sponge on the counter` | System1 | 50 | the fingers are open and the sponge stayed where it was set |
| 7 | `retract the arm` | System1 | 50 / 75 / 100 | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `grasp the sponge` missed or slipped: open the fingers, then `grasp the sponge again`
- `carry the sponge to the cutting board` stopped partway: `continue to carry the sponge to the cutting board`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 2):

```json
{"thought": "<what the last step did>; next, grasp the sponge, by System1: <why System1; how far it has to go>", "judge": "subgoal_complete", "subgoal": "grasp the sponge", "code": "print(robot.s1(est_len=50))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len choices):

- reach: `reach for the sponge` (50 / 125 / 150), `reach toward the sponge` (50 / 100 / 125), `reach to the sponge` (50 / 100 / 200), `move the sponge to the cutting board` (50), `reach for the sponge on the counter` (125 / 150 / 200)
- grasp: `grasp the sponge` (50 / 75 / 100), `close the gripper on the sponge` (50 / 75 / 100)
- lift: `lift the sponge` (50 / 75 / 125), `lift the sponge off the cutting board` (50 / 75 / 100)
- carry: `carry the sponge to the cutting board` (50 / 75 / 100), `carry the sponge to the counter` (50 / 125 / 175), `carry the sponge to the coffee machine lid` (50 / 75 / 100), `carry the sponge away from the cutting board` (50 / 75 / 100), `carry the sponge to the left cutting board` (50 / 75 / 100)
- lower / release: `release the sponge` (50 / 75), `lower the sponge to the cutting board` (50 / 75 / 125), `release the sponge on the cutting board` (50 / 75 / 100), `release the sponge on the counter` (50), `lower the sponge onto the cutting board` (50)
- press: `press the sponge against the cutting board` (50 / 75)
- retract: `retract the arm` (50 / 75 / 100), `retract the arm from the sponge` (50 / 75 / 125), `retract the arm from the cutting board` (50 / 75 / 100), `retract the arm away from the cutting board` (50 / 75), `retract the arm from the sponge on the counter` (50 / 75 / 100)
- navigate: `go to the cutting board on the counter` (50 / 75 / 100), `go to the cutting board` (50 / 75 / 150), `reposition the base` (50 / 75 / 100), `reposition the base to face the cutting board` (75 / 100 / 150), `search for the cutting board on the counter` (50 / 75 / 100)
