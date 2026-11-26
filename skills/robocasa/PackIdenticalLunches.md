# PackIdenticalLunches
## Judging
- Done when each box holds exactly one named vegetable and one named meat, both well inside it
  (on another item or across both boxes fails), all let go and the hand well away, at once.
- Never two of a kind in one box - nothing else matters: the first vegetable and the first meat
  go into whichever box System1 brings them to, and either of a pair will do. Carrying one
  across to the box named cost 30-100 steps for nothing (9 eps).
- A food on the floor is lost, and with it the task (4 eps, all meats).
## Flow
1. System1 does every step of the table (median 1 turn of your own in 25 successes). Yours are
   for the cases below.
2. A gap narrowing a few mm at each step is usual: meats lost 1.5-2.5 cm on the way in 9
   carries, 8 went in. Do not set a food down for that: such regrasps cost ~450 steps (2 eps)
   and one ended in a weaker hold that fell.
3. A drumstick closed on its thin bone end (about 2 cm) let go 2 of 5 times, once at the retract
   onto the floor. While it still lies on the shelf: open, move the open hand a few cm along it
   onto the thick part (`robot.goto(by=...)`), close, then System1 retracts (1 ep).
4. A grasp of your own that System1 carries on: `robot.gripper('close')`, not `'light'` (of 6
   light holds handed over, System1 opened one at once and lost one on its drive).
5. A centimetre or more lost in one step means it is sliding out (let go on the next step,
   1 ep): put it down at once - into a box without that kind if you are at the boxes, else on the
   nearest counter - and grasp it again (untested).
6. The open fridge door can block the aisle: System1's `search for` / `go to` ran out its budget
   there (3 eps). After one `continue to`, drive yourself in short straight legs, turning only
   0.6+ m back from the fridge (nearer, turns pushed doors shut in earlier runs). Note
   `state()`'s base and heading at the fridge and at the boxes once they work, and drive back to
   them (~800 steps to find the way, 190 to repeat it, 1 ep).
7. Do not push a fridge door in to get past: it swung shut later, reopening took System1's whole
   budget and the steps ran out (1 ep). If you must, first take the other foods out.
## Verified parameters
- By hand on a shelf: from the front, pitch 15-45 (90 under the shelf above is BLOCKED), yaw
  near 0, across the thick part, `'close'`, back straight out before turning (1 ep); turned
  sideways it took 20 turns (1 ep). Fallen on a counter or the robot's base: from above, pitch
  90-125 (2 eps).
## Common failures and fixes
- Floor drops: at System1's retract from the fridge, on its drives (one with no narrowing
  before), on its carry over the boxes (4 eps). Points 2-5.
## Typical step costs
- Horizon 3900. Successes 1801-3717, median ~2250 (25 eps), ~550 a food. A regrasp ~450; a
  blocked route by the fridge 800-1600 (2 eps).
