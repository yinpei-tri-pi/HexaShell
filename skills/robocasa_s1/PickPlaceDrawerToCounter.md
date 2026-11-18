<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 28 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (3 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reposition the base to align with the drawer` - S1 (23 of 23)
2. `reach to the drawer handle` - S1 (29 of 30)
3. `pull the drawer open` - S1 (23 of 23)
4. `reach to the measuring cup` - S1 (few tries seen)
5. `grasp the measuring cup` - S1-CHECK (4 of 6)
6. `lift the measuring cup out of the drawer` - S1 (few tries seen)
7. `carry and lower the measuring cup to the counter and release` - S1 (few tries seen)
8. `retract the arm` - S1 (30 of 30)

For example:

```python
for step in ['reposition the base to align with the drawer',
             'reach to the drawer handle',
             'pull the drawer open',
             'reach to the measuring cup',
             'grasp the measuring cup',
             'lift the measuring cup out of the drawer']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
# then the next 2 System1 steps the same way, looking between them
```

Other wordings System1 learned on this task: `grasp the dish brush`, `adjust the base to face the drawer`, `pull the drawer wider`, `grasp the tongs`, `grasp the dish brush again`, `reposition the base to face the drawer`, `grasp the peeler`, `grasp the whisk`, `pull the drawer further open`, `retract from the drawer handle`.
