<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 0 of 30 of our episodes.
System1 was not trained on this task: its steps here are ones it learned on other tasks.

Steps in System1's words, in the steps our runs tried most often (no run of this task succeeded). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the kebab skewer` - S1 (18 of 18)
2. `grasp the kebab skewer` - S1 (23 of 24)
3. `lift the kebab skewer` - S1 (as part of 'lift and carry the kebab skewer to the toaster oven': 18 of 19)
4. `carry the kebab skewer to the toaster oven` - S1 (11 of 11)
5. `lower the kebab skewer into the toaster oven and release` - S1 (27 of 27)
6. `reach to the baguette bread` - S1 (16 of 17)
7. `grasp the baguette bread` - S1 (26 of 28); failed, `grasp the baguette bread again` did it 1 of 3 times
8. `lift the baguette bread` - S1 (as part of 'lift and carry the baguette bread to the toaster oven': 26 of 26)
9. `carry the baguette bread to the toaster oven` - S1 (as part of 'lift and carry the baguette bread to the toaster oven': 26 of 26)
10. `lower the baguette bread into the toaster oven and release` - S1 (29 of 29)
11. `reach to the toaster oven door handle` - S1 (24 of 27); stopped partway, `continue to reach to the toaster oven door handle` finished it 3 of 3 times
12. `push the toaster oven door closed` - S1 (29 of 30)
13. `reach to the toaster oven timer knob` - YOU (System1 15 of 30); stopped partway, `continue to reach to the toaster oven timer knob` finished it 10 of 15 times
14. `turn on the toaster oven timer knob` - YOU (System1 0 of 27); stopped partway, `continue to turn on the toaster oven timer knob` finished it 3 of 129 times - finish it yourself instead

For example:

```python
for step in ['reach to the kebab skewer',
             'grasp the kebab skewer',
             'lift the kebab skewer',
             'carry the kebab skewer to the toaster oven',
             'lower the kebab skewer into the toaster oven and release',
             'reach to the baguette bread']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
# then the next 6 System1 steps the same way, looking between them
# then by hand, as the notes above say: robot.goto(..., subgoal='reach to the toaster oven timer knob')
```
