<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 6 of 30 of our episodes.
System1 was not trained on this task: its steps here are ones it learned on other tasks.

Steps in System1's words, in the order that worked most often in our runs (1 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `back the base up slightly` - S1 (29 of 29)
2. `reach to the fridge door handle` - S1-CHECK (as part of 'reach and grasp the fridge door handle': 8 of 11)
3. `grasp the fridge door handle` - S1-CHECK (as part of 'reach and grasp the fridge door handle': 8 of 11); failed, `grasp the fridge door handle again` did it 3 of 3 times
4. `pull the fridge door open` - S1-CHECK (8 of 11); stopped partway, `continue to pull the fridge door open` finished it 3 of 3 times
5. `move the base forward` - S1 (21 of 21)
6. `reach to the lemon wedge` - S1 (10 of 11)
7. `grasp the lemon wedge` - S1 (15 of 17)
8. `lift and retract the lemon wedge` - S1 (18 of 18)
9. `search for the glass of lemonade on the counter` - S1 (8 of 8)
10. `go to the glass of lemonade on the counter` - S1-CHECK (8 of 10)
11. `carry the lemon wedge to the glass of lemonade` - YOU (System1 14 of 29); stopped partway, `continue to carry the lemon wedge to the glass of lemonade` finished it 14 of 15 times
12. `lower and release the lemon wedge into the glass` - S1 (21 of 21)
13. `retract the arm from the glass` - S1 (15 of 15)
14. `reposition the base to the ice bowl` - S1 (few tries seen)
15. `reach to an ice cube` - S1 (7 of 8)
16. `grasp the ice cube` - S1 (28 of 30)
17. `lift the ice cube` - S1 (29 of 29)
18. `carry the ice cube to the glass of lemonade` - S1-CHECK (17 of 28); stopped partway, `continue to carry the ice cube to the glass of lemonade` finished it 10 of 11 times
19. `lower and release the ice cube into the glass` - S1 (16 of 16)
20. `retract the arm` - S1 (35 of 41); stopped partway, `continue to retract the arm` finished it 5 of 6 times

For example:

```python
for step in ['back the base up slightly',
             'reach to the fridge door handle',
             'grasp the fridge door handle',
             'pull the fridge door open',
             'move the base forward',
             'reach to the lemon wedge']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
# then the next 4 System1 steps the same way, looking between them
# then by hand, as the notes above say: robot.goto(..., subgoal='carry the lemon wedge to the glass of lemonade')
```
