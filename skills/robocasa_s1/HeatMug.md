Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the mug` | you | the open hand is at the mug's body, fingers either side of it - not at a neighbouring thing |
| 2 | `grasp the mug` | System1 | the fingers are closed on the mug's body or its handle (`state().holding`, the wrist picture), not pinching the rim's edge |
| 3 | `lift the mug` | System1 | the mug is clear of the counter, upright, still in the fingers |
| 4 | `go to the microwave` | System1 | the base stands square before the open microwave, right of its open door, the mug still held upright |
| 5 | `carry the mug into the microwave` | System1, check closely | the mug is inside the opening over the turntable, past the front, still held - not rolled sideways under the lip |
| 6 | `lower the mug inside the microwave` | System1 | the mug stands on the turntable, still in the fingers |
| 7 | `release the mug inside the microwave` | System1 | the fingers are open and the mug stands upright, wholly behind the front |
| 8 | `retract the arm from the microwave` | System1 | the hand is out of the microwave, the mug stayed inside, the door was not touched |
| 9 | `reach to the microwave door` | System1, check closely | the hand is outside the open door near its free edge, ready to push it toward the opening |
| 10 | `push the microwave door closed` | System1, often needs one `continue to` | the microwave door is fully shut, no gap |

If a step goes wrong:

- the microwave is not in the pictures: `search for the microwave`, then `go to the microwave`
- `grasp the mug` missed or slipped: open the fingers, then `grasp the mug again`
- `lift the mug` stopped partway: `continue to lift the mug`
- `go to the microwave` stopped partway: `continue to go to the microwave`; base at a slant or in front of the open door: reposition it yourself
- `carry the mug into the microwave` stopped partway: `continue to carry the mug into the microwave`; mug rolled sideways, or the hand blocked at the lip or the door: carry it in yourself
- `reach to the microwave door` ended inside the door or at its hinge: do it yourself, from outside round its free edge
- `push the microwave door closed` left a gap: `continue to push the microwave door closed`, then finish it yourself
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 2):

```json
{"thought": "<what the last step did>; next, grasp the mug, by System1: <why System1>", "judge": "subgoal_complete", "subgoal": "grasp the mug", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the microwave door handle`, `reach for the mug`, `reach to the mug`, `reach for the microwave door handle`, `reach to the microwave door`
- grasp: `grasp the mug`, `grasp the red mug`, `grasp the green mug`
- push: `push the microwave door closed`, `push the microwave door the rest of the way open`, `press the door firmly closed`, `press the microwave door firmly closed`, `press the door to ensure it is fully closed`
- lift: `lift the mug`, `lift the red mug`, `lift the mug off the counter`, `lift the mug to carry it to the microwave`, `lift the green mug`
- carry: `carry the mug into the microwave`, `carry the mug inside the microwave`, `carry the red mug into the microwave`, `carry the mug into the open microwave`, `carry the mug inside the open microwave`
- lower / release: `release the mug inside the microwave`, `release the mug`, `release the red mug inside the microwave`, `lower the mug inside the microwave`, `release the mug onto the microwave plate`
- retract: `retract the arm from the microwave`, `retract the arm from the open microwave`, `retract the arm from the microwave door`, `retract the arm from the over-the-range microwave`
- navigate: `go to the microwave`, `search for the microwave`, `reposition the base to face the microwave`, `go to the open microwave`, `go to the microwave above the stove`
