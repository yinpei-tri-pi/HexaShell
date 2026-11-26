Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the fish in the fridge` | System1 | the open hand is just at the meat the task names, not the other food in the fridge |
| 2 | `grasp the fish` | System1, check closely | the fingers are closed across the body of the fish, the hold about as wide as the meat (a much narrower hold is a pinch on its edge) |
| 3 | `lift the fish out of the fridge` | System1 | the fish is off the shelf and out of the fridge, still in the fingers, the hold about as wide as when it closed (`state()` shows both) |
| 4 | `go to the digital scale on the counter` | you | the base stands square to the scale's counter, the platform straight ahead within reach; no drive was blocked on the way and the hold did not narrow |
| 5 | `carry the fish to the digital scale` | System1, often needs one `continue to` | the fish is still held, right over the scale's platform - not yet down: the next step puts it there |
| 6 | `lower the fish onto the digital scale` | System1 | the fish is down on the platform, still in the fingers |
| 7 | `release the fish onto the digital scale` | System1 | the fingers are open and the fish lies on the platform, near its middle |
| 8 | `retract the arm from the digital scale` | System1 | the hand is well back from the scale and the fish stayed on it |
| 9 | `wait for the scale reading` | you | `robot.wait(...)` ran with the hand kept back; the fish is still on the platform |
| 10 | `reach to the fish on the digital scale` | System1, often needs one `continue to` | the open hand is just at the fish on the scale, not touching or pushing it |
| 11 | `grasp the fish on the digital scale` | System1, check closely | the fingers are closed across the body of the fish, the hold about as wide as the meat |
| 12 | `lift the fish off the digital scale` | System1 | the fish is clear of the scale, still in the fingers, the hand tucked in, the hold about as wide as when it closed |
| 13 | `search for the plate on the dining counter` | you | the plate (at the counter's edge in front of a stool) is in view and measured |
| 14 | `go to the plate on the dining counter` | you | the base faces the dining counter from the stools' side, the plate within reach ahead; every turn was in open floor, no drive blocked, the fish still held |
| 15 | `carry the fish to the plate on the dining counter` | you | your own move has the fish over the middle of the plate, still held - not yet down: the next step puts it there |
| 16 | `lower the fish onto the plate` | you | the fish touches the plate inside its rim, still in the fingers |
| 17 | `release the fish onto the plate` | you | your `robot.gripper('open')` ran; the fish lies on the plate, inside its rim |
| 18 | `retract the arm from the plate` | System1 | the hand is well away from the fish, nothing came with it |

If a step goes wrong:

- `reach to the fish in the fridge` stopped partway: `continue to reach to the fish in the fridge`
- `grasp the fish` missed or slipped: open the fingers, then `grasp the fish again`
- a grasp or lift left a hold much narrower than the meat, or narrower than when it closed: set the fish back down where it is and grasp it yourself across its body (the notes say how); after your own grasp, lift it yourself or with `lift the fish`, not with a pull step
- `lift the fish out of the fridge` stopped partway: `continue to lift the fish out of the fridge`
- `carry the fish to the digital scale` stopped short of the platform: `continue to carry the fish to the digital scale`
- `lower the fish onto the digital scale` stopped partway: `continue to lower the fish onto the digital scale`
- `reach to the fish on the digital scale` stopped above or in front of it: `continue to reach to the fish on the digital scale`
- the hold narrowed on a drive, or a drive was blocked: stop; set the fish down on the nearest counter and grasp it again across its body, not a re-grip in the air
- do not give System1 the carry to the plate: it opened the fingers above the plate; move the fish over the plate, lower it and open the fingers yourself
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the fish in the fridge, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the fish in the fridge", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the chicken drumstick`, `reach to the steak in the fridge`, `reach to the fish on the digital scale`, `reach to the steak on the digital scale`, `reach to the fish`
- grasp: `grasp the fish`, `grasp the steak`, `grasp the chicken drumstick`, `grasp the drumstick`, `grasp the fish on the digital scale`
- pull: `pull the steak out of the fridge`, `pull the chicken drumstick out of the fridge`
- lift: `lift the steak off the digital scale`, `lift the fish off the scale`, `lift the fish out of the fridge`, `lift the fish off the digital scale`, `lift the chicken drumstick off the digital scale`
- carry: `carry the steak to the digital scale`, `carry the fish to the digital scale`, `carry the chicken drumstick to the digital scale`, `carry the chicken drumstick to the plate`, `carry the steak to the plate`
- lower / release: `release the steak onto the digital scale`, `release the fish onto the plate`, `release the chicken drumstick onto the plate`, `release the steak onto the plate`, `release the fish onto the digital scale`
- turn: `turn to face the digital scale`
- retract: `retract the arm from the plate`, `retract the arm from the digital scale`, `retract the arm`, `retract the arm from the scale`, `retract the arm with the fish`
- navigate: `go to the plate on the dining counter`, `go to the digital scale on the counter`, `search for the plate on the dining counter`, `search for the digital scale on the counter`, `search for a plate on the dining counter`
