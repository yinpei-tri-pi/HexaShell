<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 10 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (1 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach and grasp the eggplant` - S1 (few tries seen)
2. `lift the eggplant` - S1 (few tries seen)
3. `carry the eggplant to the bowl` - S1 (few tries seen)
4. `lower the eggplant into the bowl and release` - S1 (few tries seen)
5. `reach and grasp the bowl` - S1 (28 of 29)
6. `lift the bowl` - S1 (30 of 30)
7. `search for the microwave` - S1 (30 of 30)
8. `go to the microwave` - S1 (30 of 30)
9. `carry the bowl into the microwave` - S1 (28 of 30)
10. `lower the bowl and release it` - S1 (8 of 8)
11. `retract the arm from the microwave` - S1 (29 of 29)
12. `reach to the microwave door` - S1 (15 of 16)
13. `push the microwave door closed` - S1 (29 of 30)
14. `retract the arm from the door` - S1 (few tries seen)
15. `reach to the microwave start button` - S1-CHECK (16 of 23)

For example:

```python
for step in ['reach and grasp the eggplant',
             'lift the eggplant',
             'carry the eggplant to the bowl',
             'lower the eggplant into the bowl and release',
             'reach and grasp the bowl',
             'lift the bowl']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
# then the next 9 System1 steps the same way, looking between them
```

Other wordings System1 learned on this task: `press the microwave start button`, `grasp the bowl`, `reach for the microwave start button`, `retract the arm`, `retract the arm from the bowl`, `release the bowl in the microwave`, `reach for the microwave door`, `reach to the microwave door handle`, `reach to the bowl`, `retract the arm from the microwave door`.
