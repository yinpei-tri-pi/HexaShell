# ClearFreezer
## Judging
- Done when all three named foods lie in the bowl, each touching the bowl itself (not only resting
  on the other foods), the bowl still on the counter, and the hand well away from all three, at
  once. A name given twice ("peach, and peach") is two of them.
- The freezer door starts open and does not matter: leave it open.
- A food on the floor is lost (the arm cannot reach it): all 13 failures of 30 eps ended so,
  none short of steps. The hold decides this task.
## Flow
1. The base starts facing the open freezer. The bowl is on the counter beside the fridge, often
   out of the start view: to the left in 20 of 30 eps, to the right in 8, twice on another
   counter (turn the base to find it). Measure it by words ('bowl'), else by pixel. Store the
   base pose as the freezer stance.
2. Each food by System1, one step a turn: reach (usually one `continue to`), grasp, lift out of
   the freezer (the lift also draws the hand out of the compartment).
3. Read the width after the grasp: 4 cm or more held through the lift 61 of 61 times, under
   ~2.5 cm (an edge of a flat steak, a broccoli stalk) 3 of 6. On such a pinch open the fingers
   and `grasp the X again`; a steak held across its width (~7 cm) came out (1 ep).
4. Drive to the bowl yourself, arm and hold as System1 left them: base square, about 0.5 m behind
   the bowl's centre, `robot.drive(to=(bx - 0.5, by), heading=0)` (0.5-0.65 m in the
   successes). If the open door's free edge sticks out between freezer and bowl, back out ~0.45 m
   first, slide, then drive forward: straight at it the drive is BLOCKED. Store this stance too.
5. System1: carry to the bowl (most stop short: one `continue to`), lower into the bowl, release,
   retract the arm from the bowl. Name a free spot in the words, about halfway from centre to rim:
   the far side first, then left, then right (`carry the lemon to the left side of the bowl`).
   After the third food's retract the task ends (17 of 17 successes).
6. Drive back to the freezer stance for the next food.
## Holding
- Leave the hold to System1 from its grasp to its release: do not ease or re-grip it (3 eps).
- A grasp of your own (a recovery) closes with `robot.gripper('close')`, never `'light'` here,
  whatever the general advice on soft food says. After a light hold of yours System1's next
  lift, carry or lower opened the fingers 10 of 14 times (2 more slipped), and 2 light holds
  slid out in a drive: that put a food on the floor in 7 of the 13 failures. After 'close' none
  opened (2).
## Verified parameters
- System1 per step (17 successes): 25-90 steps each; a continue of the reach or carry 30-75.
## Common failures and fixes
- Lift dropped the food back on the shelf (6 of 89 lifts): `reach for the X` and `grasp the X
  again` by System1, or reach and close yourself with 'close', then give System1 the lift.
- Lowered over another food: a short move of your own to a free part of the floor, then release.
- Third food resting on the others, no success (1 earlier ep): `reach to the X in the bowl`,
  `grasp the X in the bowl`, `release the X at the back of the bowl`, retract.
- A food on the floor: place the others and finish; no reach test found a way.
## Typical step costs
- Horizon 3600. Successes 1000-2200 (17 eps): a food 350-750, its two drives 70-260 of it.
