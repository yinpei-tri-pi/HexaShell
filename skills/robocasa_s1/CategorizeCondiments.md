<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 2 of 30 of our episodes.
System1 was not trained on this task: its steps here are ones it learned on other tasks.

Steps in System1's words, in the order that worked most often in our runs (1 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach for the shaker` - S1 (7 of 7)
2. `grasp the shaker` - S1 (14 of 15)
3. `lift the shaker` - S1 (as part of 'lift and carry the shaker to the white shaker in the cabinet': few tries seen)
4. `carry the shaker to the white shaker in the cabinet` - S1 (as part of 'lift and carry the shaker to the white shaker in the cabinet': few tries seen)
5. `release the shaker next to the white shaker` - S1 (few tries seen)
6. `reach for the condiment bottle` - S1 (13 of 13)
7. `grasp the condiment bottle` - S1 (25 of 26)
8. `lift the condiment bottle` - S1 (as part of 'lift and carry the condiment bottle to the red condiment bottle in the cabinet': few tries seen)
9. `carry the condiment bottle to the red condiment bottle in the cabinet` - S1 (as part of 'lift and carry the condiment bottle to the red condiment bottle in the cabinet': few tries seen)
10. `release the condiment bottle next to the red condiment bottle` - S1 (few tries seen)
11. `retract the arm` - S1-CHECK (14 of 19); stopped partway, `continue to retract the arm` finished it 11 of 13 times

For example:

```python
for step in ['reach for the shaker',
             'grasp the shaker',
             'lift the shaker',
             'carry the shaker to the white shaker in the cabinet',
             'release the shaker next to the white shaker',
             'reach for the condiment bottle']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
# then the next 5 System1 steps the same way, looking between them
```
