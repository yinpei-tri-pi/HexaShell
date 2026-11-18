<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 15 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (3 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `search for the shelves` - S1 (few tries seen)
2. `go to the shelves` - S1 (few tries seen); stopped partway, `continue to go to the shelves` finished it 0 of 4 times - finish it yourself instead

For example:

```python
for step in ['search for the shelves',
             'go to the shelves']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
```

Other wordings System1 learned on this task: `retract the arm`, `go to the stove`, `search for the stove`, `go to the fridge`, `search for the fridge`, `search for the sink`, `go to the sink`, `go to the toaster oven on the counter`, `go to the dishwasher`, `go to the coffee machine on the counter`.
