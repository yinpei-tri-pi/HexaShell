Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the toaster lever` | you | the closed fingertips are just over the lever's tab on the toaster's front (the half the slice stands in) - not over the dial below it, and not short of the tab |
| 2 | `push the toaster lever down` | System1 once, then you | the lever is down at the bottom and stays there, the slice sunk into its slot (the episode ends then) |

If a step goes wrong:

- your `reach to the toaster lever` ended beside or short of the tab: a short move onto the measured tab, keeping the angles
- `push the toaster lever down` left the lever up or let it spring back: press it down yourself at once, with the closed fingertips, no retry with System1
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 2):

```json
{"thought": "<what the last step did>; next, push the toaster lever down, by System1: <why System1>", "judge": "subgoal_complete", "subgoal": "push the toaster lever down", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the toaster lever`, `reach for the toaster lever`, `reach the toaster lever`, `reach down to the toaster lever`, `reach toward the toaster lever`
- grasp: `grasp the toaster lever`
- push: `push the toaster lever down`, `push the lever down`, `push down the toaster lever`, `push the left toaster lever down`, `push the toaster lever`
- lower / release: `release the toaster lever`
- press: `press the toaster lever down`, `press the toaster lever`
- retract: `retract the arm from the toaster lever`, `retract from the toaster lever`, `retract the arm`, `retract the arm slightly from the toaster lever`
