<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 21 of 30 of our episodes.
System1 was not trained on this task: its steps here are ones it learned on other tasks.

Steps in System1's words, in the order that worked most often in our runs (1 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach for the colander` - S1 (18 of 18)
2. `grasp the colander` - S1 (30 of 31)
3. `carry the colander to the sink` - S1 (29 of 30)
4. `lower and release the colander in the sink` - S1 (17 of 17)
5. `reach to the apple` - S1 (6 of 6)
6. `grasp the apple` - S1 (8 of 8)
7. `lift the apple` - S1 (as part of 'lift and carry the apple to the colander': few tries seen)
8. `carry the apple to the colander` - S1 (as part of 'lift and carry the apple to the colander': few tries seen)
9. `lower the apple into the colander and release` - S1 (few tries seen)
10. `retract the arm from the colander` - S1 (few tries seen)
11. `reach to the sink faucet handle` - S1 (16 of 17)
12. `grasp the sink faucet handle` - S1 (29 of 32)
13. `turn on the sink faucet handle` - YOU (System1 18 of 30); stopped partway, `continue to turn on the sink faucet handle` finished it 10 of 27 times

For example:

```python
for step in ['reach for the colander',
             'grasp the colander',
             'carry the colander to the sink',
             'lower and release the colander in the sink',
             'reach to the apple',
             'grasp the apple']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
# then the next 6 System1 steps the same way, looking between them
# then by hand, as the notes above say: robot.goto(..., subgoal='turn on the sink faucet handle')
```
