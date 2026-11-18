<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 10 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (1 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the eggplant` - S1 (as part of 'reach and grasp the eggplant': few tries seen)
2. `grasp the eggplant` - S1 (as part of 'reach and grasp the eggplant': few tries seen)
3. `lift the eggplant` - S1 (few tries seen)
4. `carry the eggplant to the bowl` - S1 (few tries seen)
5. `lower the eggplant into the bowl and release` - S1 (few tries seen)
6. `reach to the bowl` - S1 (as part of 'reach and grasp the bowl': 28 of 29)
7. `grasp the bowl` - S1 (as part of 'reach and grasp the bowl': 28 of 29)
8. `lift the bowl` - S1 (30 of 30)
9. `search for the microwave` - S1 (30 of 30)
10. `go to the microwave` - S1 (30 of 30)
11. `carry the bowl into the microwave` - S1 (28 of 30)
12. `lower the bowl and release it` - S1 (8 of 8)
13. `retract the arm from the microwave` - S1 (29 of 29)
14. `reach to the microwave door` - S1 (15 of 16)
15. `push the microwave door closed` - S1 (29 of 30)
16. `retract the arm from the door` - S1 (few tries seen)
17. `reach to the microwave start button` - S1-CHECK (16 of 23); stopped partway, `continue to reach to the microwave start button` finished it 7 of 7 times

For example:

```python
for step in ['reach to the eggplant',
             'grasp the eggplant',
             'lift the eggplant',
             'carry the eggplant to the bowl',
             'lower the eggplant into the bowl and release',
             'reach to the bowl']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
# then the next 11 System1 steps the same way, looking between them
```

Other wordings System1 learned on this task: `press the microwave start button`, `reach for the microwave start button`, `retract the arm`, `retract the arm from the bowl`, `release the bowl in the microwave`, `reach for the microwave door`, `reach to the microwave door handle`, `retract the arm from the microwave door`, `place the bowl in the microwave`, `lower the bowl into the microwave and release`.
