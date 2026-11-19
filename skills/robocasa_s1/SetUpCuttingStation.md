Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `adjust the base to face the drawer` | System1 | it did what the words say |
| 2 | `reach to the drawer handle` | System1 | the open hand is just at the drawer handle, not touching or pushing it |
| 3 | `pull the drawer open` | System1 | the drawer is open wide |
| 4 | `reach to the knife in the drawer` | System1 | the open hand is just at the knife, not touching or pushing it |
| 5 | `grasp the knife` | System1 | the fingers are closed around the knife (`state().holding`, the wrist picture) |
| 6 | `lift the knife out of the drawer` | System1 | the knife is clear of what it stood on, still in the fingers |
| 7 | `go to the cutting board` | System1 | the cutting board is ahead of the base, in view of the cameras |
| 8 | `lower the knife to the cutting board` | System1 | the knife is down on the cutting board, still in the fingers |
| 9 | `release the knife` | System1 | the fingers are open and the knife stayed where it was set |
| 10 | `retract the arm` | System1 | the hand is clear of the fixture, nothing came with it |
| 11 | `go to the plate with the meat` | System1 | the plate is ahead of the base, in view of the cameras |
| 12 | `reach to the meat` | System1 | the open hand is just at the meat, not touching or pushing it |
| 13 | `grasp the meat` | System1 | the fingers are closed around the meat (`state().holding`, the wrist picture) |
| 14 | `lift the meat` | System1 | the meat is clear of what it stood on, still in the fingers |
| 15 | `go back to the cutting board` | System1 | the cutting board is ahead of the base, in view of the cameras |
| 16 | `lower the meat onto the cutting board` | System1 | the meat is down on the cutting board, still in the fingers |
| 17 | `release the meat` | System1 | the fingers are open and the meat stayed where it was set |
| 18 | `retract the arm` | System1 | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach to the drawer handle` stopped partway: `continue to reach to the drawer handle`
- `pull the drawer open` stopped partway: `continue to pull the drawer open`
- `grasp the knife` missed or slipped: open the fingers, then `grasp the knife again`
- `lift the knife out of the drawer` stopped partway: `continue to lift the knife out of the drawer`
- `go to the cutting board` stopped partway: `continue to go to the cutting board`
- `lower the knife to the cutting board` stopped partway: `continue to lower the knife to the cutting board`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, adjust the base to face the drawer, by System1: <why System1>", "judge": "task_begin", "subgoal": "adjust the base to face the drawer", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the drawer handle`, `reach to the meat on the plate`, `reach to the knife in the drawer`, `reach to the knife`, `reach to the fish on the plate`
- grasp: `grasp the knife`, `grasp the meat`, `grasp the fish`, `grasp the chicken drumstick`, `grasp the steak`
- pull: `pull the drawer open`, `pull the drawer wider`, `pull the drawer further open`, `pull the drawer wider open`, `pull the drawer fully open`
- push: `push the drawer closed`, `push the drawer closed with the base`
- lift: `lift the knife out of the drawer`, `lift the knife`, `lift the meat off the plate`, `lift the meat`, `lift the fish off the plate`
- carry: `carry the knife to the cutting board`, `carry the meat to the cutting board`, `carry the fish to the cutting board`, `carry the steak to the cutting board`, `carry the shrimp to the cutting board`
- lower / release: `release the knife on the cutting board`, `release the knife`, `lower the knife to the cutting board`, `release the meat on the cutting board`, `release the knife onto the cutting board`
- turn: `rotate to face the drawer`
- retract: `retract the arm`, `retract the arm from the cutting board`, `retract the arm from the drawer handle`, `retract the arm from the knife`, `retract the arm away from the cutting board`
- navigate: `go to the cutting board on the counter`, `search for the cutting board on the counter`, `reposition the base to face the drawer`, `go to the drawer`, `go back to the cutting board on the counter`
