<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 18 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (2 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `adjust the base to face the drawer` - S1 (10 of 10)
2. `reach to the drawer handle` - S1 (25 of 25)
3. `pull the drawer open` - S1 (18 of 18)
4. `reach to the knife in the drawer` - S1 (21 of 22)
5. `grasp the knife` - S1 (30 of 32)
6. `lift the knife out of the drawer` - S1 (24 of 24)
7. `go to the cutting board` - S1 (20 of 21)
8. `lower the knife to the cutting board` - S1 (few tries seen)
9. `release the knife` - S1 (few tries seen)
10. `retract the arm` - S1 (40 of 41)
11. `go to the plate with the meat` - S1 (10 of 10)
12. `reach to the meat` - S1 (8 of 9)
13. `grasp the meat` - S1 (19 of 22)
14. `lift the meat` - S1 (17 of 17)
15. `go back to the cutting board` - S1 (6 of 6)
16. `lower the meat onto the cutting board` - S1 (as part of 'lower the meat onto the cutting board and release': 10 of 10)
17. `release the meat` - S1 (as part of 'lower the meat onto the cutting board and release': 10 of 10)
18. `retract the arm` - S1 (40 of 41)

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('adjust the base to face the drawer')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to adjust the base to face the drawer`; failed - `adjust the base to face the drawer again` (after putting things right); no better after that - do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach to the drawer handle`, `reach to the meat on the plate`, `reach to the knife in the drawer`, `reach to the knife`, `reach to the fish on the plate`, `reach for the drawer handle`, `reach for the knife in the drawer`, `reach for the meat on the plate`
- grasp: `grasp the knife`, `grasp the meat`, `grasp the fish`, `grasp the chicken drumstick`, `grasp the steak`, `grasp the shrimp`, `grasp the drawer handle`
- pull: `pull the drawer open`, `pull the drawer wider`, `pull the drawer further open`, `pull the drawer wider open`, `pull the drawer fully open`
- push: `push the drawer closed`, `push the drawer closed with the base`
- lift: `lift the knife out of the drawer`, `lift the knife`, `lift the meat off the plate`, `lift the meat`, `lift the fish off the plate`, `lift the chicken drumstick`, `lift the fish`, `lift the steak off the plate`
- carry: `carry the knife to the cutting board`, `carry the meat to the cutting board`, `carry the fish to the cutting board`, `carry the steak to the cutting board`, `carry the shrimp to the cutting board`, `move the arm backward`, `move the arm away from the handle`, `move to the drawer door`
- lower / release: `release the knife on the cutting board`, `release the knife`, `lower the knife to the cutting board`, `release the meat on the cutting board`, `release the knife onto the cutting board`, `release the meat onto the cutting board`, `release the meat`, `lower the meat to the cutting board`
- turn: `rotate to face the drawer`
- retract: `retract the arm`, `retract the arm from the cutting board`, `retract the arm from the drawer handle`, `retract the arm from the knife`, `retract the arm away from the cutting board`, `back the base up slightly`, `retract from the drawer handle`, `retract the arm from the meat`
- navigate: `go to the cutting board on the counter`, `search for the cutting board on the counter`, `reposition the base to face the drawer`, `go to the drawer`, `go back to the cutting board on the counter`, `reposition the base to align with the drawer`, `search for the cutting board`, `go to the cutting board`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
