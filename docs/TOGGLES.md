# The toggles

Each toggle's description in the patch file says what it does; this page is the overview.

## Burnout

Every file, PS2 and GameCube, has:

- Starting position: start 1st, 2nd, or 3rd on the grid instead of last, in Single Race and Grand Prix with three opponents. The opponents move to other slots too. Change it with the game shut down, then boot.

The PS2 files also have:

- Front end: play the attract demos to the end instead of cutting back to the title after a few seconds. The GameCube version already plays them to the end.

The NTSC-U and PAL files also have:

- Progression: unlock every car, track, and Grand Prix, Face Off, Survival, and the other locked extras (persists into your save if you save while it is on).

## Burnout 2: Point of Impact

### Which builds have which

| Build | Toggles |
|---|---|
| NTSC-U, Korea | the QoL toggles below |
| PAL, PAL reissue | the QoL toggles, plus the refresh-rate choice |
| NTSC-J | the QoL toggles except the text fixes, the km/h toggles (this build is metric already), Hardcore, and Boost rewards; plus a needle that matches its km/h dial, and thirty crash junctions |
| August 31 2002 prototype, NTSC-U | the QoL toggles, plus the Profile View fix |
| August 31 2002 prototype, PAL | the QoL toggles, plus the refresh-rate choice and the Profile View fix |
| August 5 2002 prototype | the QoL toggles except Plow through light traffic, Hardcore, and Boost rewards (and 9 of the English text fixes, since its texts differ); plus a separate save folder, the Profile View fix, a fix for the echoing nitrous sound, quiet engines on wrecked cars, the version text hidden, and the horn switching the police siren |
| July 29 2002 prototype | the QoL toggles except Plow through light traffic, Hardcore, and Boost rewards (and 9 of the English text fixes); plus Crash mode, Time Attack, Face Off, the two-player modes, and the Records menu restored, the Load/Save menu with its own save folder, the music restored, sound fixes, quiet engines on wrecked cars, the version text hidden, and the horn switching the police siren |
| July 27 2002 pre-Beta prototype | the same set as July 29, without the music fix |
| PAL demo | the main menu restored (Single Race, Time Attack, two-player races), 60 Hz, and the QoL toggles the disc can support: no unlock, locked-car opponents, police strobe, Pursuit markers, Crash-mode traffic, km/h needle, Plow through light traffic, Hardcore, or Boost rewards, and English text fixes only; plus quiet engines on wrecked cars |
| GameCube NTSC-U and PAL | the QoL toggles except Plow through light traffic (and its Crash-mode toggle) and the glow (the GameCube version draws none); the text fixes cover the English text; plus a fix that keeps every truck and trailer wheel. No km/h dial textures are published for Dolphin yet, so the km/h needle there sweeps the mph dial |

### The QoL toggles

- Developer cameras: top-down, low top-down, and free camera, each replacing the bumper camera.
- Progression: unlock everything and award every gold medal and trophy (persists into your save if you save while it is on).
- Front end: skip the startup logos; skip the press-Start screen; metric distances; play the attract demos to the end instead of cutting back to the title after a few seconds. PAL also gets *Refresh rate*: always 50 Hz or always 60 Hz, which skips the 50/60 Hz prompt.
- Speedometer: km/h digital speedometers; km/h needle, which requires the km/h dial textures (see [INSTALL.md](INSTALL.md)).
- HUD: hide the HUD, the checkpoint/start/finish markers, the chevrons and X signs at closed routes, flaming text, rival position markers, a wrecked rival's position marker, and pursuit markers.
- Audio: mute HUD cues; mute the countdown.
- Vehicle lights: car headlights and tail lights forced on or off.
- Visual: police lights without strobe. Remove motion blur: no faded copy of the previous picture laid over each new one, in the race and replay intros, at a boost start, in the crash camera, and in replays. Remove the glow (bloom): no glow around the brightest parts of the picture.
- Gameplay:
  - Disable the race timer (no time-out game over, no countdown on screen, no ticking).
  - Hardcore: a wreck is final in Single Race, Grand Prix, and Face-Off. The screen fades to black, the music stops until the results, and the race ends as *Wrecked*. RACE RESULTS shows *Fatal Crashes* (1 after the wreck that ended the race, 0 otherwise) in all five languages.
- Traffic density: none, sparse (up to 24 vehicles), or maximum (about twice as much traffic). Traffic vehicle types: one class (cars, taxis, vans, buses, trucks, buses and trucks, or every type on every road) or one vehicle (any of the six car models, two vans, three buses, two truck cabs, or a truck with one of six trailers). Crash mode keeps its own traffic unless you also enable *Also in Crash mode*.
- Truck trailers: every truck pulls a container (worth the most of any trailer in Crash mode, tied with the tanker), about one truck in nine runs without its trailer, or no truck pulls a trailer. These work in every mode, Crash included.
- Opponents: cars of any class; cars you have not unlocked; your own car.
- Weather: every race in its wet or alternate conditions, always dry, or rain on every track.
- Text: fixes typos and capitalization in the English text. On PAL it also fixes the French, German, Spanish, and Italian text, and translates English left in those languages (the game shows your console's language).
- Collisions:
  - Takedowns: a hard hit shunts an opponent, and if it then hits a wall or traffic within two and a half seconds, it is wrecked and counts as your takedown. Squeezing an opponent against a wall wrecks it too. A hit alone wrecks only with *Opponents take the full hit* on. On the prototypes and the PAL demo, each takedown shows TAKEDOWN!. July 29 and July 27 keep the earlier design: a hard enough hit wrecks the opponent outright. On GameCube, only the wall finish and the outright wreck are in.
  - Plow through light traffic: cars, taxis, and vans you hit, other than head-on, are wrecked instead of you, and you barely slow down. When too many wrecks are about, the oldest is cleared, so a car you plow always wrecks. A second toggle lets it work in Crash mode too, where each vehicle you plow counts toward the crash score.
  - Opponents take the full hit when you ram them, and with *Takedowns* a strong hit wrecks them outright. Opponents don't swerve away from you.
  - Boost rewards: a fifth of the bar and MAD LAD for each traffic car you wreck, a full bar and TAKEDOWN! for each takedown.
  - Drive through the walls behind chevron signs and X road blocks (track edges stay solid).
  - Remove the wrong-way wall: drive the course backward and turn around again. In two-player races the track still loads only ahead.
- Visual damage: body panels break off in every mode, as on the Pursuit suspect. Only the look changes. On the NTSC-U, Korea, PAL, NTSC-J, and August 31 builds, parts left lying behind you are cleared.

Takedowns are off in Pursuit, and light traffic in Crash mode unless you enable the Crash-mode toggle.

## Profile View fix (August 5 and August 31 prototypes)

These prototypes overflow two money figures on the Profile View page; retail builds don't have this bug. You need *Fixes > Profile View: fix the money figures* only when one of these holds for your profile:

- *Biggest Crash Damage* is $100,000,000 or more: stray characters appear after the figure.
- *Total Crash Damage* is between $100,000,000 and $999,999,999: opening Profile View freezes the controller until you reset.

Both figures are saved with the profile and only grow, so once you pass $100 million the problem stays. The fix keeps the $ sign on both figures.
