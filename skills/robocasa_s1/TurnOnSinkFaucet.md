<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 26 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (26 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the sink faucet handle` - S1-ONCE (System1 27 of 30)
2. `turn on the sink faucet handle` - S1-ONCE (System1 23 of 30)

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('reach to the sink faucet handle')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to reach to the sink faucet handle`; failed - `reach to the sink faucet handle again` (after putting things right); no better after that - do it yourself.

Steps 1, 2 are on a control: no continue or again there - after System1's one try, check it chose the one the task names and that it took, else do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach to the sink faucet handle`, `reach for the sink faucet handle`, `reach toward the sink faucet handle`, `reach the sink faucet handle`, `reach towards the sink faucet handle`, `reach back to the sink faucet handle`, `reach to the left side of the sink faucet handle`, `reach for the right sink faucet handle`
- grasp: `grasp the sink faucet handle`
- pull: `pull the sink faucet handle to turn on the water`, `pull the sink faucet handle to turn it on`, `pull the sink faucet handle to turn it off`, `pull the sink faucet handle backward`, `pull the sink faucet handle to turn off the water`, `pull the sink faucet handle up`, `pull the sink faucet handle down`, `pull the sink faucet handle`
- push: `push the sink faucet handle to turn it off`, `push the sink faucet handle`, `push the sink faucet handle to turn off the water`, `push the sink faucet handle backward`, `push the sink faucet handle to the right`, `push the sink faucet handle up`, `push the sink faucet handle to turn it on`, `push the sink faucet handle forward`
- carry: `move to the sink faucet handle`, `move to contact the sink faucet handle`
- lower / release: `release the sink faucet handle`
- turn: `turn on the sink faucet handle`, `turn off the sink faucet handle`, `turn the sink faucet handle`, `turn the sink faucet handle off`, `turn the sink faucet handle to turn on the water`, `turn the sink faucet handle on`, `turn the sink faucet handle to turn off the water`, `turn the sink faucet handle to the right`
- press: `press against the sink faucet handle`, `press the sink faucet handle down`
- retract: `retract from the sink faucet handle`, `retract the arm from the sink faucet handle`, `retract the arm`, `retract the arm from the faucet`
- navigate: `reposition the base to align with the sink faucet handle`, `reposition the base to line up with the sink faucet handle`, `go to the sink faucet handle`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
