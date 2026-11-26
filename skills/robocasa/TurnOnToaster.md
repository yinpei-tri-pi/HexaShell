# TurnOnToaster

## Judging
- Done when the lever is pushed right down to the bottom and stays there, the slice sinking into
  its slot; the episode ends then (2 eps). A toaster with two levers: push the one of the half the
  slice stands in.
- Still running after a push: the lever did not reach the bottom, or the hand pushed beside it.

## Flow
1. Priors: the toaster stands ahead; the lever is a small tab on its front face above a round dial,
   0.42-0.53 m ahead of the base and 1.07-1.09 m up (2 eps).
2. `L = robot.to_world(...)` on the tab's top in the wrist picture and in a side camera: they
   agreed within 0.6 cm (2 eps).
3. Reach yourself: System1's reach stopped short both times, the closed hand 7-14 cm short of the
   tab and 8-11 cm above it (2 eps). The pose that worked (2 eps): closed hand 2 cm over the tab's
   top at pitch 71-74, yaw 14-19, roll 1-15, e.g. `robot.goto(L.xyz, by=(0, 0, 0.02), pitch=72,
   yaw=15, roll=10, grip='close')`. A wrist look: the fingertips just over the tab, not the dial.
4. `push the toaster lever down` (System1 once): it went down and held in 26-35 steps (2 eps).
5. Not down (untested): press it yourself from 2 cm over the tab, `robot.goto(by=(0, 0, -0.07))`,
   then look at the slice. Not from straight above (pitch 90): the hand's body met the toaster's
   top before the lever went down (GetToastedBread, 1 ep).

## Common failures and fixes
- System1's reach looks done but ends short (2 eps): always measure the tab and check.

## Typical step costs
- Horizon 300. 85 and 88 steps (2 eps): System1 reach 39-40 and your fix 14-19, push 26-35. Plan:
  measure 0, your reach ~50, push ~35, a hand press if needed ~30.
