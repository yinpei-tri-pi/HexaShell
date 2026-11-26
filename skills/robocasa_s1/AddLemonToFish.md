Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `search for the plate with fish on the dining counter` | you | before the doors, hand empty: you turned the base and have the plate's position and the way there from your own measurements |
| 2 | `reposition the base to the fridge` | you | the base is back where it started, square to the shut fridge |
| 3 | `reach to the left fridge door handle` | System1 | the open hand is just at the left fridge door handle, not touching or pushing it |
| 4 | `grasp the left fridge door handle` | System1 | the fingers are closed around the left fridge door handle (`state().holding`, the wrist picture) |
| 5 | `pull the left fridge door open` | System1 | the left fridge door is open wide and the hand has let go of it |
| 6 | `reach to the right fridge door handle` | System1 | the open hand is just at the right fridge door handle, not touching or pushing it |
| 7 | `grasp the right fridge door handle` | System1 | the fingers are closed around the right fridge door handle (`state().holding`, the wrist picture) |
| 8 | `pull the right fridge door open` | System1 | the right fridge door is open wide and the hand has let go of it; the wedge's shelf is in clear view |
| 9 | `move the base forward` | System1 | the base is square to the shelf, close enough that the wedge is in easy reach, not touching either door |
| 10 | `reach to the lemon wedge` | System1 | the open hand is just at the lemon wedge, the wedge's body between the fingers, not pushed back |
| 11 | `grasp the lemon wedge` | System1, check closely | the fingers hold the wedge's body: the Grip width about the wedge's thickness and the wrist picture shows the wedge between the pads, not only a sliver of its tip |
| 12 | `lift the lemon wedge` | System1 | the wedge is up off the shelf and the hand drawn back out of the fridge, still in the fingers, the gap as at the grasp |
| 13 | `back the base up` | System1 | the base is back clear of both door edges, nothing hit, the wedge still held |
| 14 | `go to the plate with fish on the dining counter` | System1 once, then you | the base stands at the dining counter with the plate in easy reach ahead, the wedge still held and its gap not shrinking |
| 15 | `carry the lemon wedge to the plate with fish` | System1 | the wedge is still held, over bare plate beside the fish - not over the fish or the rim, not yet lowered |
| 16 | `lower the lemon wedge onto the plate with fish` | System1 | the wedge is just above or on the bare plate beside the fish, still in the fingers |
| 17 | `release the lemon wedge onto the plate with fish` | System1 | the fingers are open and the wedge lies on the plate itself beside the fish |
| 18 | `retract the arm from the plate` | System1 | the hand is up and well away from the plate, nothing came with it; the episode should end here |

If a step goes wrong:

- `search for the plate with fish on the dining counter` turn BLOCKED: back the base a little or turn the other way and look again; nothing is held, so a bump costs only steps
- `reach to the left fridge door handle` stopped partway: `continue to reach to the left fridge door handle`
- `grasp the left fridge door handle` missed or slipped: open the fingers, then `grasp the left fridge door handle again`
- `pull the left fridge door open` left the door half open: `continue to pull the left fridge door open`
- `move the base forward` stopped short or at a slant: drive in yourself, square to the shelf, as its own turn `move the base forward`
- `grasp the lemon wedge` closed on the tip only or closed fully: open the fingers there (it drops back on the shelf), then `grasp the lemon wedge again`; a second miss: grasp it yourself (notes)
- `lift the lemon wedge` came out empty: look where the wedge went; on the shelf, grasp it yourself; on the floor it is lost
- `back the base up` BLOCKED: stop there, turn only toward the free side, look after the turn
- `go to the plate with fish on the dining counter` stopped short or at the wrong side: drive the rest yourself, the hand held over the counter top where you can (notes); no retry with System1
- the wedge's gap narrowed, or a drive was refused as slipping: lower it onto the nearest counter, open, regrasp it yourself from above (notes), then `lift the lemon wedge`
- `carry the lemon wedge to the plate with fish` stopped partway or over the fish: `continue to carry the lemon wedge to the plate with fish`
- `lower the lemon wedge onto the plate with fish` stopped high: `continue to lower the lemon wedge onto the plate with fish`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 3):

```json
{"thought": "next, reach to the left fridge door handle, by System1: <why System1>", "judge": "subgoal_complete", "subgoal": "reach to the left fridge door handle", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the lemon wedge`, `reach to the left fridge door handle`, `reach to the right fridge door handle`, `reach for the lemon wedge`, `reach to the fridge door handle`
- grasp: `grasp the lemon wedge`, `grasp the left fridge door handle`, `grasp the right fridge door handle`, `grasp the fridge door handle`
- pull: `pull the right fridge door open`, `pull the left fridge door open`, `pull the fridge door open`, `pull the lemon wedge out of the fridge`
- push: `push the right fridge door the rest of the way open`, `push the fridge door the rest of the way open`, `push the left fridge door the rest of the way open`
- lift: `lift the lemon wedge`, `lift the lemon wedge out of the fridge`
- carry: `carry the lemon wedge to the plate with fish`, `carry the lemon wedge to the plate with fish on the dining counter`, `carry the lemon wedge to the plate`, `carry the lemon wedge over the plate with fish`
- lower / release: `place the lemon wedge onto the plate with fish`, `release the lemon wedge onto the plate with fish`, `release the lemon wedge onto the plate`, `place the lemon wedge onto the plate`, `place the lemon wedge on the plate with fish`
- retract: `retract the arm`, `retract the arm from the plate`, `retract the arm with the lemon wedge`, `back the base up`, `back the base up slightly`
- navigate: `go to the plate with fish on the dining counter`, `search for the plate with fish on the dining counter`, `move the base forward`, `move the base forward to the fridge`, `search for a plate with fish on the dining counter`
