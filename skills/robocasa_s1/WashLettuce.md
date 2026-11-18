<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 20 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (4 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the sink faucet handle` - S1 (29 of 30)
2. `turn on the sink faucet handle` - YOU (System1 23 of 30); stopped partway, `continue to turn on the sink faucet handle` finished it 3 of 12 times - finish it yourself instead
3. `retract the arm from the faucet` - S1 (19 of 19)
4. `reach to the colander` - S1 (30 of 30)
5. `grasp the colander` - S1 (30 of 30)
6. `lift the colander` - S1 (18 of 18)
7. `carry the colander to the sink` - S1 (17 of 18)
8. `hold the colander under the running water` - YOU (System1 10 of 19); stopped partway, `continue to hold the colander under the running water` finished it 3 of 34 times - finish it yourself instead

For example:

```python
for step in ['reach to the sink faucet handle']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
# then by hand, as the notes above say: robot.goto(..., subgoal='turn on the sink faucet handle')
```

Other wordings System1 learned on this task: `grasp the sink faucet handle`, `reach for the sink faucet handle`, `release the sink faucet handle`, `carry the colander to the running water in the sink`, `reach for the colander`, `lower the colander under the running water in the sink`, `turn on the faucet handle`, `lower the colander under the running water`, `lower and hold the colander under the running water`, `carry the colander under the running water in the sink`.
