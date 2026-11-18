<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 10 of 30 of our episodes.
System1 was not trained on this task: its steps here are ones it learned on other tasks.

Steps in System1's words, in the order that worked most often in our runs (1 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the cabinet door handle` - S1-CHECK (9 of 11)
2. `grasp the cabinet door handle` - S1 (9 of 10)
3. `pull the cabinet door open` - S1-CHECK (11 of 16); stopped partway, `continue to pull the cabinet door open` finished it 5 of 8 times
4. `reach to the bread in the cabinet` - S1 (22 of 24)
5. `grasp the bread` - S1 (24 of 27); stopped partway, `continue to grasp the bread` finished it 0 of 4 times - finish it yourself instead
6. `lift the bread out of the cabinet` - S1 (18 of 18)
7. `carry the bread to the basket` - S1 (few tries seen)
8. `lower the bread into the basket and release` - S1 (few tries seen)
9. `reach to the basket` - S1 (as part of 'reach and grasp the basket': few tries seen)
10. `grasp the basket` - S1 (as part of 'reach and grasp the basket': few tries seen)
11. `lift the basket` - S1 (few tries seen)
12. `search for the dining counter` - S1 (30 of 30)
13. `go to the dining counter` - S1 (29 of 30)
14. `lower the basket to the dining counter` - S1 (few tries seen)
15. `release the dining counter` - S1 (few tries seen)

For example:

```python
for step in ['reach to the cabinet door handle',
             'grasp the cabinet door handle',
             'pull the cabinet door open',
             'reach to the bread in the cabinet',
             'grasp the bread',
             'lift the bread out of the cabinet']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
# then the next 9 System1 steps the same way, looking between them
```
