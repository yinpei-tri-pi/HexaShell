<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 12 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (9 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the sink faucet handle` - S1-ONCE (System1 29 of 29)
2. `turn on the sink faucet handle` - S1-ONCE (System1 17 of 30)
3. `retract from the sink faucet handle` - S1-ONCE (System1 29 of 29)
4. `reach to the sink spout` - S1-ONCE (System1 29 of 29)
5. `grasp the sink spout` - S1-ONCE (System1 22 of 27)
6. `swivel the sink spout right` - S1-ONCE (System1 20 of 22)
7. `swivel the sink spout left` - S1-ONCE (System1 7 of 21)

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('reach to the sink faucet handle')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to reach to the sink faucet handle`; failed - `reach to the sink faucet handle again` (after putting things right); no better after that - do it yourself.

Steps 1, 2, 3, 4, 5, 6, 7 are on a control: no continue or again there - after System1's one try, check it chose the one the task names and that it took, else do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach to the sink faucet handle`, `reach to the sink spout`, `reach for the sink faucet handle`, `reach toward the sink spout`, `reach for the sink spout`, `reach towards the sink spout`, `reach toward the sink faucet handle`, `reach to the left side of the sink spout`
- grasp: `grasp the sink spout`, `grasp the sink faucet handle`
- pull: `pull the sink spout to the right`, `pull the sink spout to the left`, `slide the sink spout to the right`, `slide the sink spout to the left`, `slide the sink spout left`, `slide the sink spout right`, `slide the sink spout further right`, `pull the sink spout left`
- push: `push the sink spout to the left`, `push the sink spout to the right`, `push the sink spout right`, `push the sink faucet handle`, `push the sink spout left`, `push the sink faucet handle backward`, `push the faucet handle to turn on the water`, `push the sink spout`
- carry: `move to the sink spout`
- lower / release: `release the sink faucet handle`, `release the handle`
- turn: `turn on the sink faucet handle`, `turn the sink faucet handle`
- retract: `retract from the sink faucet handle`, `retract the arm from the faucet handle`, `retract the arm from the sink faucet handle`, `retract the arm from the handle`, `retract the arm`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
