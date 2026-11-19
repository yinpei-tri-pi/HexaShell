Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `est_len` options: how long System1 took
for the step in its training, the three most probable lengths (control steps) with how often - pass
one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when
the thing is close.

| # | step | who | est_len options | check after it |
|---|---|---|---|---|
| 1 | `reach for the blender lid` | System1 | 50 (37%) · 75 (34%) · 100 (20%) | the open hand is just at the blender lid, not touching or pushing it |
| 2 | `grasp the blender lid` | System1 | 50 (86%) · 100 (9%) · 75 (2%) | the fingers are closed around the blender lid (`state().holding`, the wrist picture) |
| 3 | `lift the blender lid` | System1 | 50 (96%) · 75 (4%) | the blender lid is clear of what it stood on, still in the fingers |
| 4 | `carry the lid to the blender pitcher` | System1 | 50 (43%) · 75 (36%) · 100 (14%) | the lid is still held and near the blender pitcher - not yet in place: the next step puts it there |
| 5 | `lower the lid onto the blender pitcher` | System1 | 50 (57%) · 100 (23%) · 75 (17%) | the lid is down on the blender pitcher, still in the fingers |
| 6 | `release the lid` | System1 | 50 (93%) · 75 (7%) | the fingers are open and the lid stayed where it was set |
| 7 | `retract the arm` | System1 | 50 (82%) · 75 (12%) · 100 (4%) | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach for the blender lid` stopped partway: `continue to reach for the blender lid`
- `grasp the blender lid` missed or slipped: open the fingers, then `grasp the blender lid again`
- `lift the blender lid` stopped partway: `continue to lift the blender lid`
- `carry the lid to the blender pitcher` stopped partway: `continue to carry the lid to the blender pitcher`
- `lower the lid onto the blender pitcher` stopped partway: `continue to lower the lid onto the blender pitcher`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the blender lid, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach for the blender lid", "code": "print(robot.s1(est_len=50))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len options, most probable first):

- reach: `reach for the blender lid` (50/75/100), `reach to the blender lid` (75/50/100), `reach toward the blender lid` (50/75/100), `reach for the blender lid on the counter` (75/50/100), `reach for the right blender pitcher` (75/50/100)
- grasp: `grasp the blender lid` (50/100/75), `grasp the lid` (50/75/100), `grasp the blender lid handle` (50/75/125), `grasp the blender pitcher handle` (50/75), `grasp the blender handle` (50/75/100)
- push: `push the cabinet left door closed` (75/50/100)
- lift: `lift the blender lid` (50/75), `lift the lid` (50), `lift the blender lid off the counter` (50/75/100), `lift the blender pitcher` (50), `lift the lid off the right blender` (50/75/100)
- carry: `carry the lid to the blender pitcher` (50/75/100), `carry the blender lid to the blender pitcher` (75/50), `carry the lid to the top of the blender pitcher` (50/100/125), `carry the blender pitcher to the left` (50/75/100)
- lower / release: `release the blender lid` (50), `lower the lid onto the blender pitcher` (50/100/75), `release the lid` (50/75), `lower the blender lid onto the blender pitcher` (50/75/125), `lower the lid onto the pitcher` (50/75)
- press: `press the lid securely onto the pitcher` (50/75/100), `press the lid down to secure it` (50/75/100), `press the lid firmly onto the top of the blender pitcher` (50/75/100), `press the lid firmly onto the pitcher` (50/75/100), `press the lid down onto the blender pitcher` (50/75/100)
- retract: `retract the arm` (50/75/100), `retract the arm from the blender` (50/75/100), `retract the arm from the blender pitcher` (50), `retract the arm away from the blender pitcher` (50/75/100), `retract the arm from the cabinet door` (50/100/125)
- navigate: `reposition the base to the right` (50/75/100)
