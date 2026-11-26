# PlaceFoodInBowls

## Judging
- Done when both bowls stand on the counter below the cabinet, each named food lies in a
  different bowl (either way round), let go, and the hand is well away from both foods. It fired
  as the hand rose from the last food (2 eps).
- One wording, two foods named. Release each food over its bowl's middle, low: on the rim or
  half out does not count. Both foods in one bowl does not count.
- Still running: a food on the counter or on a rim, a bowl still held or on the shelf, or the
  hand still at a food.

## Flow
1. Priors: you start in front of an open upper cabinet; its doors are already open. Two bowls
   stand side by side on its shelf (~1.42 m), measured 22-24 cm across, 6.5-11 cm tall; the two
   foods and one more thing lie on the counter below, 0.25-0.45 m ahead (2 eps).
2. Bowls, all System1: reach, grasp (a rim pinch), lift, carry to the counter, lower, release,
   retract went through at once for 4 of 4 bowls (2 eps). A sideways drive of 0.18 m toward the
   second bowl first helped (1 ep); none was needed (1 ep).
3. Before each release, check the bowl is over bare counter with a gap to every food (naming a
   food in the carry, `... to the counter beside the pear`, put it next to that food, 4 of 4): a
   bowl set against the squash came to rest tilted over it (1 ep); with a rim right beside the
   pear, 4 descents onto it stopped short or BLOCKED (1 ep, ~230 steps lost).
4. Foods: `reach to the pear` by System1 is fine (3 of 3). But all three foods that System1
   grasped fell out on its lift or carry (2 eps; one landed in a bowl by luck). Grasp them
   yourself: point-measure the food (`robot.measure(('wrist', (x, y)))`), pitch 90, yaw =
   `grip_yaw`, open, 6-7 cm above it, down to ~2 cm below its top (low food: its `on_z`),
   `robot.gripper('light')`, then lift 11-14 cm yourself with `robot.goto` (2 of 2 held).
5. Carry: `carry the mango to the left bowl` by System1 kept a light hold (1 of 1), or your own
   `goto` over the bowl's middle at the lift height (1 ep). Lower until the food is just below the
   rim, release, retract. The other food to the other bowl the same way.

## Verified parameters
- Light holds that reached the bowl: mango and pear closed at 5.8 cm, eased to 4.8 (2 eps).
- Bowl rim pinches 1.8-2.9 cm held from the shelf to the counter (4 bowls, 2 eps).

## Common failures and fixes
- After System1's grasps: pear 3.7 cm narrowed to 3.0 on the lift and dropped on the carry;
  mango 2.7 cm: System1 opened during its lift; hotdog bun 5.7 cm: dropped on the carry (2 eps).
- System1's `lift the pear` after your light grasp closed the fingers fully and dropped it
  (1 ep): lift a light hold yourself.
- Descents onto a food next to a bowl's rim stopped 1-3 cm high (3 tries): a base move 0.15 m
  back and 0.13 m toward it put it straight ahead; the next vertical descent got 2 cm below its
  top (1 ep).

## Typical step costs
- Horizon 2550; successes used 1232 and 1379 (2 eps): both bowls 680-730, each food 220-430;
  a dropped food cost 60-390 more. Aim for ~1300.
