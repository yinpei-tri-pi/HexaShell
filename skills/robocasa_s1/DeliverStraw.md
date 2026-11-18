<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 9 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (4 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reposition the base to face the drawer` - S1 (29 of 29)
2. `reach to the drawer handle` - S1 (20 of 20)
3. `grasp the drawer handle` - S1 (19 of 21)
4. `pull the drawer open and release` - S1 (29 of 29)
5. `reach to the straw inside the drawer` - S1-CHECK (10 of 12)
6. `grasp the straw` - S1-CHECK (29 of 37); failed, `grasp the straw again` did it 6 of 7 times
7. `lift the straw out of the drawer` - S1 (30 of 30)
8. `search for the glass cup on the dining counter` - S1 (30 of 30)
9. `go to the glass cup on the dining counter` - S1 (30 of 30)
10. `carry the straw to the glass cup` - S1-CHECK (19 of 27); stopped partway, `continue to carry the straw to the glass cup` finished it 8 of 8 times
11. `lower the straw into the glass cup` - S1 (as part of 'lower the straw into the glass cup and release': 25 of 25)
12. `release the straw` - S1 (as part of 'lower the straw into the glass cup and release': 25 of 25)
13. `retract the arm` - S1 (28 of 30); stopped partway, `continue to retract the arm` finished it 3 of 3 times

For example:

```python
for step in ['reposition the base to face the drawer',
             'reach to the drawer handle',
             'grasp the drawer handle',
             'pull the drawer open and release',
             'reach to the straw inside the drawer',
             'grasp the straw']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
# then the next 7 System1 steps the same way, looking between them
```

Other wordings System1 learned on this task: `carry and align the straw over the glass cup`, `retract the arm from the glass cup`, `pull the drawer open`, `pull the drawer open and release the handle`, `reach to the straw`, `reach into the drawer to the straw`, `adjust the base to face the drawer`, `reach to the straw in the drawer`, `release the straw into the glass cup`, `search for a glass cup on the dining counter`.
