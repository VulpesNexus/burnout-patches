# The toggles

Each toggle's description in its file says what it does; this page is the overview.

## Burnout

Every file, on PS2, GameCube, and Xbox, has:

- Starting position: start 1st, 2nd, or 3rd on the grid instead of last, in Single Race and Grand Prix with three opponents. The opponents move to other slots too. On PS2 it takes effect from the next race; to turn it off, untick it, and restart the game. On GameCube and Xbox, set it before booting.

The PS2 files also have:

- Front end: play the attract demos to the end instead of cutting back to the title after a few seconds.

The retail PS2 files (NTSC-U, PAL, and NTSC-J), and the GameCube and Xbox files, also have:

- Progression: unlock every car, track, and Grand Prix, Face Off, Survival, and the other locked extras (persists into your save if you save while it is on). The two PS2 demo discs have no locks to open.

## Burnout 2: Point of Impact

### Which builds have which

| Build | Toggles |
|---|---|
| NTSC-U, Korea | the QoL toggles below |
| PAL, PAL reissue | the QoL toggles, plus the refresh-rate choice |
| NTSC-J | the QoL toggles except the text fixes and the km/h toggles (this build is metric already); plus a needle that matches its km/h dial, and thirty crash junctions |
| August 31 2002 prototype, NTSC-U | the QoL toggles, plus the Profile View fix |
| August 31 2002 prototype, PAL | the QoL toggles, plus the refresh-rate choice and the Profile View fix |
| August 5 2002 prototype | the QoL toggles (with 9 fewer English text fixes, since its texts differ); plus a separate save folder, the Profile View fix, a fix for the echoing nitrous sound, quiet engines on wrecked cars, the version text hidden, and the horn switching the police siren |
| July 29 2002 prototype | the QoL toggles (with 9 fewer English text fixes); plus Crash mode, Time Attack, Face Off, the two-player modes, and the Records menu restored, the Load/Save menu with its own save folder, the music restored, sound fixes, quiet engines on wrecked cars, the version text hidden, and the horn switching the police siren |
| July 27 2002 pre-Beta prototype | the same set as July 29, without the music fix |
| PAL demo | the main menu restored (Single Race, Time Attack, two-player races), 60 Hz, and the QoL toggles the disc can support: no unlock, locked-car opponents, police strobe, Pursuit markers, Crash-mode traffic, Traffic checking in Crash mode, or km/h needle, and English text fixes only; plus quiet engines on wrecked cars |
| GameCube NTSC-U and PAL | the QoL toggles except the glow (the GameCube version draws none); the text fixes cover the English text. For the km/h needle, install the km/h dial textures (see [INSTALL.md](INSTALL.md)) |
| Xbox NTSC-U and PAL | the QoL toggles except the glow (the Xbox version has none); the text fixes cover the English text. Traffic density's maximum is a cap of 254 vehicles with four times the spawning. No km/h dial textures exist for Xbox, so the km/h needle there sweeps the mph dial |

### The QoL toggles

- Skip the disc check (Xbox only, for xemu): the game no longer checks the disc's authentication at start-up, which xemu does not answer. Without it, a disc image that has not been edited before does not start in xemu, on any region.
- Developer cameras: top-down, low top-down, and free camera, each replacing the bumper camera.
- Progression: unlock everything and award every gold medal and trophy (persists into your save if you save while it is on).
- Front end: skip the startup logos; skip the press-Start screen; metric distances; play the attract demos to the end instead of cutting back to the title after a few seconds (on GameCube, the demos replay their finish instead, so each one plays to its last frame exactly as recorded); no attract demos when the title screen or menus are left idle. PAL also gets *Refresh rate*: always 50 Hz or always 60 Hz, which skips the 50/60 Hz prompt.
- Speedometer: digital speedometers in km/h; needle for the km/h dial textures, which requires those textures (see [INSTALL.md](INSTALL.md)).
- HUD: hide the HUD, the checkpoint/start/finish markers, the chevrons and X signs at closed routes, flaming text, rival position markers, a wrecked rival's position marker, and pursuit markers.
- Audio: mute HUD cues; mute the countdown.
- Vehicle lights: car headlights and tail lights forced on or off.
- Visual: police lights without strobe. Remove motion blur: no faded copy of the previous picture laid over each new one, in the race and replay intros, at a boost start, in the crash camera, and in replays. Remove the glow (bloom): no glow around the brightest parts of the picture. Remove street light glows: street lights lose their glow, even at night.
- Gameplay:
  - Disable the race timer (no time-out game over, no countdown on screen, no ticking).
  - Hardcore: a wreck is final in Single Race, Grand Prix, and Face-Off. The screen fades to black, the music stops until the results, and the race ends as *Wrecked*. RACE RESULTS shows *Fatal Crashes* (1 after the wreck that ended the race, 0 otherwise) in all five languages.
  - The game's AI drives your car: the game's own AI steers and drives, as it does after you cross the finish line, so you can watch a race. Your pad does nothing while it is on.
