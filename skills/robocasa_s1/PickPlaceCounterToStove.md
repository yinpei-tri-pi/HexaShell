Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `est_len` options: how long System1 took
for the step in its training, the three most probable lengths (control steps) with how often - pass
one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when
the thing is close.

| # | step | who | est_len options | check after it |
|---|---|---|---|---|
| 1 | `reach for the mushroom on the plate` | System1 | 75 (19%) · 50 (18%) · 100 (18%) | the open hand is just at the mushroom, not touching or pushing it |
| 2 | `grasp the mushroom` | System1 | 50 (88%) · 75 (7%) · 100 (3%) | the fingers are closed around the mushroom (`state().holding`, the wrist picture) |
| 3 | `lift the mushroom` | System1 | 50 (65%) · 75 (26%) · 100 (8%) | the mushroom is clear of what it stood on, still in the fingers |
| 4 | `carry the mushroom to the pan` | System1 | 50 (43%) · 75 (43%) · 100 (14%) | the mushroom is still held and near the pan - not yet in place: the next step puts it there |
| 5 | `lower the mushroom into the pan` | System1 | 50 (68%) · 75 (22%) · 100 (6%) | the mushroom is down inside the pan, still in the fingers |
| 6 | `release the mushroom` | System1 | 50 (87%) · 75 (11%) · 100 (2%) | the fingers are open and the mushroom stayed where it was set |
| 7 | `retract the arm from the pan` | System1 | 50 (66%) · 75 (19%) · 100 (9%) | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach for the mushroom on the plate` stopped partway: `continue to reach for the mushroom on the plate`
- `grasp the mushroom` missed or slipped: open the fingers, then `grasp the mushroom again`
- `lift the mushroom` stopped partway: `continue to lift the mushroom`
- `carry the mushroom to the pan` stopped partway: `continue to carry the mushroom to the pan`
- `lower the mushroom into the pan` stopped partway: `continue to lower the mushroom into the pan`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the mushroom on the plate, by System1: <why System1; how far it has to go>", "judge": "task_begin", "subgoal": "reach for the mushroom on the plate", "code": "print(robot.s1(est_len=75))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len options, most probable first):

- reach: `reach toward the corn` (50/100/75), `reach for the fish` (75/50/100), `reach toward the squash` (50/75/250), `reach for the carrot` (50/75/100), `reach towards the eggplant` (50/75/100)
- grasp: `grasp the broccoli` (50/75/100), `grasp the hotdog bun` (50/100/75), `grasp the squash` (50/75/100), `grasp the kebab skewer` (50/100/75), `grasp the carrot` (50/75/100)
- lift: `lift the garlic off the plate` (50/75/100), `lift the fish off the plate` (50/75/100), `lift the mango` (50/75), `lift the kebab skewer` (50/100/75), `lift the cheese` (50/75/100)
- carry: `carry the squash to the pan` (50/75/125), `carry the broccoli to the pan on the left` (50/75/100), `carry the garlic to the pan` (75/100/50), `carry the mushroom to the pan` (50/75/100), `carry the fish to the pan on the left` (50/200/75)
- lower / release: `release the onion into the pan` (50/100), `lower the onion into the pan` (50/75), `lower the bell pepper into the pan` (50/75/100), `lower the chicken drumstick into the pan` (50/75/100), `lower the hotdog bun into the pan` (50/75/100)
- retract: `retract the arm` (50/75/100), `retract the arm from the pan` (50/75/100), `retract the arm from the pan on the stove` (50/75/100), `retract the arm from the pan on the left` (75/50)
- navigate: `search for the mango on the plate` (50/75/100)
