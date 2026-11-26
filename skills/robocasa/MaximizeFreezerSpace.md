# MaximizeFreezerSpace
## Judging
- Done when the two named foods rest on the target rack, the two already there still rest on it
  (all four wholly behind its front edge), and the freezer door is fully shut, at once.
- Read the variant: "from the second highest rack and move them to the highest rack" = up; "from
  the highest rack ... to the second highest rack" = down. The foods named first move; those
  "where the ... are located" stay. Don't knock those off.
- Still running when: a moved food sits on the front lip or came back out with the fingers, or
  the door shows a gap. A food on the floor is out of reach: lost (1 ep).
## Flow
1. Priors (2 eps): the base starts facing the fridge; the freezer is its left tall compartment,
   door open to the left; the foods 0.55-0.65 m ahead, 0.2-0.35 m left; food bottoms ~1.41 m on
   the highest rack, ~1.12 on the second. Horizon 1650 is tight: one look and a few
   `robot.to_world`, no scouting.
2. `robot.drive(forward=0.10, left=0.18)` to face the opening squarely (1 ep, 23 steps).
3. Each food by System1: reach, grasp, lift (it also draws the food out), carry to the target
   rack, lower onto it, release on it, retract the arm from it. Clean, a food took ~360 steps
   (lemon, drumstick: 2 eps). 2 of 4 lifts dropped the food straight back onto its rack.
4. Dropped back: recover by hand, no `home()`. Bring the open hand into the opening at the food's
   height first, under the rack above (a high approach BLOCKED on its front edge, 1 ep), then
   straight in to the middle of a thin squash, pitch ~38, yaw = the base heading;
   `robot.gripper('light')` (3.1 cm held); `robot.goto(by=(-0.016, 0, 0.04))`; then out level,
   through the middle of the opening, clear of the door bins (one BLOCKED there: shifted 10 cm
   toward the free side, out). ~150 steps, then System1's carry went on (1 ep).
5. A food against the compartment's side wall (broccoli): pinches on its stalk (2.9, 4.7 cm)
   narrowed as the wrist met the wall or a door bin on the way out; three drops, the last to the
   floor, ~700 steps lost (1 ep). Grasp the body, pull straight out along the opening's middle,
   no wrist turns on the way.
6. Before the retract look at the wrist picture: once the drumstick followed the open fingers out
   (1 ep). Then regrasp it light, carry it back in by hand, `robot.gripper('open')`,
   `robot.wait(8)`, look, retract (~220 steps).
7. Door: back the base ~0.35 m, then slide until it is outside the door's free edge
   (`robot.to_world` on it; it stood 0.45-0.5 m left of the start, 2 eps); System1 `reach to the
   freezer door handle`, `push the freezer door closed`: shut, 107 steps (1 ep). From in front of
   the opening the door stopped on the base's front corner, two pushes short (1 ep).
## Verified parameters
- System1 (2 eps): reach 77-142 steps (once its budget, then one `continue to` and a short goto by
  hand), grasp 32-56 (holds 3.3-5.7 cm), lift 26-48, carry 43-58, lower 38-61 (once a
  `continue to`), release 38-43, retract 32-64.
## Common failures and fixes
- The arm pressed on the closed fridge door or the freezer's edge on wide approaches and homes
  (BLOCKED, 1 ep): back the base 0.1-0.15 m, then move the hand.
- The door begun with 348 steps left, base in the swing: out of steps, door open (1 ep).
## Typical step costs
- Horizon 1650. Success 1486 (1 ep): first food 756 (its recovery ~150 in it), second ~340 plus
  a ~220 fix, door 170. Plan: two foods ~750 clean, door ~250, the rest for one recovery.
