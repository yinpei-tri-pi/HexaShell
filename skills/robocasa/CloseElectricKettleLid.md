# CloseElectricKettleLid

## Judging
- Done when the lid lies flat and shut on the kettle's mouth; the episode ends then. Nearly shut
  does not count.
- It starts standing up on its hinge at the handle end of the mouth. Left nearly upright it swings
  back open: push it over in one go, right down.

## Flow
1. Priors: the kettle is on the counter about 0.3 m ahead, the top of the raised lid ~1.2 m up; no
   drive needed (2 eps).
2. `reach to the kettle lid` (System1, 60-76 steps): the open hand ended at the lid's top, on its
   outer face (the side away from the mouth), pitch 66-70 (2 eps). Look: the hand must be behind
   the lid, not over the open mouth.
3. `push the kettle lid closed` (System1): shut in 42 steps in 1 of 2. In the other it judged
   itself done after 47 steps with the lid still up beside the fingers; `push the kettle lid
   closed again` shut it in 18 (2 eps). Judge by the picture, not by System1's 'done'.
4. Still up after the retry (untested): push it yourself, closed hand on the lid's outer face a few
   cm under its top edge, along its swing (over the mouth, then down) in 3-4 cm `robot.goto(by=...)`
   legs, a look after each, until it lies flat.

## Common failures and fixes
- A push judged done with the lid still standing (1 ep): one `again`, then by hand.
- Do not hook the handle or the body: the kettle can lift off its base (TurnOnElectricKettle,
  untested).

## Typical step costs
- Horizon 300. 102 and 141 steps (2 eps): reach 60-76, push 42-47, second push 18.
