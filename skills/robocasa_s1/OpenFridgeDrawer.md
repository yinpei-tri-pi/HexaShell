Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the fridge drawer handle` | System1 | the open fingers point down just behind the top of the drawer's front wall (inside the bin, low in the fridge behind the open doors), not in front of it, not on a shelf |
| 2 | `pull the fridge drawer open` | System1, check closely | the drawer came out with the hand, most of its depth; the hand back without the drawer = failed |

If a step goes wrong:

- `reach to the fridge drawer handle` stopped partway: `continue to reach to the fridge drawer handle`
- `reach to the fridge drawer handle` left the fingers in front of the front wall, not behind it: do the grasp yourself (`grasp the fridge drawer handle`, the notes say how), then the pull yourself
- `pull the fridge drawer open` came back without the drawer or stopped with it part out: grasp its front yourself and pull with the base (`pull the fridge drawer open again`), no System1 retry
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the fridge drawer handle, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the fridge drawer handle", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the fridge drawer handle`, `reach to the drawer handle`, `reach to the fridge drawer`, `reach for the fridge drawer handle`
- grasp: `grasp the fridge drawer handle`, `hook the drawer handle`
- pull: `pull the fridge drawer open`, `pull the drawer open`, `pull the drawer fully open`, `pull the fridge drawer fully open`
- lower / release: `lower the arm towards the drawer`, `lower the arm`, `lower the arm toward the drawer`
- retract: `back the base up slightly`, `back the base up`, `retract the arm slightly`, `back up to get clearance`, `back up to create space`
- navigate: `reposition the base to align with the drawer handle`, `reposition the base backward`