- Traffic density: none, sparse (up to 24 vehicles), or maximum (about twice as much traffic). Traffic vehicle types: one class (cars, taxis, vans, buses, trucks, buses and trucks, or every type on every road) or one vehicle (any of the six car models, two vans, three buses, two truck cabs, or a truck with one of six trailers). Crash mode keeps its own traffic unless you also enable *Also in Crash mode*.
- Keep every truck and trailer wheel: trucks and trailers keep all their wheels when many are on screen at once, as the forced truck traffic toggles make them.
- Truck trailers: every truck pulls a container (worth the most of any trailer in Crash mode, tied with the tanker), about one truck in nine runs without its trailer, or no truck pulls a trailer. These work in every mode, Crash included.
- Weather: every race in its wet or alternate conditions, always dry, or rain on every track.
- Text: fixes typos and capitalization in the English text. On PAL it also fixes the French, German, Spanish, and Italian text, and translates English left in those languages (the game shows your console's language).
- Collisions:
  - Takedowns: a hard hit shunts an opponent: it loses its steering for two and a half seconds, and if it hits a wall or traffic in that time, it is wrecked and counts as your takedown. Squeezing an opponent against a wall wrecks it too. A hit alone wrecks only with *Opponents take the full hit* on. On the prototypes and the PAL demo, each takedown shows TAKEDOWN!. July 29 and July 27 keep the earlier design: a hard enough hit wrecks the opponent outright.
  - Traffic checking, formerly *Plow through light traffic* (its title on Xbox): cars, taxis, and vans you hit, other than head-on, are wrecked instead of you, and you barely slow down. Your car keeps its speed, height, and heading. When too many wrecks are about, the oldest is cleared, so a car you check always wrecks. Wrecks' loose panels are freed with them. On PS2 and GameCube, a wrecked opponent you drive into is pushed aside the same way. A second toggle lets it work in Crash mode too, where each vehicle you check counts toward the crash score.
  - Opponents take the full hit when you ram them, and with *Takedowns* a strong hit wrecks them outright. Opponents don't swerve away from you.
  - Boost rewards: a fifth of the bar and CHECK for each traffic car you check, a full bar and TAKEDOWN! for each takedown. On PS2 and GameCube, each car you check and each opponent you take down also adds its crash value to your score, and checks count in the near-miss chain, which then reads CHECK with the chain's count. On Xbox the toggle keeps its former title, *Boost rewards: TAKEDOWN! and MAD LAD*, shows MAD LAD, and adds nothing to the score.
  - Traffic contacts do not spin you out: brushing or rear-ending traffic no longer throws your car into a spin; the slowdown and the push stay.
  - Opponents recover from spins: an opponent spun without wrecking straightens out within a moment.
  - Drive through the walls behind chevron signs and X road blocks (track edges stay solid).
  - Remove the wrong-way wall: drive the course backward and turn around again. In two-player races the track still loads only ahead.
- Visual damage: body panels break off in every mode, as on the Pursuit suspect. Only the look changes. On the NTSC-U, Korea, PAL, NTSC-J, and August 31 builds, and on GameCube, parts left lying behind you are cleared.
- Force the race car (enable one): you drive the chosen car in every single-player mode, whatever the car page shows. Cop Car's horn button works the siren.
- Opponents: cars of any class; cars you have not unlocked; your own car.
- Debug: the AI rival debug overlay, Criterion's leftover readout for the first computer-driven rival.

Takedowns are off in Pursuit, and light traffic in Crash mode unless you enable the Crash-mode toggle.

## Profile View fix (August 5 and August 31 prototypes)

These prototypes overflow two money figures on the Profile View page; retail builds don't have this bug. You need *Fixes > Profile View: fix the money figures* only when one of these holds for your profile:

- *Biggest Crash Damage* is $100,000,000 or more: stray characters appear after the figure.
- *Total Crash Damage* is between $100,000,000 and $999,999,999: opening Profile View freezes the controller until you reset.

Both figures are saved with the profile and only grow, so once you pass $100 million the problem stays. The fix keeps the $ sign on both figures.
