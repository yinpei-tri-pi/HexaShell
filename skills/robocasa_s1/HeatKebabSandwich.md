<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 0 of 30 of our episodes.
System1 was not trained on this task: its steps here are ones it learned on other tasks.

Steps in System1's words, in the steps our runs tried most often (no run of this task succeeded). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the kebab skewer` - S1 (18 of 18)
2. `grasp the kebab skewer` - S1 (23 of 24)
3. `lift and carry the kebab skewer to the toaster oven` - S1 (18 of 19)
4. `lower the kebab skewer into the toaster oven and release` - S1 (27 of 27)
5. `reach to the baguette bread` - S1 (16 of 17)
6. `grasp the baguette bread` - S1 (26 of 28)
7. `lift and carry the baguette bread to the toaster oven` - S1 (26 of 26)
8. `lower the baguette bread into the toaster oven and release` - S1 (29 of 29)
9. `reach to the toaster oven door handle` - S1 (24 of 27)
10. `push the toaster oven door closed` - S1 (29 of 30)
11. `reach to the toaster oven timer knob` - YOU (System1 15 of 30)
12. `turn on the toaster oven timer knob` - YOU (System1 0 of 27); when it stops short, finishing it is yours (System1 seldom finishes a step it stopped in)

For example:

```python
for step in ['reach to the kebab skewer',
             'grasp the kebab skewer',
             'lift and carry the kebab skewer to the toaster oven',
             'lower the kebab skewer into the toaster oven and release',
             'reach to the baguette bread',
             'grasp the baguette bread']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
# then the next 4 System1 steps the same way, looking between them
# then by hand, as the notes above say: robot.goto(..., subgoal='reach to the toaster oven timer knob')
```
