<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 13 of 30 of our episodes.
System1 was not trained on this task: its steps here are ones it learned on other tasks.

Steps in System1's words, in the order that worked most often in our runs (3 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the microwave door handle` - S1 (39 of 40)
2. `grasp the microwave door handle` - S1 (22 of 22)
3. `pull the microwave door open` - S1 (30 of 30)
4. `reach to the bowl with the waffle` - S1 (27 of 28)
5. `grasp the bowl` - S1 (23 of 23)
6. `lift the bowl` - S1 (as part of 'lift and carry the bowl to the microwave': 23 of 23)
7. `carry the bowl to the microwave` - S1 (as part of 'lift and carry the bowl to the microwave': 23 of 23)
8. `lower the bowl into the microwave and release` - S1 (14 of 14)
9. `retract the arm from the microwave` - S1 (28 of 28)
10. `reach to the microwave door` - S1 (13 of 14)
11. `push the microwave door closed` - S1 (29 of 30)
12. `retract the arm from the microwave door` - S1 (15 of 15)
13. `reach to the microwave start button` - S1 (27 of 30); stopped partway, `continue to reach to the microwave start button` finished it 2 of 3 times
14. `press the microwave start button` - YOU (System1 11 of 117); failed, `press the microwave start button again` did it 5 of 89 times

For example:

```python
for step in ['reach to the microwave door handle',
             'grasp the microwave door handle',
             'pull the microwave door open',
             'reach to the bowl with the waffle',
             'grasp the bowl',
             'lift the bowl']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
# then the next 7 System1 steps the same way, looking between them
# then by hand, as the notes above say: robot.goto(..., subgoal='press the microwave start button')
```
