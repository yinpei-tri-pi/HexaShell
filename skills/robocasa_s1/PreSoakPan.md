<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 25 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (4 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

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
11. `reach for the sink faucet handle` - S1-ONCE (System1 20 of 20)
12. `grasp the sink faucet handle` - S1-ONCE (System1 24 of 26)
13. `turn on the sink faucet handle` - S1-ONCE (System1 21 of 30)

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('reach to the pan')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to reach to the pan`; failed - `reach to the pan again` (after putting things right); no better after that - do it yourself.

Steps 11, 12, 13 are on a control: no continue or again there - after System1's one try, check it chose the one the task names and that it took, else do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach to the sink faucet handle`, `reach for the pan`, `reach for the sponge`, `reach for the sink faucet handle`, `reach to the sponge`, `reach to the pan`, `reach toward the sink faucet handle`, `reach toward the pan`
- grasp: `grasp the sponge`, `grasp the pan`, `grasp the sink faucet handle`, `grasp the pan handle`
- push: `push the sink faucet handle to turn on the water`, `push the sink spout to swivel it`, `push the sink spout`
- lift: `lift the pan`, `lift the sponge`
- carry: `carry the pan to the sink`, `carry the sponge to the sink`, `carry the sponge to the pan in the sink`, `carry the pan into the sink`, `carry the sponge onto the pan in the sink`, `carry the sponge into the sink over the pan`, `move to the sink faucet handle`
- lower / release: `release the pan into the sink`, `release the sponge onto the pan`, `release the pan`, `lower the pan into the sink`, `release the sponge`, `release the sponge into the sink`, `release the sponge onto the pan in the sink`, `lower the sponge into the sink`
- turn: `turn on the sink faucet handle`
- retract: `retract the arm from the sink`, `retract the arm from the sponge`, `retract the arm`, `retract the arm from the pan`, `retract from the sink`, `retract the arm from the faucet`, `retract from the sink faucet handle`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
