# skills/robocasa_s1/

How to give each RoboCasa task's steps to System1 (our subgoal-conditioned pi0.5 policy, `robot.s1`), appended
to the task card when `s1` is on (`first`, `guide` or `explore`), before the task's own notes
(`skills/robocasa/<Task>.md`). One file per task:

- a step table: each step in System1's words (one fine-grained motion each: reach, grasp, pull, lift, carry,
  lower, release, retract ...), who does it ("System1", "System1, often needs one `continue to`",
  "System1, check closely", "System1 once, then you" for knobs, buttons, faucets and switches, "you"), and
  what to check after it;
- what to do when a step goes wrong (`continue to <step>`, `<step> again`, or by hand);
- one example cell (one System1 step per cell, then look);
- other wordings System1 learned for the task's things.

There are no numbers in them; the numbers behind each file are in `stats/<Task>.json` (not shown to the
model). `hints/<Task>.md` are hand-written hints for a task from the failures of earlier episodes (rack out first,
door open fully, ...); they follow the step table on the card, and the generator never touches them. The general part on System1 is `prompts/robocasa/07_s1.s1.md`.

## How they are made and improved

The files are written by `scripts/s1_skills.py` from System1's training subgoals (wordings, usual order), a
System2+System1 evaluation (the order that worked, first numbers), and - once they exist - our own rounds,
whose numbers replace the older ones for every step with 3 or more System1 tries. A round:

1. Run episodes on the learning seeds of `pretrain50` (0-9; validation 10-19, never the test seeds), with
   `HEXASHELL_ROBOCASA_SPLIT=pretrain50`, in one or more arms:
   - `s1=explore`: every step to System1 once, also those given to the model, so that every mark gets tried;
   - `s1=first`: as the notes say; `s1=guide`: the notes only advise;
   - `subgoal_labels=yes` (no System1): the harness alone, its steps named the same way, for comparison.

   ```bash
   export HEXASHELL_ENV=config/env.learn.sh   # env.sh with HEXASHELL_ROBOCASA_SPLIT=pretrain50
   SETS="skills=yes ... s1=explore" python3 scripts/bench_pool.py NAME 1,2 2   # logs/NAME.todo: "robocasa TASK SEED"
   ```
2. One row per step: `python3 scripts/s1_steps.py results/NAME [...] --out NAME_steps.jsonl` (who moved, steps,
   replies, tokens, and what came next: moved on, continued, retried, taken over). It also prints success,
   replies and tokens per task and arm.
3. Read the failures and the retries in the records (cells.jsonl, the S1Run lines, the pictures): a wrong
   check text, a misleading note or a tool problem shows up there, not in the numbers.
4. Regenerate: `python3 scripts/s1_skills.py --episodes S2_RUN --vocab ... --sequences ... --rounds
   NAME_steps.jsonl [...]`, look at the diff of the tables, and keep only changes the rounds support.
5. Check on the validation seeds with `s1=first` before using the notes for an evaluation.

A step's mark comes from System1's first tries at it: done at once, or done after one `continue to` /
`again` by System1 ("often needs one `continue to`"), else "you". Pick-and-place steps are pooled over the
moved thing (`carry X to the cabinet`). Knobs, buttons, faucet handles, switches, levers and timers get at
most one System1 try ("System1 once, then you"), or none where it nearly always failed: System1 cannot tell
which one the task means. Tries cut short by a model-set step cap are left out (the cap is no longer offered).

Rounds so far (4 atomic tasks: CloseFridge, PickPlaceCounterToCabinet, PickPlaceDrawerToCounter,
CoffeeSetupMug; seeds 0-2): learn1 (all arms; System1 calls capped by the model, set aside), learn2 (`first`,
`guide`), learn3 (`explore`).

The tables of the 108 pretrain tasks (see `skills/README.md`) were drafted by `scripts/s1_skills.py`. It used
System1's training sequences (no System2 evaluation exists for them) and, as `--rounds`, the per-step rows of their
two pilot episodes each. The drafts were then edited by hand: the step order this task needs, missing steps, check
texts, and "who" marks where the pilot or the A/B showed System1 failing a step every time.
