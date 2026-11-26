Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `go to the hotdog bun` | you | the base stands about halfway between the toaster oven and the plate, both in easy reach |
| 2 | `reach toward the hotdog bun` | System1 | the open hand is just at the hotdog bun, not touching or pushing it |
| 3 | `grasp the hotdog bun` | System1 | the fingers are closed around the hotdog bun (`state().holding`, the wrist picture) |
| 4 | `lift the hotdog bun` | System1 | the hotdog bun is clear of the plate, still in the fingers |
| 5 | `carry the hotdog bun to the rack of the toaster oven` | System1 | the hotdog bun is held over the pulled-out rack the task names, inside the oven's front - not over the door, not yet down |
| 6 | `lower the hotdog bun onto the rack of the toaster oven` | System1 | the hotdog bun is down on the rack's bars, still in the fingers |
| 7 | `release the hotdog bun` | System1 | the fingers are open and the hotdog bun lies on the rack |
| 8 | `retract the arm from the toaster oven` | System1 | the hand is well away from the toaster oven, nothing came with it; the task usually ends here |

If a step goes wrong:

- `reach toward the hotdog bun` stopped partway: `continue to reach toward the hotdog bun`
- `grasp the hotdog bun` missed or slipped: open the fingers, then `grasp the hotdog bun again`
- `lift the hotdog bun` stopped partway: `continue to lift the hotdog bun`
- `carry the hotdog bun to the rack of the toaster oven` stopped partway: `continue to carry the hotdog bun to the rack of the toaster oven`
- `lower the hotdog bun onto the rack of the toaster oven` stopped partway: `continue to lower the hotdog bun onto the rack of the toaster oven`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 2):

```json
{"thought": "<what the last step did>; next, reach toward the hotdog bun, by System1: <why System1>", "judge": "subgoal_complete", "subgoal": "reach toward the hotdog bun", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach for the bread`, `reach for the baguette`, `reach toward the bread`, `reach toward the hotdog bun`, `reach for the hotdog bun`
- grasp: `grasp the bread`, `grasp the baguette`, `grasp the hotdog bun`, `close the gripper on the baguette`
- lift: `lift the bread`, `lift the baguette`, `lift the bread off the plate`
- carry: `carry the bread to the bottom rack of the toaster oven`, `carry the bread to the rack of the toaster oven`, `carry the baguette to the rack of the toaster oven`, `carry the bread to the toaster oven rack`, `carry the hotdog bun to the rack of the toaster oven`
- lower / release: `lower the bread onto the bottom rack of the toaster oven`, `lower the bread onto the rack of the toaster oven`, `lower the hotdog bun onto the rack of the toaster oven`, `release the bread on the bottom rack of the toaster oven`, `lower the bread onto the toaster oven rack`
- retract: `retract the arm from the toaster oven`, `retract the arm`
