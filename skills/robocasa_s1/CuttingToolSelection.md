<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 4 of 30 of our episodes.
System1 was not trained on this task: its steps here are ones it learned on other tasks.

Steps in System1's words, in the order that worked most often in our runs (1 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach for the peeler in the drawer` - S1 (few tries seen)
2. `grasp the peeler` - S1-CHECK (15 of 20); failed, `grasp the peeler again` did it 3 of 5 times
3. `lift the peeler` - S1 (as part of 'lift and carry the peeler to the cutting board': 11 of 11)
4. `carry the peeler to the cutting board` - S1 (as part of 'lift and carry the peeler to the cutting board': 11 of 11)
5. `lower the peeler onto the cutting board and release` - S1 (12 of 12)
6. `retract the arm` - S1 (39 of 42)

For example:

```python
for step in ['reach for the peeler in the drawer',
             'grasp the peeler',
             'lift the peeler',
             'carry the peeler to the cutting board',
             'lower the peeler onto the cutting board and release',
             'retract the arm']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
```
