<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 26 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (26 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the sink faucet handle` - S1 (27 of 30); stopped partway, `continue to reach to the sink faucet handle` finished it 3 of 3 times
2. `turn on the sink faucet handle` - YOU (System1 23 of 30); stopped partway, `continue to turn on the sink faucet handle` finished it 3 of 31 times - finish it yourself instead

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

Other wordings System1 learned on this task: `reach for the sink faucet handle`, `reach the sink faucet handle`, `push the sink faucet handle to turn it on`, `retract the arm`, `reach for the right sink faucet handle`, `push the handle to turn on the faucet`, `push the sink faucet handle to the right`, `retract the arm from the faucet`, `grasp the sink faucet handle`.
