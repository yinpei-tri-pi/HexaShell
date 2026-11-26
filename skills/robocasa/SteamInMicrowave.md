# SteamInMicrowave
## Judging
- Done when the vegetable is in the bowl, the bowl wholly inside, the door fully shut and the
  microwave on. 25 of 26 successes ended at the Start press with the door shut; in 1, Start was
  pressed with the door a little open, and it ended when the door was pushed fully home.
- A press with no ending: the fingers stopped short of the key (4 eps, 6-9 presses each), or
  the door is not fully shut. The dial is not needed.
## Flow
1. Priors: bowl beside the sink; the microwave 1.5-4.5 m off, door hinged on the LEFT and wide
   open, keypad right of it; some sit high over a cooktop, but a hood over a stove is not one
   (the bowl went over the burners, 1 ep). System1's search ended at another appliance in about
   1 ep in 3: then drive yourself, backing ~0.3 m off a counter before turning (else BLOCKED).
2. Approach square to the opening, right of the open door, which juts about half a metre out on
   the left. BLOCKED near it with the bowl held: back off, do not push on.
3. Door (you), from its outer side. After the insert drive back ~0.2 m and round the free edge
   (~0.25 m clear) to 0-0.3 m left of the hinge line, 0.7-0.9 m back, before System1's reach to
   the door (from in front of the cavity that reach left the arm stretched and the push was
   refused, 2 eps). Hinge: `robot.to_world` on the door's hinge edge. Closed fingers on the outer
   face near the free edge, handle height; `robot.arc(hinge, 35, axis='z')` (+ closes it), then
   `robot.drive(turn=40, about=hinge[:2])` or a second arc until BLOCKED at the frame (about a
   dozen eps each). Check it flush (step table).
4. Start (you): read the keys in a zoomed wrist picture: Start or Start/Pause against Stop or
   Cancel/Off, on either side of the row - go by the label. Base square to the panel ~0.5 m back;
   closed fingers 3-5 cm in front of the key's middle (`to_world` on it), then straight in to
   1.5-2 cm past its face, speed ~0.1. Stopped short ("touches something"): it hit the dial,
   handle or frame - change one real thing: roll 90 (fingers one above the other: 9 of 24 final
   presses, and it took at once in 2 eps after 5-6 level presses), from a little below at pitch
   15-25, or the base squared again. One press repeated never took (1 ep, ~500 steps).
## Verified parameters
- `robot.rim_pick(bowl)`, the base facing it ~0.6 m from its middle: held 30 of 30 (scripted),
  and after two System1 misses (1 ep). Keep its pitch and roll while it is held; never
  home() with it (2 eps).
- Vegetable by hand: pitch 90, yaw = grip_yaw; let go 3-5 cm over the bowl's middle (9 of 10 eps).
## Common failures and fixes
- A bowl on the floor is lost (2 eps). Do not park the loaded bowl to clear something else: an
  open oven door under a high microwave was out of reach anyway, and System1's re-grasp of the
  parked bowl dropped it (1 ep). If parked: square in front of the base, picked up by rim_pick.
- Door swung shut on the bowl (5 eps): set the bowl down, open the door, pick it again (~700
  steps, 1 ep).
## Typical step costs
- Horizon 2100. Successes ended at 1009-1733 (26 eps); medians: vegetable ~290, bowl ~130,
  finding the microwave ~235, insert ~190, door ~300 (up to 590), Start ~100 (up to 460).
