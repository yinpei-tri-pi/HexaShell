<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 2 of 30 of our episodes.
System1 was not trained on this task: its steps here are ones it learned on other tasks.

Steps in System1's words, in the order that worked most often in our runs (1 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach and grasp the vegetable container` - S1-CHECK (18 of 26)
2. `lift the vegetable container` - S1 (26 of 26)
3. `search for the freezer` - S1 (56 of 57)
4. `go to the freezer` - S1 (52 of 54)
5. `carry the vegetable container to the highest rack of the freezer` - S1 (22 of 24)
6. `lower the vegetable container onto the highest rack and release` - S1 (23 of 23)
7. `retract the arm from the freezer` - YOU (System1 35 of 60); when it stops short, finishing it is yours (System1 seldom finishes a step it stopped in)
8. `search for the counter` - S1 (28 of 28)
9. `go to the counter` - S1 (28 of 28)
10. `reach and grasp the meat container` - S1-CHECK (23 of 30)
11. `lift the meat container` - S1 (25 of 25)
12. `search for the freezer` - S1 (56 of 57)
13. `go back to the freezer` - S1 (6 of 6)
14. `carry the meat container to the second highest rack of the freezer` - S1-CHECK (12 of 16)
15. `lower the meat container onto the second highest rack and release` - S1 (24 of 25)
16. `retract the arm from the freezer` - YOU (System1 35 of 60); when it stops short, finishing it is yours (System1 seldom finishes a step it stopped in)

For example:

```python
for step in ['reach and grasp the vegetable container',
             'lift the vegetable container',
             'search for the freezer',
             'go to the freezer',
             'carry the vegetable container to the highest rack of the freezer',
             'lower the vegetable container onto the highest rack and release']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
# then by hand, as the notes above say: robot.goto(..., subgoal='retract the arm from the freezer')
```
