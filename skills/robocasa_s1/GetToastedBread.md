Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the toaster lever` | System1 once, then you | the hand is at the toaster lever, the one the task names - not a neighbouring one |
| 2 | `push the toaster lever down` | System1 once, then you | the one the task names changed: the pointer turned, the light or display changed, or water runs |
| 3 | `retract the arm from the toaster lever` | System1 | the hand is clear of the fixture, nothing came with it |
| 4 | `move over the toaster` | System1 | the open hand is just at the toaster, not touching or pushing it |
| 5 | `wait for the bread` | you | what you wait for happened (look between `robot.wait(n)` calls of 50-100 steps) |
| 6 | `reach to the bread` | System1 | the open hand is just at the bread, not touching or pushing it |
| 7 | `grasp the bread` | System1 | the fingers are closed around the bread (`state().holding`, the wrist picture) |
| 8 | `lift the bread` | System1 | the bread is clear of what it stood on, still in the fingers |
| 9 | `search for the plate on the dining counter` | System1, often needs one `continue to` | the plate is ahead of the base, in view of the cameras |
| 10 | `go to the plate on the dining counter` | System1, often needs one `continue to` | the plate is ahead of the base, in view of the cameras |
| 11 | `carry the bread to the plate` | System1 | the bread is still held and near the plate - not yet in place: the next step puts it there |
| 12 | `lower the bread onto the plate` | you | the bread is down on the plate, still in the fingers |
| 13 | `release the bread` | System1 | the fingers are open and the bread stayed where it was set |
| 14 | `retract the arm` | System1 | the hand is clear of the fixture, nothing came with it |

If a step goes wrong:

- `reach to the toaster lever` went to the wrong one or did not take: do it yourself, no retry with System1
- `push the toaster lever down` went to the wrong one or did not take: do it yourself, no retry with System1
- `reach to the bread` stopped partway: `continue to reach to the bread`
- `grasp the bread` missed or slipped: open the fingers, then `grasp the bread again`
- `lift the bread` stopped partway: `continue to lift the bread`
- `search for the plate on the dining counter` stopped partway: `continue to search for the plate on the dining counter`
- `go to the plate on the dining counter` stopped partway: `continue to go to the plate on the dining counter`
- `carry the bread to the plate` stopped partway: `continue to carry the bread to the plate`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the toaster lever, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the toaster lever", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the toaster lever`, `reach to the sandwich bread`, `reach for the toaster lever`, `reach for the sandwich bread`, `reach to the toaster slot`
- grasp: `grasp the sandwich bread`, `grasp the bread`, `grasp the toasted bread`
- pull: `pull the sandwich bread out of the toaster`
- push: `push the toaster lever down`, `push the lever down`, `push the toaster lever`
- lift: `lift the sandwich bread`, `lift the sandwich bread out of the toaster`, `lift the bread out of the toaster`, `lift the bread`
- carry: `carry the sandwich bread to the plate`, `carry the sandwich bread to the plate on the dining counter`, `carry the bread to the plate`, `carry the bread to the plate on the dining counter`, `carry the bread over the plate`
- lower / release: `release the sandwich bread onto the plate`, `release the bread onto the plate`, `release the sandwich bread onto the plate on the dining counter`, `place the sandwich bread on the plate`, `release the sandwich bread`
- press: `press the toaster lever down`, `press the toaster lever`
- retract: `retract the arm`, `retract the arm from the plate`, `retract the arm from the toaster`, `retract the arm from the toaster lever`, `retract the arm from the lever`
- navigate: `go to the plate on the dining counter`, `search for the plate on the dining counter`, `search for a plate on the dining counter`
