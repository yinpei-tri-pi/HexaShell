<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 28 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (3 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reposition the base to align with the drawer` - S1 (23 of 23)
2. `reach to the drawer handle` - S1 (29 of 30)
3. `pull the drawer open` - S1 (23 of 23)
4. `reach to the measuring cup` - S1 (few tries seen)
5. `grasp the measuring cup` - S1-CHECK (4 of 6)
6. `lift the measuring cup out of the drawer` - S1 (few tries seen)
7. `carry the measuring cup to the counter` - S1 (as part of 'carry and lower the measuring cup to the counter and release': few tries seen)
8. `lower the measuring cup to the counter` - S1 (as part of 'carry and lower the measuring cup to the counter and release': few tries seen)
9. `release the measuring cup` - S1 (as part of 'carry and lower the measuring cup to the counter and release': few tries seen)
10. `retract the arm` - S1 (30 of 30)

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('reposition the base to align with the drawer')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to reposition the base to align with the drawer`; failed - `reposition the base to align with the drawer again` (after putting things right); no better after that - do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach to the drawer handle`, `reach to the drawer`, `reach for the drawer handle`, `reach to the whisk`, `reach to the wooden spoon`, `reach to the pizza cutter`, `reach to the measuring cup`, `reach for the dish brush`
- grasp: `grasp the dish brush`, `grasp the tongs`, `grasp the peeler`, `grasp the whisk`, `grasp the measuring cup`, `grasp the wooden spoon`, `grasp the pizza cutter`, `grasp the rolling pin`
- pull: `pull the drawer open`, `pull the drawer wider`, `pull the drawer further open`, `pull the drawer wider open`, `open the drawer wider`, `pull the drawer`
- push: `push the drawer`, `push the drawer wider`
- lift: `lift the dish brush out of the drawer`, `lift the tongs out of the drawer`, `lift the wooden spoon`, `lift the ladle out of the drawer`, `lift the whisk out of the drawer`, `lift the pizza cutter`, `lift the rolling pin out of the drawer`, `lift the measuring cup out of the drawer`
- carry: `carry the tongs to the counter`, `carry the pizza cutter to the counter`, `carry the rolling pin to the counter`, `carry the dish brush to the counter`, `carry the whisk to the counter`, `move the arm back`, `carry the wooden spoon to the counter`, `carry the ladle to the counter`
- lower / release: `release the drawer handle`, `lower the wooden spoon to the counter`, `release the wooden spoon`, `release the peeler onto the counter`, `release the peeler on the counter`, `place the ladle on the counter`, `release the wooden spoon on the counter`, `release the whisk on the counter`
- retract: `retract the arm`, `retract from the drawer handle`, `back the base up slightly`, `retract the arm from the peeler`, `back the base up`, `retract the arm from the dish brush`, `retract the arm from the wooden spoon`, `retract the arm from the whisk`
- navigate: `reposition the base to face the drawer`, `reposition the base to align with the drawer`, `rotate the base to face the drawer`, `reposition the base`, `go to the drawer`, `rotate the base right`, `search for the whisk in the drawer`, `reposition the base backward`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
