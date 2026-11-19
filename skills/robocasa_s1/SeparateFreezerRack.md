System1 has not done this task as a whole; it knows each of its steps from other tasks.

Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `est_len` options: how long System1 took
for the step in its training, the three most probable lengths (control steps) with how often - pass
one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when
the thing is close.

| # | step | who | est_len options | check after it |
|---|---|---|---|---|
| 1 | `reach to the vegetable container` | you |  | the open hand is just at the vegetable container, not touching or pushing it |
| 2 | `grasp the vegetable container` | System1 | 50 (80%) · 75 (12%) · 100 (4%) | the fingers are closed around the vegetable container (`state().holding`, the wrist picture) |
| 3 | `lift the vegetable container` | System1 | 50 (53%) · 75 (23%) · 100 (11%) | the vegetable container is clear of what it stood on, still in the fingers |
| 4 | `search for the freezer` | System1 | 75 (28%) · 50 (23%) · 100 (21%) | the freezer is ahead of the base, in view of the cameras |
| 5 | `go to the freezer` | System1 | 50 (46%) · 75 (20%) · 100 (18%) | the freezer is ahead of the base, in view of the cameras |
| 6 | `carry the vegetable container to the highest rack of the freezer` | you |  | the vegetable container is still held and near the highest rack of the freezer - not yet in place: the next step puts it there |
| 7 | `lower the vegetable container onto the highest rack` | System1 | 50 (68%) · 75 (22%) · 100 (6%) | the vegetable container is down on the highest rack, still in the fingers |
| 8 | `release the vegetable container` | System1 | 50 (87%) · 75 (11%) · 100 (2%) | the fingers are open and the vegetable container stayed where it was set |
| 9 | `retract the arm from the freezer` | System1 | 50 (39%) · 75 (21%) · 100 (19%) | the hand is clear of the fixture, nothing came with it |
| 10 | `search for the counter` | System1 | 50 (40%) · 75 (25%) · 100 (14%) | the counter is ahead of the base, in view of the cameras |
| 11 | `go to the counter` | System1 | 50 (59%) · 75 (20%) · 100 (10%) | the counter is ahead of the base, in view of the cameras |
| 12 | `reach to the meat container` | you |  | the open hand is just at the meat container, not touching or pushing it |
| 13 | `grasp the meat container` | System1 | 50 (80%) · 75 (12%) · 100 (4%) | the fingers are closed around the meat container (`state().holding`, the wrist picture) |
| 14 | `lift the meat container` | System1 | 50 (53%) · 75 (23%) · 100 (11%) | the meat container is clear of what it stood on, still in the fingers |
| 15 | `search for the freezer` | System1 | 75 (28%) · 50 (23%) · 100 (21%) | the freezer is ahead of the base, in view of the cameras |
| 16 | `go back to the freezer` | System1 | 50 (43%) · 75 (25%) · 100 (18%) | the freezer is ahead of the base, in view of the cameras |
| 17 | `carry the meat container to the second highest rack of the freezer` | you |  | the meat container is still held and near the second highest rack of the freezer - not yet in place: the next step puts it there |
| 18 | `lower the meat container onto the second highest rack` | System1 | 50 (68%) · 75 (22%) · 100 (6%) | the meat container is down on the second highest rack, still in the fingers |
| 19 | `release the meat container` | System1 | 50 (87%) · 75 (11%) · 100 (2%) | the fingers are open and the meat container stayed where it was set |
| 20 | `retract the arm from the freezer` | System1 | 50 (39%) · 75 (21%) · 100 (19%) | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `grasp the vegetable container` missed or slipped: open the fingers, then `grasp the vegetable container again`
- `lift the vegetable container` stopped partway: `continue to lift the vegetable container`
- `search for the freezer` stopped partway: `continue to search for the freezer`
- `go to the freezer` stopped partway: `continue to go to the freezer`
- `lower the vegetable container onto the highest rack` stopped partway: `continue to lower the vegetable container onto the highest rack`
- `retract the arm from the freezer` stopped partway: finish it yourself (System1 seldom finishes it from there)
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 2):

```json
{"thought": "<what the last step did>; next, grasp the vegetable container, by System1: <why System1; how far it has to go>", "judge": "subgoal_complete", "subgoal": "grasp the vegetable container", "code": "print(robot.s1(est_len=50))\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets its est_len options, most probable first):

- reach: `reach to the freezer door handle` (75/100/125), `reach to the freezer door` (50/100/75), `reach for the freezer door handle` (75/100/50), `reach to the sponge on the counter` (250/200/300), `reach for the freezer door` (50/75/175)
- grasp: `grasp the freezer door handle` (50/75/150), `grasp the bowl on the counter` (50), `grasp the mug on the counter` (50/75/100), `grasp the can on the counter` (50/75/100), `grasp the steak in the freezer` (50/75/100)
- pull: `pull the freezer door open` (300/250/200), `pull the ice cube tray out of the freezer` (100/75/50), `pull the bell pepper out of the freezer` (125/50/75), `pull the corn out of the freezer` (50/75/100), `pull the fish out of the freezer` (50/175/100)
- push: `push the freezer door closed` (50/75/100), `push the freezer door the rest of the way open` (200/50/300), `push the freezer door wider open` (50/75), `push the freezer door fully closed` (50/75), `close the freezer door` (50/75)
- lift: `lift the bowl off the counter` (50/75/100), `lift the tupperware off the counter` (50/75/125), `lift the mug off the counter` (50/75/100), `lift the pitcher off the counter` (75/50/100), `lift the pot off the counter` (75/100/50)
- carry: `carry the bowl to the counter` (75/100/50), `carry the jam to the counter` (200/150/250), `carry the yogurt to the counter` (100/75/125), `carry the honey bottle to the counter next to the mug` (150/125/175), `carry the bowl to the counter next to the milk` (75/50/100)
- lower / release: `release the bowl on the counter` (50/75/100), `lower the bowl to the counter` (50/100/75), `release the jam on the counter` (50/75/100), `lower the cup to the counter next to the sink` (50/75/100), `lower the bowl to the counter next to the sink` (50/75/100)
- turn: `turn to the counter` (50), `turn back to the freezer` (75/100), `turn to the tupperware on the counter` (50), `turn to the bowl on the counter` (50/75/100), `turn back to the bowl on the counter` (50/75/100)
- press: `press against the freezer drawer` (50/75/100)
- retract: `retract the arm from the freezer` (50/75/100), `retract the arm from the counter` (50/75/100), `retract the arm from the freezer drawer` (50/75/100), `retract the arm from the plate on the counter` (50), `retract the arm from the bowl on the counter` (50/75)
- navigate: `go to the bowl on the counter` (50/75/100), `search for the bowl on the counter` (50/75/100), `go to the counter` (50/75/100), `go to the cutting board on the counter` (50/75/100), `go to the plate on the counter` (50/75/100)
