<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 4 of 30 of our episodes.
System1 was not trained on this task: its steps here are ones it learned on other tasks.

Steps in System1's words, in the order that worked most often in our runs (1 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the jam` - S1 (few tries seen)
2. `grasp the jam` - S1 (6 of 6)
3. `carry the jam to the digital scale` - S1 (few tries seen)
4. `lower the jam onto the digital scale` - S1 (as part of 'lower the jam onto the digital scale and release': few tries seen)
5. `release the jam` - S1 (as part of 'lower the jam onto the digital scale and release': few tries seen)
6. `retract the arm from the digital scale` - S1 (20 of 20)
7. `reach to the right cabinet door` - S1 (8 of 9)
8. `push the right cabinet door closed` - S1 (9 of 9)
9. `retract the arm from the right cabinet door` - S1 (7 of 7)
10. `reach to the left cabinet door` - S1 (8 of 9)
11. `push the left cabinet door closed` - YOU (System1 4 of 9); stopped partway, `continue to push the left cabinet door closed` finished it 1 of 11 times - finish it yourself instead

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('reach to the jam')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to reach to the jam`; failed - `reach to the jam again` (after putting things right); no better after that - do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach to the right cabinet door handle`, `reach to the left cabinet door handle`, `reach to the left cabinet door`, `reach to the right cabinet door`, `reach for the left cabinet door`, `reach for the right cabinet door`, `reach for the right cabinet door handle`, `reach for the left cabinet door handle`
- grasp: `grasp the right cabinet door handle`, `grasp the left cabinet door handle`, `grasp the fish on the digital scale`, `grasp the drumstick on the digital scale`, `grasp the steak on the digital scale`, `grasp the jam`, `grasp the jam jar`, `grasp the honey bottle`
- pull: `pull the right cabinet door open`, `pull the left cabinet door open`, `pull the right cabinet door closed`, `pull the left cabinet door closed`, `pull the left cabinet door wider`, `pull the left cabinet door wider open`, `pull the left cabinet door handle`, `open the left cabinet door`
- push: `push the left cabinet door closed`, `push the right cabinet door closed`, `push the left cabinet door the rest of the way open`, `push the right cabinet door the rest of the way open`, `close the left cabinet door`, `close the right cabinet door`, `push the left cabinet door fully closed`, `push the right cabinet door`
- lift: `lift the steak off the digital scale`, `lift the fish off the digital scale`, `lift the chicken drumstick off the digital scale`, `lift the fish from the digital scale`, `lift the yogurt`
- carry: `move to the right cabinet door`, `move to the left cabinet door`, `carry the steak to the digital scale`, `carry the fish to the digital scale`, `carry the chicken drumstick to the digital scale`, `carry the fish to the digital scale on the counter`, `carry the steak to the digital scale on the counter`, `carry the drumstick to the digital scale`
- lower / release: `release the steak onto the digital scale`, `release the fish onto the digital scale`, `release the chicken drumstick onto the digital scale`, `release the fish onto the digital scale on the counter`, `release the chicken drumstick on the digital scale`, `release the steak on the digital scale`, `lower the chicken drumstick to the digital scale`, `lower the fish to the digital scale on the counter`
- turn: `turn to face the digital scale`
- retract: `retract the arm from the right cabinet door`, `retract the arm from the left cabinet door`, `retract the arm from the digital scale`, `retract from the right cabinet door`, `retract from the left cabinet door`, `retract the arm from the digital scale on the counter`, `retract the arm away from the left cabinet door`, `retract the drumstick from the digital scale`
- navigate: `go to the digital scale on the counter`, `search for the digital scale on the counter`, `go to the left cabinet door`, `go to the right cabinet door`, `search for the left cabinet door`, `search for the right cabinet door`, `reposition the base to the digital scale`, `reposition the base to the right cabinet door`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
