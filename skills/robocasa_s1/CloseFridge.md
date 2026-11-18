<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 26 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (16 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the fridge door handle` - S1 (16 of 16)
2. `push the fridge door closed` - S1 (15 of 16)

For example:

```python
for step in ['reach to the fridge door handle',
             'push the fridge door closed']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
```

Other wordings System1 learned on this task: `push the right fridge door closed`, `push the left fridge door closed`, `reach to the left fridge door`, `reach to the right fridge door`, `reach to the fridge door`, `retract the arm from the right fridge door`, `reach to the right fridge door handle`, `retract the arm from the right door`, `reach to the left fridge door handle`, `retract from the right fridge door`.
