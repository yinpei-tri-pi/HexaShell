<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 11 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (1 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach for the corn` - S1 (few tries seen)
2. `grasp the corn` - S1 (few tries seen)
3. `carry the corn to the pot` - S1 (few tries seen)
4. `lower the corn into the pot` - S1 (as part of 'lower the corn into the pot and release': few tries seen)
5. `release the corn` - S1 (as part of 'lower the corn into the pot and release': few tries seen)
6. `reach for the tomato` - S1 (few tries seen)
7. `grasp the tomato` - S1 (few tries seen)
8. `carry the tomato to the pot` - S1 (few tries seen)
9. `lower the tomato into the pot` - S1 (as part of 'lower and release the tomato into the pot': few tries seen)
10. `release the tomato` - S1 (as part of 'lower and release the tomato into the pot': few tries seen)
11. `reach for the spatula` - S1 (28 of 30)
12. `grasp the spatula` - S1 (30 of 32)
13. `carry the spatula to the pot` - S1 (30 of 30)
14. `lower the spatula into the pot` - S1 (30 of 30)
15. `stir the vegetables in the pot` - YOU (System1 4 of 22); stopped partway, `continue to stir the vegetables in the pot` finished it 6 of 130 times - finish it yourself instead

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('reach for the corn')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to reach for the corn`; failed - `reach for the corn again` (after putting things right); no better after that - do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach for the spatula`, `reach to the spatula`, `reach for the broccoli`, `reach for the cucumber`, `reach for the garlic`, `reach for the sweet potato`, `reach for the potato`, `reach for the corn`
- grasp: `grasp the spatula`, `grasp the broccoli`, `grasp the cucumber`, `grasp the sweet potato`, `grasp the lime`, `grasp the garlic`, `grasp the potato`, `grasp the onion`
- lift: `lift the spatula`, `lift the onion`, `lift the lemon wedge`, `lift the corn`, `lift the lemon`, `lift the spatula off the counter`, `lift the tomato`, `lift the cucumber`
- carry: `carry the spatula to the pot`, `carry the cucumber to the pot`, `carry the broccoli to the pot`, `carry the sweet potato to the pot`, `carry the lime to the pot`, `carry the avocado to the pot`, `carry the garlic to the pot`, `carry the squash to the pot`
- lower / release: `lower the spatula into the pot`, `lower the potato into the pot`, `lower the sweet potato into the pot`, `release the potato into the pot`, `release the lemon wedge into the pot`, `release the cucumber into the pot`, `release the bell pepper into the pot`, `place the cucumber in the pot`
- retract: `retract the arm from the pot`, `retract the arm`, `retract the arm with the spatula`, `retract the spatula`, `retract the arm to prepare to move the base`, `retract the arm to prepare to navigate`, `retract the arm from the pot on the stove`, `retract the spatula from the pot`
- navigate: `go to the spatula on the counter`, `go to the pot on the stove`, `go back to the pot on the stove`, `search for the spatula on the counter`, `search for the pot on the stove`, `reposition the base to the right`, `reposition the base right to align with the pot`, `search for the lemon on the counter`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
