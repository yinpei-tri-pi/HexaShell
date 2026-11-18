<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 25 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (2 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach for the eggplant in the sink` - S1 (few tries seen)
2. `grasp the eggplant` - S1 (few tries seen)
3. `lift the eggplant out of the sink` - S1 (few tries seen)
4. `carry the eggplant to the plate on the counter` - S1 (few tries seen)
5. `lower the eggplant onto the plate` - S1 (as part of 'lower the eggplant onto the plate and release': few tries seen)
6. `release the eggplant` - S1 (as part of 'lower the eggplant onto the plate and release': few tries seen)
7. `retract the arm from the plate` - S1 (14 of 14)

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('reach for the eggplant in the sink')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to reach for the eggplant in the sink`; failed - `reach for the eggplant in the sink again` (after putting things right); no better after that - do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach towards the lime in the sink`, `reach to the orange`, `reach toward the eggplant`, `reach for the milk in the sink`, `reach for the cream cheese stick`, `reach toward the broccoli`, `reach toward the tangerine`, `reach toward the bell pepper`
- grasp: `grasp the lime`, `grasp the eggplant`, `grasp the lemon wedge`, `grasp the bell pepper`, `grasp the avocado`, `grasp the cheese`, `grasp the milk`, `grasp the kiwi`
- lift: `lift the milk out of the sink`, `lift the potato out of the sink`, `lift the kiwi out of the sink`, `lift the onion out of the sink`, `lift the tangerine out of the sink`, `lift the bell pepper`, `lift the lemon wedge out of the sink`, `lift the lemon out of the sink`
- carry: `carry the peach to the plate on the counter`, `carry the lemon to the plate on the counter`, `carry the lime to the plate on the counter`, `carry the orange to the plate on the counter`, `carry the onion to the plate on the counter`, `carry the bell pepper to the plate`, `carry the cream cheese stick to the plate on the counter`, `carry the garlic to the plate on the counter`
- lower / release: `lower the squash onto the plate on the counter`, `lower the orange onto the plate on the counter`, `release the onion onto the plate`, `lower the bell pepper to the plate on the counter`, `release the kiwi onto the plate on the counter`, `lower the lemon wedge onto the plate on the counter`, `lower the pear onto the plate on the counter`, `release the onion`
- retract: `retract the arm from the plate`, `retract the arm`, `retract the arm from the plate on the counter`, `retract the arm away from the plate on the counter`, `retract the arm away from the plate`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
