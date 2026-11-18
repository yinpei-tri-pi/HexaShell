<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 12 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (9 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the sink faucet handle` - S1 (29 of 29)
2. `turn on the sink faucet handle` - YOU (System1 17 of 30); stopped partway, `continue to turn on the sink faucet handle` finished it 9 of 23 times
3. `retract from the sink faucet handle` - S1 (29 of 29)
4. `reach to the sink spout` - S1 (29 of 29)
5. `grasp the sink spout` - YOU (System1 22 of 27); failed, `grasp the sink spout again` did it 3 of 5 times
6. `swivel the sink spout right` - S1 (20 of 22)
7. `swivel the sink spout left` - YOU (System1 7 of 21); stopped partway, `continue to swivel the sink spout left` finished it 2 of 61 times - finish it yourself instead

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

Other wordings System1 learned on this task: `swivel the sink spout`, `retract the arm from the faucet handle`, `release the sink faucet handle`, `grasp the sink faucet handle`, `push the sink spout to the left`, `push the sink spout to the right`, `swivel the sink spout to the left`, `swivel the sink spout to the right`, `maneuver the sink spout`, `retract the arm from the sink faucet handle`.
