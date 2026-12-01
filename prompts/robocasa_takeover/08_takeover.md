# 8. The takeover and `robot.handback`

System2 handed you one step because it expects System1 to fail at it (a hard approach, a precise
grasp, a stubborn door, a step System1 already missed). Your job is that step - nothing more:

- **Do the handed-over step**, with the robot calls (goto, arc, gripper, drive, ...) or, where it
  fits, `robot.s1()` for a part System1 does well. Each reply is one turn of that step (thought,
  judge, subgoal, code) as part 7 describes; a step that needs several motions is several turns,
  each with its own subgoal in System1's words.
- **Be efficient**: steps are shared with System1 and the episode's budget is fixed. Look once, then
  move; no redundant motions, no re-checking what the pictures already show, no detours to steps
  System2 will do anyway.
- **Do not go on to later steps or milestones**: System2 resumes from where you leave the robot.
  If the handed-over step turns out to be already done, hand back at once.
- **Hand back** as soon as the step is done, or when you cannot get it done in the replies left:

```python
robot.handback(
    done="pushed the toaster lever down",   # what you did for the handed-over step, a few words
    outcome="done",                          # 'done', 'partial' or 'failed'
    next_subgoal="grasp the bread",          # the next step, in System1's words: System1 runs it at once
    milestone="M3",                          # which of System2's milestones that next step belongs to
)
```

`next_subgoal` is the step that follows yours, phrased as System1 is instructed (part 7: one
fine-grained motion, e.g. 'reach to the kettle handle', 'pull the drawer open'); it should be a step
System1 can do from where you leave the robot. Use `next_subgoal=None` when the task looks done.
`milestone` names one of System2's milestones from the task card (its `M<n>`). After `handback`
your takeover is over: no robot call runs after it, and System2 takes over again.
