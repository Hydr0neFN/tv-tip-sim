# tv-tip-sim

Will the TV fall over in an earthquake? This page shakes six ways of setting it up on a cabinet at the same time, so a suggestion from the family, a board under the TV and a rope, can be compared with the alternatives by watching. The interface is in Traditional Chinese.

![Six animated TVs after shaking: on its own feet, on a loose board and on the lowest pedestal stand it has fallen; board plus rope and the normal stand rocked; only the stand bolted to a wooden board stays still](docs/img/six-mounts.png)

*55 inch TV, intensity "6 弱" (the lower half of level 6), fifth floor or higher. Red means it fell.*

Open [index.html](index.html) in a browser. It is one file with no dependencies. Pick TV size, shaking intensity, floor and board stiffness, then press the red button. The advanced panel lets you enter your own foot depth, centre-of-mass height, board depth, stand base depth and shaking period.

## What the model says

What decides tipping is how far the pivot is from the centre of mass, horizontally compared with vertically. Weight alone does not.

![Line chart of the acceleration at which each mount starts to tip, against TV size: the bolted stand is far above the others, and the plain pedestal stand drops below the TV's own feet from 55 inches](docs/img/tipping-threshold.png)

- Bolting a pedestal stand to your own 18 mm board (the cabinet is not drilled) gives about three times the threshold of the TV on its feet at 55 inches: 0.87 g against 0.29 g.
- The board and rope idea does help, a little: 0.34 g with a thin plastic board. A board that bends pulls the pivot back in.
- A plain pedestal stand is wide from side to side, but it tips forwards. The TV hangs in front of the pole, so from 55 inches it does worse than the original feet. The model keeps the same 23 cm stand base for every size.

## How it works, and where it stops

A rigid block rocking about its front or rear edge, driven by a sine wave that ramps up, holds and dies out over 7 seconds. Masses and dimensions are estimates, and sliding of the whole set is not modelled. Rocking is chaotic, so two similar setups can end up opposite ways round; compare the g values on the cards, where higher is steadier.

Treat it as a way to see the mechanism. Measure your own TV and stand, and follow the maker's anti-tip instructions.

License: MIT
