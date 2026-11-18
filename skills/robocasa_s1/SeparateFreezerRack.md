<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 2 of 30 of our episodes.
System1 was not trained on this task: its steps here are ones it learned on other tasks.

Steps in System1's words, in the order that worked most often in our runs (1 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the vegetable container` - S1-CHECK (as part of 'reach and grasp the vegetable container': 18 of 26)
2. `grasp the vegetable container` - S1 (8 of 8)
3. `lift the vegetable container` - S1 (26 of 26)
4. `search for the freezer` - S1 (56 of 57); failed, `search for the freezer again` did it 27 of 27 times
5. `go to the freezer` - S1 (52 of 54); failed, `go to the freezer again` did it 24 of 25 times
6. `carry the vegetable container to the highest rack of the freezer` - S1 (22 of 24)
7. `lower the vegetable container onto the highest rack and release` - S1 (23 of 23)
8. `retract the arm from the freezer` - YOU (System1 35 of 60); stopped partway, `continue to retract the arm from the freezer` finished it 4 of 49 times - finish it yourself instead
9. `search for the counter` - S1 (28 of 28)
10. `go to the counter` - S1 (28 of 28)
11. `reach to the meat container` - S1-CHECK (as part of 'reach and grasp the meat container': 23 of 30)
12. `grasp the meat container` - S1-CHECK (as part of 'reach and grasp the meat container': 23 of 30)
13. `lift the meat container` - S1 (25 of 25)
14. `search for the freezer` - S1 (56 of 57); failed, `search for the freezer again` did it 27 of 27 times
15. `go back to the freezer` - S1 (6 of 6)
16. `carry the meat container to the second highest rack of the freezer` - S1-CHECK (12 of 16); stopped partway, `continue to carry the meat container to the second highest rack of the freezer` finished it 3 of 4 times
17. `lower the meat container onto the second highest rack and release` - S1 (24 of 25)
18. `retract the arm from the freezer` - YOU (System1 35 of 60); stopped partway, `continue to retract the arm from the freezer` finished it 4 of 49 times - finish it yourself instead

For example:

```python
for step in ['reach to the vegetable container',
             'grasp the vegetable container',
             'lift the vegetable container',
             'search for the freezer',
             'go to the freezer',
             'carry the vegetable container to the highest rack of the freezer']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
# then the next 1 System1 steps the same way, looking between them
# then by hand, as the notes above say: robot.goto(..., subgoal='retract the arm from the freezer')
```
