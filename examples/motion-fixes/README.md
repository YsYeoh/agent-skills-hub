# 5 motion fixes: live demos

One page per fix in `MOTION-FIXES.md` (Cheap vs Premium, same design, only motion changes). Each page has Cheap / Premium / Replay controls over the same markup and a readout measured in the browser.

- [Never linear](never-linear.html): Never linear. Use ease-out instead, a fast start and a soft stop.
- [Stagger lists](stagger-lists.html): Stagger lists. Do not drop everything at once. A few milliseconds apart is enough.
- [Buttons need a press](press-feedback.html): Buttons need a press. Scale down on tap, then spring back. No feedback feels dead.
- [Keep it short](keep-it-short.html): Keep it short. 200 to 300 milliseconds. Not a full second.
- [Open menus from the button](menu-from-button.html): Open menus from the button you tapped. The menu grows out of its button, not from the centre of the screen.

No images, no external requests, no build step. Open by double-click or serve the `examples/` folder locally.
