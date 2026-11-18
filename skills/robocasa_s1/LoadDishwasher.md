<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 13 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (1 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the red cup` - S1 (10 of 10)
2. `grasp the red cup` - S1-CHECK (20 of 27); failed, `grasp the red cup again` did it 4 of 7 times
3. `carry the red cup to the dishwasher` - S1 (17 of 19)
4. `lower the red cup in the dishwasher` - S1 (as part of 'lower and release the red cup in the dishwasher': 17 of 17)
5. `release the red cup` - S1 (as part of 'lower and release the red cup in the dishwasher': 17 of 17)
6. `reach to the brown bowl` - S1 (few tries seen)
7. `grasp the brown bowl` - S1-CHECK (11 of 13)
8. `carry the brown bowl to the dishwasher` - S1 (11 of 11)
9. `lower the brown bowl into the dishwasher` - S1 (as part of 'lower the brown bowl into the dishwasher and release': few tries seen)
10. `release the brown bowl` - S1 (as part of 'lower the brown bowl into the dishwasher and release': few tries seen)
11. `retract the arm from the dishwasher` - S1 (21 of 21)
12. `reach to the dishwasher door handle` - S1 (27 of 28)
13. `push the dishwasher door closed` - YOU (System1 14 of 30); stopped partway, `continue to push the dishwasher door closed` finished it 6 of 58 times - finish it yourself instead

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('reach to the red cup')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to reach to the red cup`; failed - `reach to the red cup again` (after putting things right); no better after that - do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach to the dishwasher door handle`, `reach for the bowl`, `reach for the cup`, `reach for the dishwasher door handle`, `reach to the cup`, `reach to the bowl`, `reach to the dishwasher door`, `reach for the dishwasher door`
- grasp: `grasp the cup`, `grasp the bowl`, `grasp the green cup`, `grasp the yellow cup`, `grasp the white bowl`, `close the gripper on the cup`, `close the gripper on the bowl`, `grasp the brown bowl`
- push: `push the dishwasher door closed`, `press the door firmly closed`
- lift: `lift the cup`, `lift the bowl`
- carry: `carry the cup to the dishwasher`, `carry the bowl to the dishwasher`, `carry the bowl to the cup in the dishwasher`, `carry the cup to the dishwasher rack`, `carry the bowl to the dishwasher rack`, `carry the bowl to the cup in the dishwasher rack`, `carry the green cup to the dishwasher`, `move to the dishwasher door`
- lower / release: `release the cup in the dishwasher`, `release the cup in the dishwasher rack`, `lower the cup into the dishwasher`, `release the bowl in the dishwasher rack`, `release the bowl in the dishwasher`, `release the cup into the dishwasher`, `lower the bowl onto the cup in the dishwasher`, `release the bowl onto the cup`
- retract: `retract the arm from the dishwasher`, `retract the arm from the dishwasher rack`, `retract the arm from the bowl`, `retract the arm from the cup`, `retract from the dishwasher`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
