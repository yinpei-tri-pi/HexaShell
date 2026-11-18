<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 18 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (2 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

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
16. `lower the meat onto the cutting board and release` - S1 (10 of 10)
17. `retract the arm` - S1 (40 of 41)

For example:

```python
for step in ['adjust the base to face the drawer',
             'reach to the drawer handle',
             'pull the drawer open',
             'reach to the knife in the drawer',
             'grasp the knife',
             'lift the knife out of the drawer']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
# then the next 11 System1 steps the same way, looking between them
```

Other wordings System1 learned on this task: `go to the cutting board on the counter`, `search for the cutting board on the counter`, `carry the knife to the cutting board`, `reach to the meat on the plate`, `retract the arm from the cutting board`, `lower and release the knife on the cutting board`, `carry the meat to the cutting board`, `lift the knife`, `lower the knife onto the cutting board and release`, `reposition the base to face the drawer`.
