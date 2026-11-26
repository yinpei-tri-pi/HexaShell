Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the coffee machine start button` | System1 once, then you | the hand is just in front of a start button (a cup icon or a drink on the screen) - not short of it, not beside it, not over the mug |
| 2 | `press the start button` | you | the closed fingertips touched that button ("short of target" just before it is a touch); nothing on the machine shows it took - the next step tells |
| 3 | `retract the arm` | System1 | the hand is well back from the panel, straight out; the episode ends on the way if the press took - still running: press the next button |

If a step goes wrong:

- `reach to the coffee machine start button` went to the wrong one or stopped short: do it yourself with the fingers closed, square to the button, no retry with System1
- your `press the start button` slid up or aside off the button: back out a little, re-aim from a wrist picture, press straight in
- `retract the arm` left the hand near the panel: back it straight out yourself, well clear, before judging the press
- still running after the hand is well back: that press missed or that was not a start button - the next button, then back out again
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the coffee machine start button, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the coffee machine start button", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the coffee machine start button`, `reach for the coffee machine start button`, `reach to the start button`, `reach to the coffee machine button`, `reach toward the coffee machine start button`
- push: `push the start button`
- press: `press the start button`, `press the coffee machine start button`, `press the coffee machine button`, `press the button`, `press the start button on the microwave`
- retract: `retract the arm`, `retract the arm from the coffee machine`, `retract the arm from the coffee machine start button`
