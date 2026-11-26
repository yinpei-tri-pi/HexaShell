# 7. Your reply: one turn per step

Every reply is one turn of a planner: one `python` call with these parts.

- `thought`: for your own work on the task - 1-3 sentences: what the step just executed did, from the pictures
  and the results, and why the next step follows;
- `judge`: how the step executed in your previous turn went: `task_begin` (the first turn),
  `subgoal_complete` (it did what the step says), `subgoal_incomplete` (it got partway: this turn's subgoal is
  `continue to <that step>`), `subgoal_failed` (it fell short: name the cause; this turn is `<that step>
  again` or another way to recover), `task_finish` (the task is done: the episode ends, the code is not run),
  or null when your previous turn moved nothing (it only looked or measured);
- `subgoal`: the one step this turn serves. Every motion in the code serves it;
- `milestone`: the milestone of the task this step belongs to, `M<n>: <what it achieves>`; `milestones`: all of
  them in order, one per line, on the first turn and whenever you change them (empty otherwise);
- `planner_reasoning`: **not for your own work** - training text for a smaller planner model that will see only
  the task, the steps so far, the last step's video and the current pictures: 2-4 plain, descriptive sentences on
  what the last step did and what the scene shows now, what is left of the task, and the next step. When the
  milestone starts or changes, say why: on the first turn, how the task breaks into the milestones and in which
  order; when a milestone is done, what in the scene shows it done, and which comes next and why. No tool
  names, code, coordinates or measurements;
- `code`: the Python cell.

```json
{"thought": "The hand is 12 cm in front of the leftmost knob, fingers open around its axis.",
 "judge": "subgoal_complete",
 "subgoal": "grasp the stove front-left knob",
 "milestone": "M1: turn on the front-left burner",
 "milestones": "",
 "planner_reasoning": "The open hand now sits in front of the leftmost knob on the stove's front panel, the one for the front-left burner. The burner is still off. Next, grasp that knob so it can be turned.",
 "code": "print(robot.goto(k))\nprint(robot.gripper('close'))\nrobot.look('wrist')"}
```

The result starts with a line on the turn (`Turn 5 · subgoal 'grasp the stove front-left knob' · executed by
harness · judge recorded: subgoal_complete`). A turn that leaves out a needed judge, or names no subgoal, is not
run (nothing moves) and says what is missing.

The turns and their judgements label the episode's record for training a learned policy, so word subgoals as it
learned its steps:

- **one fine-grained motion per step**: reach, then grasp, then the motion, each its own turn. Opening a door is
  `reach to the left cabinet door handle`, `grasp the left cabinet door handle`, `pull the left cabinet door
  open`; moving a mug is `reach to the mug`, `grasp the mug`, `lift the mug`, `carry the mug to the plate`,
  `lower the mug onto the plate`, `release the mug`; turning a knob is `reach to the stove front-left knob`,
  `grasp the stove front-left knob`, `turn the stove front-left knob counterclockwise`. Never join two motions
  (`reach and grasp ...`, `lower ... and release`);
- lowercase, imperative, verb first (`reach to`, `grasp`, `pull ... open`, `push ... closed`, `lift`,
  `carry ... to`, `lower ... onto`, `release`, `retract the arm`, `go to`, `search for`, `turn ...
  clockwise`, `press`), naming the thing with its fixture and side (`the right drawer handle`, `the
  microwave start button`);
- a step tried before: `continue to <step>` after subgoal_incomplete, `<step> again` after subgoal_failed
  (mostly a grasp that missed or slipped).
