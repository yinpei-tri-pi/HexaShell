<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 1 of 30 of our episodes.
System1 was not trained on this task: its steps here are ones it learned on other tasks.

Steps in System1's words, in the order that worked most often in our runs (1 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach for the dark bottle` - S1 (few tries seen)
2. `grasp the dark bottle` - S1 (few tries seen)
3. `carry the dark bottle to the plastics group` - S1 (few tries seen)
4. `lower and release the dark bottle` - S1 (few tries seen)
5. `reach for the tall bottle on the right` - S1 (few tries seen)
6. `grasp the tall bottle` - S1 (few tries seen)
7. `lift the tall bottle` - S1 (as part of 'lift and carry the tall bottle to the glass group': few tries seen)
8. `carry the tall bottle to the glass group` - S1 (as part of 'lift and carry the tall bottle to the glass group': few tries seen)
9. `lower the tall bottle` - S1 (few tries seen)
10. `release the tall bottle` - S1 (few tries seen)
11. `retract the arm` - S1 (39 of 45); stopped partway, `continue to retract the arm` finished it 5 of 5 times
12. `reach for the leftmost bottle` - S1 (few tries seen)
13. `grasp the leftmost bottle` - S1 (few tries seen)
14. `lift the leftmost bottle` - S1 (as part of 'lift and carry the leftmost bottle to the glass group': few tries seen)
15. `carry the leftmost bottle to the glass group` - S1 (as part of 'lift and carry the leftmost bottle to the glass group': few tries seen)
16. `lower the leftmost bottle to the glass group` - S1 (few tries seen)
17. `release the leftmost bottle` - S1 (few tries seen)
18. `retract the arm` - S1 (39 of 45); stopped partway, `continue to retract the arm` finished it 5 of 5 times

For example:

```python
for step in ['reach for the dark bottle',
             'grasp the dark bottle',
             'carry the dark bottle to the plastics group',
             'lower and release the dark bottle',
             'reach for the tall bottle on the right',
             'grasp the tall bottle']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
# then the next 12 System1 steps the same way, looking between them
```
