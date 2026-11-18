<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 26 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (3 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the toaster lever` - S1-ONCE (System1 30 of 30)
2. `push the toaster lever down` - S1-ONCE (System1 30 of 30)
3. `retract the arm from the toaster lever` - S1-ONCE (System1 5 of 5)
4. `move over the toaster` - S1 (as part of 'move over the toaster and wait for the bread': few tries seen)
5. `wait for the bread` - S1 (as part of 'move over the toaster and wait for the bread': few tries seen)
6. `reach to the bread` - S1 (as part of 'reach and grasp the bread': 27 of 27)
7. `grasp the bread` - S1 (as part of 'reach and grasp the bread': 27 of 27)
8. `lift the bread` - S1 (15 of 15)
9. `search for the plate on the dining counter` - S1 (29 of 30)
10. `go to the plate on the dining counter` - S1 (29 of 30)
11. `carry the bread to the plate` - YOU (System1 16 of 27); stopped partway, `continue to carry the bread to the plate` finished it 11 of 11 times
12. `lower the bread onto the plate` - S1 (as part of 'lower the bread onto the plate and release': 30 of 30)
13. `release the bread` - S1 (as part of 'lower the bread onto the plate and release': 30 of 30)
14. `retract the arm` - S1 (30 of 30)

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('reach to the toaster lever')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to reach to the toaster lever`; failed - `reach to the toaster lever again` (after putting things right); no better after that - do it yourself.

Steps 1, 2, 3 are on a control: no continue or again there - after System1's one try, check it chose the one the task names and that it took, else do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach to the toaster lever`, `reach to the sandwich bread`, `reach for the toaster lever`, `reach for the sandwich bread`, `reach to the toaster slot`, `reach to the left toaster lever`, `reach down to the toaster lever`, `reach the toaster lever`
- grasp: `grasp the sandwich bread`, `grasp the bread`, `grasp the toasted bread`
- pull: `pull the sandwich bread out of the toaster`
- push: `push the toaster lever down`, `push the lever down`, `push the toaster lever`
- lift: `lift the sandwich bread`, `lift the sandwich bread out of the toaster`, `lift the bread out of the toaster`, `lift the bread`
- carry: `carry the sandwich bread to the plate`, `carry the sandwich bread to the plate on the dining counter`, `carry the bread to the plate`, `move the gripper above the toaster`, `move over the toaster slots`, `move over the toaster slot`, `move the gripper over the toaster slot`, `carry the bread to the plate on the dining counter`
- lower / release: `release the sandwich bread onto the plate`, `release the bread onto the plate`, `release the sandwich bread onto the plate on the dining counter`, `place the sandwich bread on the plate`, `release the sandwich bread`, `place the sandwich bread onto the plate`, `release the toaster lever`
- press: `press the toaster lever down`, `press the toaster lever`
- retract: `retract the arm`, `retract the arm from the plate`, `retract the arm from the toaster`, `retract the arm from the toaster lever`, `retract the arm from the lever`, `retract from the toaster lever`, `retract the arm slightly`, `retract from the lever`
- navigate: `go to the plate on the dining counter`, `search for the plate on the dining counter`, `search for a plate on the dining counter`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
