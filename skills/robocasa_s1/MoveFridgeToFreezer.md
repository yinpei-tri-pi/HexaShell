Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the steak` | System1 | the open hand is just at the meat the task names, on the fridge shelf, not touching or pushing it |
| 2 | `grasp the steak` | System1 | the fingers are closed around the meat (`state().holding`, the wrist picture) |
| 3 | `lift the steak` | System1 | the meat is clear of the fridge shelf, still in the fingers, nothing else knocked over |
| 4 | `carry the steak to the freezer shelf` | System1, check closely | the meat is still held, on the FREEZER side of the divider, in front of a freezer shelf - not back over the fridge shelf |
| 5 | `lower the steak onto the freezer shelf` | System1 | the meat is down on the freezer shelf, well in past its front edge, still in the fingers |
| 6 | `release the steak` | System1 | the fingers are open and the meat lies on the freezer shelf |
| 7 | `retract the arm from the freezer` | System1 | the hand is out of the freezer, nothing came with it |
| 8 | `back the base up` | System1 | the base stands back, clear of both open doors' free edges |
| 9 | `reposition the base to reach the fridge door` | you | the base is in front of the open fridge door's side, the arm in, nothing touched |
| 10 | `reach to the fridge door handle` | System1 | the closed hand is on the OUTER face of the fridge door near its free edge, not inside the door |
| 11 | `push the fridge door closed` | System1, often needs one `continue to` | the fridge door is fully shut, its face flush with the frame |
| 12 | `retract the arm from the fridge door` | System1 | the hand is off the door and the door stays shut |
| 13 | `reposition the base to prepare to close the freezer door` | you | the base is in front of the open freezer door's side, the arm in |
| 14 | `reach to the freezer door handle` | System1 | the closed hand is on the OUTER face of the freezer door near its free edge, not inside the door |
| 15 | `push the freezer door closed` | System1, often needs one `continue to` | the freezer door is fully shut, its face flush with the frame, and the fridge door still shut |

If a step goes wrong:

- `reach to the steak` stopped partway: `continue to reach to the steak`
- `grasp the steak` missed or slipped: open the fingers, then `grasp the steak again`
- `carry the steak to the freezer shelf` went back toward the fridge shelf: carry it yourself around the divider's front, then give System1 the lowering
- `lower the steak onto the freezer shelf` left it at the shelf's front edge: `continue to lower the steak further inside the freezer shelf`
- `reach to the fridge door handle` stopped short or went to the other door: drive the base in front of that door yourself, then reach again
- `reach to ...` or a grasp closed the fingers on the door's bar: open them and back the hand out; push the door's face, never pull or push it by the bar
- `push the fridge door closed` / `push the freezer door closed` left a gap: finish it yourself with the closed hand on the face (a short slow push in), no retry with System1
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the steak, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the steak", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the fridge door handle`, `reach to the freezer door handle`, `reach to the freezer door`, `reach to the chicken drumstick`, `reach to the fish`
- grasp: `grasp the fish`, `grasp the chicken drumstick`, `grasp the steak`
- pull: `pull the fish out of the fridge to carry it to the freezer`, `pull the freezer door closed`
- push: `push the fridge door closed`, `push the freezer door closed`, `push the right fridge door closed`, `push the left freezer door closed`, `push the right door closed`
- lift: `lift the chicken drumstick`, `lift the fish`, `lift the fish out of the fridge`, `lift the steak out of the fridge`
- carry: `carry the chicken drumstick to the freezer`, `carry the fish to the freezer`, `carry the steak to the freezer`, `carry the fish to a shelf in the freezer`, `carry the steak to a shelf in the freezer`
- lower / release: `release the chicken drumstick in the freezer`, `release the fish`, `release the steak on the freezer shelf`, `release the fish on the freezer shelf`, `release the chicken drumstick`
- retract: `retract the arm from the freezer`, `back the base up`, `retract the arm from the fridge door`, `retract the arm from the freezer door`, `back the base up slightly`
- navigate: `back up the base`, `reposition the base to prepare to close the freezer door`, `reposition the base`, `reposition the base to reach the fridge door`, `back up the base to prepare to close the fridge door`
