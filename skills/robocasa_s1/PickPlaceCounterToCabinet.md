<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 22 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (1 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach for the milk` - S1 (few tries seen)
2. `grasp the milk` - S1 (few tries seen)
3. `lift the milk` - S1 (as part of 'lift and carry the milk to the cabinet': few tries seen)
4. `carry the milk to the cabinet` - S1 (as part of 'lift and carry the milk to the cabinet': few tries seen)
5. `lower the milk into the cabinet` - S1 (as part of 'lower the milk into the cabinet and release': few tries seen)
6. `release the milk` - S1 (as part of 'lower the milk into the cabinet and release': few tries seen)
7. `retract the arm from the cabinet` - S1-CHECK (12 of 18); stopped partway, `continue to retract the arm from the cabinet` finished it 0 of 12 times - finish it yourself instead

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('reach for the milk')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to reach for the milk`; failed - `reach for the milk again` (after putting things right); no better after that - do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach toward the cookie dough ball`, `reach for the cream cheese stick`, `reach toward the avocado`, `reach for the cereal box`, `reach to the mayonnaise`, `reach for the lemon wedge`, `reach toward the sugar cube`, `reach towards the can`
- grasp: `grasp the cream cheese stick`, `grasp the cookie dough ball`, `grasp the condiment bottle`, `grasp the garlic`, `grasp the tongs`, `grasp the liquor`, `grasp the pear`, `grasp the cheese`
- lift: `lift the avocado`, `lift the fish`, `lift the tongs off the counter`, `lift the baguette`, `lift the pear`, `lift the corn`, `lift the juice bottle`, `lift the mango`
- carry: `carry the tongs to the cabinet`, `carry the baguette to the cabinet`, `carry the pear to the cabinet`, `carry the juice bottle into the cabinet`, `carry the mayonnaise to the cabinet`, `carry the avocado to the cabinet`, `carry the bar soap into the cabinet`, `carry the eggplant to the cabinet`
- lower / release: `release the pear in the cabinet`, `lower the can into the cabinet`, `lower the tongs onto the cabinet shelf`, `release the tongs in the cabinet`, `place the cookie dough ball in the cabinet`, `release the mushroom in the cabinet`, `lower the pear into the cabinet`, `lower the teapot into the cabinet`
- retract: `retract the arm from the cabinet`, `retract the arm`, `retract the arm from the cabinet shelf`
- navigate: `search for a cake on the counter`, `search for the potato on the counter`, `go to the potato on the counter`, `search for the cabinet`, `go to the cabinet`, `search for the apple on the counter`, `go to the apple on the counter`, `go to the cabinet above the sink`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
