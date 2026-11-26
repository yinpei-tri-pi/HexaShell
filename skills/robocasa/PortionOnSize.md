# PortionOnSize

## Judging
- Done when the SMALLER bowl stands on the dining counter right beside the small plate with one
  appetizer (fruit, cheese, bread or a croissant), the LARGER bowl right beside the big plate with
  a cooked food and a meat, both upright on the counter itself (not on a plate), and the hand well
  away from both bowls, at once. It fired as the hand backed off the last bowl touched (1 ep).
- "Beside" is along the counter edge, the bowl's centre as far from the edge as its plate's
  centre: a small bowl 7 cm deeper than its plate did not count; slid level with it, ~13 cm to the
  side, rims overlapping a little, it did. The large one 3 cm nearer the edge and 25 cm to the
  side counted (1 ep). Each bowl only has to be beside its own plate.

## Flow
1. Priors: you start facing an open double-door wall cabinet, both bowls side by side on its
   shelf ~0.5 m above the counter, 0.55 m ahead (2 eps). Measure both: about 16-17 vs 24-26 cm.
2. The dining counter is 4.4-6 m away (2 eps). The plates are at its edge in front of two stools,
   0.65 m apart: stand on the stool side (from the other side they were ~1.2 m across, 1 ep).
3. Bowl: S1 reach and grasp the near rim: 3 of 4 reaches right at once, every grasp held (2 eps).
   Once S1's reach ran out of budget at the cabinet wall; by hand: `robot.to_world` on the near
   lip, `robot.goto(lip, pitch=15, yaw=0, roll=90, grip='open')`, then S1's grasp held (pitch 40
   was BLOCKED twice there, 1 ep).
4. First trip: dining counter not in the start pictures: S1 `search for the appetizer plate on the
   dining counter`. S1's runs to it reached it in 1 ep (77 steps, 2.4 m) but went twice to a counter
   without plates in the other (~120 steps, then ~110 of own turns). Check that the stools and both
   plates are in view, else turn the base yourself (back off a counter first: a turn beside one was
   BLOCKED, 1 ep).
5. Write down both plates' centres (`robot.to_world` on their middles) and the legs you drive:
   `robot.drive(to=(x, y), heading=h)`, few and long, ending square to the edge, the base 0.6-0.75 m
   behind the plate (4 placements), the stools in between. Drive back by the same legs; the start
   pose `robot.drive(to=(0, 0), heading=0)` faces the cabinet. Skip searches on later trips.
6. Place: S1 carry, then lower (1 of 4 reached the counter at once, 2 needed a `continue to`, one
   stopped midway between the plates, 2 eps). BEFORE `release`, `robot.measure` the held bowl and
   its plate: along the heading (square to the edge) their centres within ~2 cm; sideways, the rims
   0-4 cm apart. Fix it with `robot.goto(by=(dx, dy, 0))` while holding, then release.
7. Retract up and back, well clear of the bowl. Then the other bowl the same way.

## Verified parameters
- S1's rim grasps on the shelf: pitch 35-41, roll 42-50; holds of 1.7-4.6 cm narrowed 0.5-2.1 cm
  over the lift and the trips, and none fell (4 bowls, 2 eps).
- A bowl already set down, slid on the counter by its rim hold with `robot.goto(by=(-0.063,
  0.055, 0.004))`, stayed upright (1 ep).

## Common failures and fixes
- Budget out right after the second release, its retract unfinished (1 ep): S1's search went
  twice to the wrong counter, each trip took a 5-6 leg detour round the counter's far end
  (490-600 steps), and the cabinet reach cost ~220. Plan the route once.
- Re-grasping a placed bowl to fix it cost ~220 steps (1 ep): check before letting go.

## Typical step costs
- Horizon 2700. 1 ep succeeded at 1805. Bowl pick 150-185 (3 bowls), a trip 280-330 near or
  490-780 far (6 trips), place and retract 140-200 (4 bowls). Plan ~1700; with far trips ~2400,
  nothing to spare.
