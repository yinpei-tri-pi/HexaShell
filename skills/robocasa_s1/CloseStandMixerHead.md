Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the stand mixer head` | System1 | the open hand is at the raised head's outer face, on the side away from the bowl - not under the head or over the bowl |
| 2 | `push the stand mixer head closed` | System1 | the head is right down on the column over the bowl, no gap (the episode ends there) |
| 3 | `retract the arm` | System1 | rarely needed (the episode ends when the head is down): the hand is clear of the mixer |

If a step goes wrong:

- `reach to the stand mixer head` stopped partway: `continue to reach to the stand mixer head`
- `push the stand mixer head closed` left it part way or nearly level: `continue to push the stand mixer head closed` once, then push it down yourself
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the stand mixer head, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the stand mixer head", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the stand mixer head`, `reach under the stand mixer head`, `reach toward the stand mixer head`, `reach above the stand mixer head`, `reach to the right side of the mixer head`
- pull: `open the stand mixer head`
- push: `push the stand mixer head open`, `push the stand mixer head closed`, `push the stand mixer head down`, `push the stand mixer head down to close it`, `push the mixer head closed`
- press: `press the stand mixer button to close the head`
- retract: `retract the arm`, `retract the arm from the stand mixer`, `retract the arm to prepare for navigation`
- navigate: `go to the stand mixer on the counter`, `search for the stand mixer on the counter`, `search for a stand mixer on the counter`
