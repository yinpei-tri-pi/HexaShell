# RecycleStackedYogurt

## Judging
- Done when the middle-sized container sits on the largest and the smallest on the middle one,
  each resting on the one below near its centre, upright, and the hand well away from all three,
  at once. It ended during the retract after the last release (2 eps).
- Order: middle onto largest first, then smallest onto middle. Tell them by measured width, not
  colour (colours repeat): the largest is a wide tub, the others cups 7.6 and ~5 cm wide (2 eps).
- Still running: a container lying on its side on the one below (1 ep), off-centre, or the hand
  still close.

## Flow
1. Priors: all three on the dining counter in front of you, 0.45-0.56 m ahead, within ~0.3 m of
   each other (2 eps); the counter top at 0.92 or 1.20 m. No drive needed.
2. Measure all three (`robot.measure` by pointing); note each lid's centre (`robot.to_world`).
3. Grasp the middle cup yourself, from the side, under its lid's lip: System1's grasps from
   above closed on the lip (3.7, 4.6 cm) and let go at the lift 2 of 2, and hand descents from
   above stopped on the lip or on the big tub's overhang (2 eps). Pick a side clear of the
   others; yaw pointing at the cup; pre-pose 10 cm back along that direction and 2 cm higher,
   pitch 10-14, `grip='open'`; straight in to its centre, grasp point 2-4 cm below its measured
   top; `robot.gripper('close')`. Held 3 of 3 (7.7, 7.7 and 5.4 cm, 2 eps); the "nearly fully
   open" note on 7.7 cm was a good hold. The small cup: System1's grasp held once (5.1 cm) and
   pinched 3.0 cm once (2 eps); well under its width, open and take it the same way.
4. System1: `lift the middle yogurt container`, then `carry the middle yogurt container to the
   large yogurt container` (one `continue to`).
5. Centre and lower by hand: all 4 carries ended off-centre, up to 7 cm, and System1's lowers
   stalled 2-5 cm high or slid 6 cm sideways (3 of 3). From where it stopped: `robot.goto` by
   the offset between the two lid centres, the held cup's bottom 2-3 cm above the lower lid, at
   the grasp's pitch and yaw; then straight down 2-3 cm, same angles (7-25 steps).
6. Before letting go, look from the side: the held cup must stand level. System1 `release the
   middle yogurt container`, `retract the arm from the yogurt containers`.
7. The smallest onto the middle one the same way; last `retract the arm from the stacked yogurt
   containers`.

## Verified parameters
- Side grasps: ep2 middle at yaw 48 from its right, 2.6 cm under its top; small at yaw 70, 1.8 cm
  under; ep1 middle from the front at pitch 10 (a level approach hit a joint limit), ~4 cm under.
- Released 1-2 cm above the lower lid, the cup level: all 4 stood (2 eps).

## Common failures and fixes
- Tipped stack (1 ep, ~320 steps): System1's carry and lower had raised the pitch from 10 to
  29-39 degrees, the cup leaned in the fingers and lay on its side once released. Bring the pitch
  back to the grasp pitch first. Righting it: base 0.17 m closer, pitch 90 across its body behind
  the lid, close (6.4 cm), lift 6 cm, then pitch 13 at the same yaw stood it up.
- System1's reach went to the small cup when told the larger dark one (1 ep): check which one
  the hand is at; your own side approach avoids it.

## Typical step costs
- Horizon 2100. 1075 and 1317 (2 eps, ~320 of them on the tipped cup). Per cup: grasp by hand
  ~90-110, lift ~40, carry with a continue 90-110, centre and lower 20-40, release and retract
  ~80. Plan ~450 per cup, ~950 in all.
