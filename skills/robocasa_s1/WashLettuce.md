<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 20 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (4 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the sink faucet handle` - S1-ONCE (System1 29 of 30)
2. `turn on the sink faucet handle` - S1-ONCE (System1 23 of 30)
3. `retract the arm from the faucet` - S1-ONCE (System1 19 of 19)
4. `reach to the colander` - S1 (30 of 30)
5. `grasp the colander` - S1 (30 of 30)
6. `lift the colander` - S1 (18 of 18)
7. `carry the colander to the sink` - S1 (17 of 18)
8. `hold the colander under the running water` - YOU (System1 10 of 19); stopped partway, `continue to hold the colander under the running water` finished it 3 of 34 times - finish it yourself instead

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('reach to the sink faucet handle')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to reach to the sink faucet handle`; failed - `reach to the sink faucet handle again` (after putting things right); no better after that - do it yourself.

Steps 1, 2, 3 are on a control: no continue or again there - after System1's one try, check it chose the one the task names and that it took, else do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach to the sink faucet handle`, `reach to the colander`, `reach for the sink faucet handle`, `reach for the colander`, `reach for the colander on the counter`, `reach to the colander on the counter`, `reach to the lettuce`, `reach towards the sink faucet handle`
- grasp: `grasp the colander`, `grasp the sink faucet handle`, `grasp the lettuce`, `grasp the faucet handle`
- pull: `pull the sink faucet handle`
- lift: `lift the colander`, `lift the colander to carry it to the running water in the sink`
- carry: `carry the colander to the sink`, `carry the colander to the running water in the sink`, `carry the colander under the running water in the sink`, `carry the colander under the running water`, `carry the colander to the running water`, `carry the colander to the sink under the running water`, `move the colander under the running water`, `carry the lettuce to the sink`
- lower / release: `release the sink faucet handle`, `lower the colander under the running water in the sink`, `lower the colander under the running water`, `lower the colander into the sink under the running water`, `lower the colander into the sink`, `lower the colander into the sink under the faucet`, `lower the colander under the running water to rinse the lettuce`, `lower the colander under the faucet`
- turn: `turn on the sink faucet handle`, `turn on the faucet handle`, `turn on the sink faucet`
- retract: `retract the arm from the faucet`, `retract from the sink faucet handle`, `retract from the sink faucet`, `retract the arm from the sink faucet`, `retract from the faucet`, `retract the arm from the sink faucet handle`, `retract from the faucet handle`, `retract the arm`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
