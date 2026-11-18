<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 22 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (10 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach for the smaller bowl` - S1 (22 of 25); stopped partway, `continue to reach for the smaller bowl` finished it 3 of 3 times
2. `grasp the smaller bowl` - S1 (30 of 31)
3. `lift the smaller bowl` - S1 (as part of 'lift and carry the smaller bowl to the larger bowl': 30 of 30)
4. `carry the smaller bowl to the larger bowl` - S1 (as part of 'lift and carry the smaller bowl to the larger bowl': 30 of 30)
5. `lower the smaller bowl into the larger bowl` - S1 (as part of 'lower the smaller bowl into the larger bowl and release': 23 of 23)
6. `release the smaller bowl` - S1 (as part of 'lower the smaller bowl into the larger bowl and release': 23 of 23)
7. `reach for the larger bowl` - S1 (25 of 25)
8. `grasp the larger bowl` - S1 (29 of 31)
9. `lift the stacked bowls` - S1 (as part of 'lift and carry the stacked bowls to the open cabinet': 29 of 30)
10. `carry the stacked bowls to the open cabinet` - S1 (as part of 'lift and carry the stacked bowls to the open cabinet': 29 of 30)
11. `lower the stacked bowls into the cabinet` - S1 (as part of 'lower the stacked bowls into the cabinet and release': 30 of 30)
12. `release the stacked bowls` - S1 (as part of 'lower the stacked bowls into the cabinet and release': 30 of 30)
13. `retract the arm from the cabinet` - S1-CHECK (22 of 30); stopped partway, `continue to retract the arm from the cabinet` finished it 5 of 15 times

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('reach for the smaller bowl')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to reach for the smaller bowl`; failed - `reach for the smaller bowl again` (after putting things right); no better after that - do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach for the smaller bowl`, `reach for the larger bowl`, `reach to the smaller bowl`, `reach for the smaller bowl on the left`, `reach toward the smaller bowl`, `reach for the larger bowl on the right`, `reach to the larger bowl`, `reach toward the larger bowl`
- grasp: `grasp the smaller bowl`, `grasp the larger bowl`, `grasp the larger red bowl`, `grasp the smaller brown bowl`, `grasp the smaller white bowl`, `grasp the smaller red bowl`, `grasp the smaller bowl on the left`, `grasp the larger bowl on the right`
- lift: `lift the stacked bowls`, `lift the smaller bowl`, `lift the larger bowl`, `lift the larger red bowl`, `lift the stacked bowls clear of the counter`, `lift the larger red bowl off the counter`, `lift the smaller bowl toward the larger bowl`, `lift the stacked bowls toward the open cabinet`
- carry: `carry the stacked bowls into the open cabinet`, `carry the smaller bowl to the larger bowl`, `carry the stacked bowls to the open cabinet`, `carry the smaller bowl to the larger bowl in the cabinet`, `carry the smaller bowl to the open cabinet`, `carry the larger bowl to the open cabinet`, `carry the smaller bowl to the larger bowl on the right`, `move the stacked bowls into the open cabinet`
- lower / release: `release the smaller bowl onto the larger bowl`, `release the stacked bowls in the open cabinet`, `release the larger bowl in the cabinet`, `place the stacked bowls in the open cabinet`, `release the stacked bowls in the cabinet`, `place the stacked bowls on the cabinet shelf`, `lower the smaller bowl into the larger bowl`, `place the stacked bowls into the open cabinet`
- retract: `retract the arm from the cabinet`, `retract the arm`, `retract the arm from the open cabinet`, `retract the arm from the bowls`, `retract the arm from the stacked bowls`, `retract the arm from the larger bowl on the right`, `retract the arm from the smaller bowl`, `retract the arm from the larger bowl on the counter`
- navigate: `go to the open cabinet`, `search for the open cabinet`, `search for the bowls on the counter`, `go to the bowls on the counter`, `go to the other bowl on the counter`, `search for a bowl on the counter`, `go to the bowl on the counter`, `search for the other bowl on the counter`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
