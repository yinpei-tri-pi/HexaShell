# AddLemonToFish
## Judging
- Done when the wedge lies on the plate itself, on bare plate beside the fish (resting on the fish
  or the rim fails), the fish still on the plate, the plate not pushed, and the hand lifted and
  backed well away, at once. Success came in the retract after the release (1 ep).
- One wording. A wedge on the floor is lost: the grasp point cannot go that low (1 ep).
## Flow
1. Priors: the wedge (pale yellow-green, measured 6-7 x 2-2.6 x 2.5 cm) at the front of a fridge
   shelf 1.42-1.44 m up, by the seam of the door pair, food behind it (2 eps). The fish plate is
   at the stools' edge of the dining counter, behind or beside you, up to ~3.6 m off (1 ep).
   'lemon wedge' found nothing (2 eps): point at it, `robot.measure(('left', (x, y)))`.
2. Plate first, doors shut, hand empty (as in GarnishPancake, 11 eps): turn the base 90 toward
   the open side, look, again if needed; `robot.to_world` on the plate and the dining counter's
   near end; plan the route; `robot.drive(to=(0, 0), heading=0)`. Searching with the wedge in hand
   cost a slip in one episode and the wedge in the other (2 eps).
3. Doors: System1 reach, grasp, pull for each door of the pair (4 of 4 opened, 2 eps). Open both:
   the wedge sits by the seam.
4. Stand square, 0.49-0.55 m behind the wedge, in line with it: one `robot.drive(to=...)`, 26
   steps (2 eps). Then System1 reach and grasp.
5. Read the Grip before anything moves: 2.6 cm held (1 ep); 0.6 cm was its tip pinched between the
   fingertips (wrist picture: a sliver) and it fell in the turns that followed (1 ep). Under ~1.5
   cm or "closed fully": open there (it drops back on the shelf), `grasp the lemon wedge again`.
   By hand (MakeIceLemonade): pitch 30-45, yaw within ~15 of `grip_yaw`, open, straight in to its
   2-view `.center`, 1.5 cm above `.on_z`, close.
6. System1 `lift the lemon wedge` also draws the hand ~30 cm back out of the fridge (2 eps). Keep
   that pose for the carry: no `home()`, no pitch change (homed, 1 of 10 kept it: MakeIceLemonade).
7. Back the base out straight: both backs stopped BLOCKED near the start pose (2 eps). Turn there
   only toward the side step 2 found free: +90 went (1 ep); -90 and a second 90 were BLOCKED by a
   counter and an open door, and the pinched wedge fell to the floor (2 eps).
8. The gap shrinks the whole way (2.6 to 1.0 cm in ~300 steps, both holds of 1 ep; ~5% per 10
   steps in MakeIceLemonade): no searching with it, fewest legs. Along the dining counter keep the
   hand out over its top, so a slip lands on the counter, not the floor (3.3 m in 2 drives, 185
   steps, 1 ep).
9. Place: the wedge over bare plate beside the fish, 1-2 cm above it; open; up 15 cm; System1
   `retract the arm from the plate`.
## Verified parameters
- System1 steps: a door 195-245 (reach, grasp, pull; 4 doors), the wedge 144-180 (2 eps).
## Common failures and fixes
- A drive refused as slipping, or a gap under ~1.5 cm: with a counter under the hand, lower the
  wedge onto it, open, rise 15 cm, measure, regrasp from above: pitch 90, yaw `grip_yaw`, down to
  `.on_z`, close: 2.6 cm (1 ep); then System1 `lift the lemon wedge`. No counter in reach: drive
  on as planned (24 of 35 got there in MakeIceLemonade).
## Typical step costs
- Horizon 2100. The success ended at 1301 (1 ep): doors by 456, wedge lifted 626, searching with it
  to 816, regrasp to 983, along the island to 1247. The failure lost the wedge at 755 (1 ep). Plan:
  plate ~150, doors ~450, wedge ~200, carry 300-450, place ~60: ~1300.
