<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 25 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (4 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the pan` - S1 (25 of 25)
2. `grasp the pan` - S1 (29 of 32); failed, `grasp the pan again` did it 1 of 3 times
3. `carry the pan to the sink` - S1 (23 of 24)
4. `lower the pan into the sink` - S1 (as part of 'lower the pan into the sink and release': 29 of 29)
5. `release the pan` - S1 (as part of 'lower the pan into the sink and release': 29 of 29)
6. `reach to the sponge` - S1 (28 of 28)
7. `grasp the sponge` - S1 (30 of 30)
8. `carry the sponge to the sink` - S1-CHECK (8 of 13); stopped partway, `continue to carry the sponge to the sink` finished it 4 of 5 times
9. `lower the sponge into the sink` - S1 (as part of 'lower and release the sponge into the sink': 7 of 8)
10. `release the sponge` - S1 (as part of 'lower and release the sponge into the sink': 7 of 8)
11. `reach for the sink faucet handle` - S1 (20 of 20)
12. `grasp the sink faucet handle` - S1 (24 of 26)
13. `turn on the sink faucet handle` - YOU (System1 21 of 30); stopped partway, `continue to turn on the sink faucet handle` finished it 4 of 30 times - finish it yourself instead

For example:

```python
for step in ['reach to the pan',
             'grasp the pan',
             'carry the pan to the sink',
             'lower the pan into the sink',
             'release the pan',
             'reach to the sponge']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
# then the next 6 System1 steps the same way, looking between them
# then by hand, as the notes above say: robot.goto(..., subgoal='turn on the sink faucet handle')
```

Other wordings System1 learned on this task: `reach to the sink faucet handle`, `reach for the pan`, `reach for the sponge`, `release the pan into the sink`, `retract the arm from the sink`, `lower the sponge onto the pan and release`, `carry the sponge to the pan in the sink`.
