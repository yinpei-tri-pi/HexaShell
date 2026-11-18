<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 4 of 30 of our episodes.
System1 was not trained on this task: its steps here are ones it learned on other tasks.

Steps in System1's words, in the order that worked most often in our runs (1 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the jam` - S1 (few tries seen)
2. `grasp the jam` - S1 (6 of 6)
3. `carry the jam to the digital scale` - S1 (few tries seen)
4. `lower the jam onto the digital scale and release` - S1 (few tries seen)
5. `retract the arm from the digital scale` - S1 (20 of 20)
6. `reach to the right cabinet door` - S1 (8 of 9)
7. `push the right cabinet door closed` - S1 (9 of 9)
8. `retract the arm from the right cabinet door` - S1 (7 of 7)
9. `reach to the left cabinet door` - S1 (8 of 9)
10. `push the left cabinet door closed` - YOU (System1 4 of 9); stopped partway, `continue to push the left cabinet door closed` finished it 1 of 11 times - finish it yourself instead

For example:

```python
for step in ['reach to the jam',
             'grasp the jam',
             'carry the jam to the digital scale',
             'lower the jam onto the digital scale and release',
             'retract the arm from the digital scale',
             'reach to the right cabinet door']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
# then the next 3 System1 steps the same way, looking between them
# then by hand, as the notes above say: robot.goto(..., subgoal='push the left cabinet door closed')
```
