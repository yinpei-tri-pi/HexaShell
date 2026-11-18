<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 13 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (1 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the red cup` - S1 (10 of 10)
2. `grasp the red cup` - S1-CHECK (20 of 27); failed, `grasp the red cup again` did it 4 of 7 times
3. `carry the red cup to the dishwasher` - S1 (17 of 19)
4. `lower and release the red cup in the dishwasher` - S1 (17 of 17)
5. `reach to the brown bowl` - S1 (few tries seen)
6. `grasp the brown bowl` - S1-CHECK (11 of 13)
7. `carry the brown bowl to the dishwasher` - S1 (11 of 11)
8. `lower the brown bowl into the dishwasher and release` - S1 (few tries seen)
9. `retract the arm from the dishwasher` - S1 (21 of 21)
10. `reach to the dishwasher door handle` - S1 (27 of 28)
11. `push the dishwasher door closed` - YOU (System1 14 of 30); stopped partway, `continue to push the dishwasher door closed` finished it 6 of 58 times - finish it yourself instead

For example:

```python
for step in ['reach to the red cup',
             'grasp the red cup',
             'carry the red cup to the dishwasher',
             'lower and release the red cup in the dishwasher',
             'reach to the brown bowl',
             'grasp the brown bowl']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
# then the next 4 System1 steps the same way, looking between them
# then by hand, as the notes above say: robot.goto(..., subgoal='push the dishwasher door closed')
```

Other wordings System1 learned on this task: `grasp the cup`, `grasp the bowl`, `carry the cup to the dishwasher`, `carry the bowl to the dishwasher`, `reach for the bowl`, `reach for the cup`, `reach for the dishwasher door handle`, `reach to the cup`, `reach to the bowl`, `lower and release the cup in the dishwasher`.
