System1 has not done this task as a whole; it knows each of its steps from other tasks.

Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls, naming the step with `subgoal=`.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the kebab skewer` | System1 | the open hand is just at the kebab skewer, not touching or pushing it |
| 2 | `grasp the kebab skewer` | System1 | the fingers are closed around the kebab skewer (`state().holding`, the wrist picture) |
| 3 | `lift the kebab skewer` | System1 | the kebab skewer is clear of what it stood on, still in the fingers |
| 4 | `carry the kebab skewer to the toaster oven` | System1 | the kebab skewer is still held and near the toaster oven - not yet in place: the next step puts it there |
| 5 | `lower the kebab skewer into the toaster oven` | System1 | the kebab skewer is down inside the toaster oven, still in the fingers |
| 6 | `release the kebab skewer` | System1 | the fingers are open and the kebab skewer stayed where it was set |
| 7 | `reach to the baguette bread` | System1 | the open hand is just at the baguette bread, not touching or pushing it |
| 8 | `grasp the baguette bread` | System1 | the fingers are closed around the baguette bread (`state().holding`, the wrist picture) |
| 9 | `lift the baguette bread` | System1 | the baguette bread is clear of what it stood on, still in the fingers |
| 10 | `carry the baguette bread to the toaster oven` | System1 | the baguette bread is still held and near the toaster oven - not yet in place: the next step puts it there |
| 11 | `lower the baguette bread into the toaster oven` | System1 | the baguette bread is down inside the toaster oven, still in the fingers |
| 12 | `release the baguette bread` | System1 | the fingers are open and the baguette bread stayed where it was set |
| 13 | `reach to the toaster oven door handle` | System1 | the open hand is just at the toaster oven door handle, not touching or pushing it |
| 14 | `push the toaster oven door closed` | System1 | the toaster oven door is fully shut, no gap |
| 15 | `reach to the toaster oven timer knob` | System1 once, then you | the hand is at the toaster oven timer knob, the one the task names - not a neighbouring one |
| 16 | `turn on the toaster oven timer knob` | you | the one the task names changed: the pointer turned, the light or display changed, or water runs |

If a step goes wrong:

- `reach to the kebab skewer` stopped partway: `continue to reach to the kebab skewer`
- `grasp the kebab skewer` missed or slipped: open the fingers, then `grasp the kebab skewer again`
- `lift the kebab skewer` stopped partway: `continue to lift the kebab skewer`
- `carry the kebab skewer to the toaster oven` stopped partway: `continue to carry the kebab skewer to the toaster oven`
- `lower the kebab skewer into the toaster oven` stopped partway: `continue to lower the kebab skewer into the toaster oven`
- `push the toaster oven door closed` left a gap (the door not latched): one System1 try with `press the toaster oven door firmly closed`, then finish it yourself
- `reach to the toaster oven timer knob` went to the wrong one or did not take: do it yourself, no retry with System1
- a step still wrong after one retry: do it yourself, then give System1 the next step

One System1 step per cell, then look:

```python
r = robot.s1('reach to the kebab skewer')
print(r)
print(robot.state())
robot.look()
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the toaster oven rack`, `reach to the toaster oven door handle`, `reach to the toaster oven door`, `reach to the toaster oven timer knob`, `reach to the toaster oven temperature knob`
- grasp: `grasp the kebab skewer`, `grasp the toaster oven door handle`, `grasp the toaster oven rack`, `grasp the toaster oven temperature knob`, `grasp the toaster oven timer knob`
- pull: `pull the toaster oven door open`, `pull the toaster oven rack out`, `pull the toaster oven rack outwards`, `pull the toaster oven rack`, `pull the toaster oven bottom rack out`
- push: `push the toaster oven door closed`, `push the toaster oven rack in`, `push the toaster oven rack inwards`, `push the rack into the toaster oven`, `close the toaster oven door`
- lift: `lift the kebab skewer`, `lift the croissant out of the toaster oven`, `lift the bread out of the toaster oven`, `lift the kebab skewer off the counter`, `lift the kebab skewer off the stove`
- carry: `carry the bagel to the toaster oven rack`, `carry the baguette to the toaster oven rack`, `carry the kebab skewer into the freezer`, `carry the kebab skewer to the tupperware on the right`, `carry the kebab skewer to the right tupperware`
- lower / release: `release the toaster oven rack`, `release the kebab skewer in the freezer`, `release the kebab skewer`, `release the baguette onto the toaster oven rack`, `release the baguette on the toaster oven rack`
- turn: `turn on the toaster oven timer knob clockwise`, `turn on the toaster oven temperature knob counterclockwise`, `turn the toaster oven temperature knob counterclockwise`, `turn on the toaster oven timer knob`, `turn the toaster oven temperature knob clockwise`
- press: `press the timer on the toaster oven`
- retract: `retract the arm from the toaster oven`, `retract the arm from the toaster oven rack`, `retract the arm with the kebab skewer`, `retract the arm from the toaster oven door`, `retract from the toaster oven rack`
- navigate: `go to the toaster oven on the counter`, `go to the kebab skewer on the stove`, `search for the kebab skewer on the stove`, `search for the kebab skewer in the stove area`, `go to the kebab skewer in the stove area`
