# Test coverage

Every toggle in the published files and where it has been seen working, as of December 12, 2026.

An interactive table of the same, with every toggle on every build and console: [Patch coverage](https://claude.ai/artifact/TWCDYuCvuLsrQqribGiaNH). This page is the authoritative list.

- **Played by hand:** played with the toggle on and found working. *Build not recorded* marks a hand test whose build was not noted.
- **Seen in scripted runs only:** a scripted emulator run showed the toggle's effect, on screen or in the game's state. It has not been played by hand.
- **Not run:** the toggle has not been run on that build. Its addresses were located in that build's executable and checked against the original instructions, as for every toggle.

## Burnout 2: Point of Impact (PS2)

Builds: NTSC-U, Korea, PAL, PAL reissue, NTSC-J, Aug 31 NTSC-U, Aug 31 PAL, Aug 5, July 29, July 27, PAL demo. *Aug 31*, *Aug 5*, *July 29*, and *July 27* are the 2002 prototypes.

| Toggle | Played by hand | Seen in scripted runs only | Not run | Notes |
|---|---|---|---|---|
| Text > Fix typos and capitalization |  | NTSC-U | the other 6 | Two of the fixed strings seen |
| Developer cameras (enable one) > Top-down (replaces bumper camera) | Aug 31 NTSC-U |  | the other 10 |  |
| Developer cameras (enable one) > Low top-down (replaces bumper camera) | Aug 31 NTSC-U |  | the other 10 |  |
| Developer cameras (enable one) > Free camera (replaces bumper camera) | Aug 31 NTSC-U |  | the other 10 |  |
| Progression > Unlock everything and award all medals | Aug 31 NTSC-U | NTSC-U, Korea, PAL, PAL reissue, NTSC-J, Aug 31 PAL | Aug 5, July 29, July 27 | The medals and trophies were added after the hand test |
| Front end > Skip the startup logos |  | NTSC-U, Aug 31 PAL, Aug 5, July 29, July 27 | the other 6 |  |
| Front end > Skip the press-Start screen | July 29, July 27 | NTSC-U, Korea, PAL, PAL reissue, NTSC-J, Aug 31 NTSC-U, Aug 31 PAL, Aug 5, PAL demo |  |  |
| Front end > Force metric distances (km) | Aug 31 NTSC-U | NTSC-U, Korea, PAL, PAL reissue, Aug 31 PAL | the other 4 |  |
| Front end > Play attract demos to the end |  | NTSC-U, Korea, PAL, PAL reissue, NTSC-J, Aug 31 NTSC-U, Aug 31 PAL | the other 4 |  |
| Front end > No attract demos when idle |  | NTSC-U | the other 10 | NTSC-U: controlled title and main-menu idle waits; normal input resumes navigation |
| Speedometer > Digital speedometers in km/h | Aug 31 NTSC-U | NTSC-U, Korea, PAL, PAL reissue, Aug 31 PAL, Aug 5, July 29, July 27 | PAL demo | On Aug 5, July 29, and July 27, the *kph* label only |
| Speedometer > Needle for the km/h dial textures |  | NTSC-U | the other 8 |  |
| HUD > Hide the HUD |  | NTSC-U, Korea, PAL, PAL reissue, NTSC-J, Aug 31 NTSC-U, Aug 31 PAL, Aug 5, July 29, July 27, PAL demo |  |  |
| HUD > Hide checkpoint, start, and finish markers |  | NTSC-U, Korea, PAL, PAL reissue, NTSC-J, Aug 31 NTSC-U, Aug 31 PAL, Aug 5, July 29, July 27, PAL demo |  |  |
| HUD > Hide the chevrons and X signs at closed routes |  | NTSC-U | the other 10 |  |
| HUD > Hide flaming message text | Aug 31 NTSC-U | NTSC-U, PAL, Aug 5, July 29 | the other 6 |  |
| HUD > Hide rival position markers |  | NTSC-U, Korea, PAL, PAL reissue, NTSC-J, Aug 31 NTSC-U, Aug 31 PAL, Aug 5, July 29, July 27, PAL demo |  |  |
| HUD > Hide a wrecked rival's position marker | build not recorded | NTSC-U | the other 10 |  |
| HUD > Hide pursuit markers | Aug 31 NTSC-U | NTSC-U, Korea, PAL, PAL reissue, Aug 31 PAL | the other 4 |  |
| Audio > Mute HUD sound cues | Aug 31 NTSC-U |  | the other 10 | The Pursuit health chime was added after the hand test |
| Audio > Mute the race countdown and timer voice | Aug 31 NTSC-U | NTSC-U, Korea, PAL, PAL reissue, NTSC-J, Aug 31 PAL | the other 4 |  |
| Vehicle lights (enable one) > Always on |  | NTSC-U, Korea, PAL, PAL reissue, NTSC-J, Aug 31 NTSC-U, Aug 31 PAL, July 29, July 27 | Aug 5, PAL demo |  |
| Vehicle lights (enable one) > Always off |  | NTSC-U | the other 10 |  |
| Visual > Stop police lights strobing | Aug 31 NTSC-U | NTSC-U, Korea, PAL, PAL reissue, Aug 31 PAL | the other 4 |  |
| Visual > Remove motion blur |  | NTSC-U, Korea, PAL, PAL reissue, NTSC-J, Aug 31 NTSC-U, Aug 31 PAL, Aug 5, July 29, July 27, PAL demo |  |  |
| Visual > Remove the glow (bloom) |  | NTSC-U, Korea, PAL, PAL reissue, Aug 31 NTSC-U, Aug 31 PAL, Aug 5, July 29, July 27, PAL demo | NTSC-J |  |
| Visual > Remove street light glows |  | NTSC-U | the other 10 |  |
| Gameplay > Disable the race timer | PAL demo | NTSC-U, Korea, PAL, PAL reissue, NTSC-J, Aug 31 NTSC-U, Aug 31 PAL, Aug 5, July 29, July 27 |  | Changed after the hand test |
| Gameplay > Hardcore: a wreck is final |  | NTSC-U, Korea, PAL, PAL reissue, NTSC-J, Aug 31 NTSC-U, Aug 31 PAL, Aug 5, July 29, July 27, PAL demo |  | PAL in French, German, Italian, and Spanish; the music pause, added on November 28, was run on NTSC-U |
| Gameplay > The game's AI drives your car |  | Aug 5, July 29, July 27, PAL demo | the other 7 |  |
| Collisions > Takedowns | Aug 31 NTSC-U, Aug 5, build not recorded | NTSC-U, Korea, PAL, PAL reissue, NTSC-J, Aug 31 PAL, July 29, July 27, PAL demo |  | Reworked on November 28 on every build but July 29 and July 27 (wrecks by wall, traffic, or squeeze). On the prototypes and the demo it now shows TAKEDOWN! |
| Collisions > Traffic checking: hit light traffic out of your way | NTSC-U, Aug 31 NTSC-U, build not recorded | PAL, NTSC-J, Aug 31 PAL, Aug 5, July 29, July 27, PAL demo | Korea, PAL reissue | Freeing the oldest wreck was added after the hand tests and run on NTSC-U. The release of loose panels, which stopped a jump of the player's car, was run on the prototypes; retail runs showed no jump either way, which cannot rule one out. Pushing wrecked opponents aside, and making each wreck under the player's own race slot, were added after the hand tests and run on NTSC-U |
| Collisions > Traffic checking also in Crash mode |  | NTSC-U, Korea, PAL, PAL reissue, Aug 31 NTSC-U, Aug 31 PAL | the other 4 |  |
| Collisions > Opponents take the full hit | build not recorded | NTSC-U, Korea, PAL, PAL reissue, NTSC-J, Aug 31 NTSC-U, Aug 31 PAL, Aug 5, July 29, July 27, PAL demo |  | The outright wreck with Takedowns was added on November 28 and run on NTSC-U |
| Collisions > Opponents do not swerve away from you |  |  | all 11 |  |
| Collisions > Boost rewards: TAKEDOWN! and CHECK | build not recorded | NTSC-U, Korea, PAL, PAL reissue, NTSC-J, Aug 31 NTSC-U, Aug 31 PAL, Aug 5, July 29, July 27, PAL demo |  | The crash values, the checks in the near-miss chain, and CHECK (formerly MAD LAD) were added after the hand test and run on NTSC-U, PAL, Aug 5, July 29, July 27, and the PAL demo |
| Collisions > Traffic contacts do not spin you out |  |  | all 11 | How it feels was not measured |
| Collisions > Opponents recover from spins |  | NTSC-U, PAL | the other 9 | How it feels was not measured; the forced-spin test failed |
| Collisions > Drive through chevron and X walls |  | NTSC-U | the other 10 |  |
| Collisions > Remove the wrong-way wall | NTSC-U | PAL, Aug 5, July 29, July 27, PAL demo | the other 5 |  |
| Visual damage > Panels break off in every mode | build not recorded | NTSC-U, PAL, Aug 5, July 29, July 27, PAL demo | the other 5 | Changed after the hand tests; clearing the parts left behind (NTSC-U and PAL families only) was run on NTSC-U |
| Force the race car (enable one) > Compact |  |  | all 10 |  |
| Force the race car (enable one) > SUV |  |  | all 10 |  |
| Force the race car (enable one) > Coupe |  |  | all 10 |  |
| Force the race car (enable one) > Pickup |  |  | all 10 |  |
| Force the race car (enable one) > Sport |  |  | all 10 |  |
| Force the race car (enable one) > Roadster |  |  | all 10 |  |
| Force the race car (enable one) > Muscle |  |  | all 10 |  |
| Force the race car (enable one) > Hot Rod |  | July 29 | the other 9 |  |
| Force the race car (enable one) > Cop Car |  |  | all 10 |  |
| Force the race car (enable one) > Oval Racer |  |  | all 10 |  |
| Force the race car (enable one) > Classic |  | July 27 | the other 9 |  |
| Force the race car (enable one) > Japanese Muscle |  |  | all 11 |  |
| Force the race car (enable one) > Gangster |  |  | all 10 |  |
| Force the race car (enable one) > Supercar |  | Aug 5 | the other 9 |  |
| Force the race car (enable one) > Custom Compact |  |  | all 11 |  |
| Force the race car (enable one) > Custom Sport |  |  | all 10 |  |
| Force the race car (enable one) > Custom SUV |  |  | all 10 |  |
| Force the race car (enable one) > Custom Coupe |  |  | all 11 |  |
| Force the race car (enable one) > Custom Pickup |  |  | all 10 |  |
| Force the race car (enable one) > Custom Roadster |  |  | all 10 |  |
| Force the race car (enable one) > Custom Muscle |  | PAL demo | the other 10 |  |
| Force the race car (enable one) > Driver's Ed |  |  | all 10 |  |
| Opponents > Opponents drive cars of any class |  | July 29 | the other 10 |  |
| Opponents > Opponents may drive cars you have not unlocked |  |  | all 10 |  |
| Opponents > Opponents drive your car |  | NTSC-U, Korea, PAL, PAL reissue, NTSC-J, Aug 31 NTSC-U, Aug 31 PAL, Aug 5, July 29, July 27, PAL demo |  |  |
| Debug > AI rival debug overlay |  | Korea, PAL, NTSC-J, Aug 31 NTSC-U, Aug 31 PAL, Aug 5, July 29, July 27, PAL demo | NTSC-U, PAL reissue |  |
| Weather (enable one) > Every race in its wet or alternate conditions |  |  | all 11 |  |
| Weather (enable one) > Always dry |  |  | all 11 |  |
| Weather (enable one) > Rain on every track |  | NTSC-U, Korea, PAL, PAL reissue, NTSC-J, Aug 31 NTSC-U, Aug 31 PAL, Aug 5, July 29, July 27, PAL demo |  |  |
| Traffic density (enable one) > None |  | NTSC-U | the other 10 |  |
| Traffic density (enable one) > Sparse (up to 24 vehicles) |  | NTSC-U | the other 10 |  |
| Traffic density (enable one) > Maximum (about twice as much traffic) |  | NTSC-U, Korea, PAL, PAL reissue, NTSC-J, Aug 31 NTSC-U, Aug 31 PAL, Aug 5 | July 29, July 27, PAL demo |  |
| Traffic vehicle types (enable one) > Cars only |  | NTSC-U, NTSC-J | the other 9 |  |
| Traffic vehicle types (enable one) > Taxis only |  |  | all 11 |  |
| Traffic vehicle types (enable one) > Vans only |  |  | all 11 |  |
| Traffic vehicle types (enable one) > Buses only |  | NTSC-U | the other 10 |  |
| Traffic vehicle types (enable one) > Trucks only |  | NTSC-U, Korea, PAL, PAL reissue, NTSC-J, Aug 31 NTSC-U, Aug 31 PAL | the other 4 |  |
| Traffic vehicle types (enable one) > Buses and trucks only |  |  | all 11 |  |
| Traffic vehicle types (enable one) > Every type on every road |  | NTSC-U | the other 10 |  |
| Traffic vehicle types (enable one) > Compact cars only |  |  | all 11 |  |
| Traffic vehicle types (enable one) > Estate cars only |  |  | all 11 |  |
| Traffic vehicle types (enable one) > Sports cars only |  |  | all 11 |  |
| Traffic vehicle types (enable one) > People carriers only |  |  | all 11 |  |
| Traffic vehicle types (enable one) > Pickups only |  |  | all 11 |  |
| Traffic vehicle types (enable one) > SUVs only |  |  | all 11 |  |
| Traffic vehicle types (enable one) > Utility vans only |  |  | all 11 |  |
| Traffic vehicle types (enable one) > Soft-drinks vans only |  |  | all 11 |  |
| Traffic vehicle types (enable one) > Town buses only |  |  | all 11 |  |
| Traffic vehicle types (enable one) > Standard buses only |  |  | all 11 |  |
| Traffic vehicle types (enable one) > Airport buses only |  | NTSC-U | the other 10 |  |
| Traffic vehicle types (enable one) > Truck cab 1 only |  |  | all 11 |  |
| Traffic vehicle types (enable one) > Truck cab 2 only |  |  | all 11 |  |
| Traffic vehicle types (enable one) > Trucks with a cable-drum trailer only |  |  | all 11 |  |
| Traffic vehicle types (enable one) > Trucks with a container trailer only |  |  | all 11 |  |
| Traffic vehicle types (enable one) > Trucks with a flatbed trailer only |  |  | all 11 |  |
| Traffic vehicle types (enable one) > Trucks with a pipe trailer only |  |  | all 11 |  |
| Traffic vehicle types (enable one) > Trucks with a tanker trailer only |  |  | all 11 |  |
| Traffic vehicle types (enable one) > Trucks with a tarpaulin trailer only |  |  | all 11 |  |
| Traffic vehicle types > Also in Crash mode |  | NTSC-U, Korea, PAL, PAL reissue, NTSC-J, Aug 31 NTSC-U, Aug 31 PAL | Aug 5, July 29, July 27 |  |
| Traffic vehicle types > Keep every truck and trailer wheel |  | NTSC-U, Korea, PAL, PAL reissue, NTSC-J, Aug 31 NTSC-U, Aug 31 PAL, Aug 5, July 29, July 27, PAL demo |  |  |
| Truck trailers (enable one) > Every truck pulls a container |  | NTSC-U, Korea, PAL, PAL reissue, NTSC-J, Aug 31 NTSC-U, Aug 31 PAL | the other 4 |  |
| Truck trailers (enable one) > Some trucks run without a trailer |  | NTSC-U | the other 10 |  |
| Truck trailers (enable one) > All trucks run without a trailer |  | NTSC-U, Korea, PAL, PAL reissue, NTSC-J, Aug 31 NTSC-U, Aug 31 PAL | the other 4 |  |
| Text > Fix typos, capitalization, and untranslated text |  | PAL | PAL reissue, Aug 31 PAL | One Italian and one German string seen |
| Refresh rate (enable one) > Always 50 Hz (skips the prompt) |  | PAL, PAL reissue, Aug 31 PAL |  |  |
| Refresh rate (enable one) > Always 60 Hz (skips the prompt) |  | PAL, PAL reissue, Aug 31 PAL |  |  |
| Speedometer > Needle matches the km/h dial |  | NTSC-J |  |  |
| Crash mode > Thirty crash junctions | NTSC-J |  |  |  |
| Fixes > Profile View: fix the money figures |  | Aug 31 NTSC-U | Aug 31 PAL, Aug 5 | The Total Crash Damage row was not reached |
| Fixes > Separate save folder |  |  | Aug 5 |  |
| Fixes > Fix the nitrous sound echoing |  |  | Aug 5 |  |
| Fixes > Wrecked cars' engines go quiet | build not recorded | Aug 5, July 29 | July 27, PAL demo | Scripted runs: the player's own wreck only |
| HUD > Hide the version text |  | Aug 5, July 29, July 27 |  |  |
| Audio > Horn button switches the police siren | build not recorded | Aug 5, July 29, July 27 |  |  |
| Front end > Restore the Memory Card (Load/Save) menu entry |  | July 29 | July 27 |  |
| Crash mode > Single Player | July 29 | July 27 |  | On July 27, the menu entry only |
| Fixes > Fix July 29 sound bugs |  | July 29 |  | The Restart, skid, and post-race chime fixes were added on November 28 and run |
| Fixes > Restore the music | July 29 |  |  |  |
| Front end > Restore the Records menu |  |  | all 2 |  |
| Audio > Classic and Gangster opponents use the Hot Rod engine sound |  |  | all 2 |  |
| Audio > Car horns: no truck air horns on cars |  |  | all 2 |  |
| Audio > No turbo blow-off hiss |  |  | all 2 |  |
| Single Player > Restore Time Attack and Face Off |  | July 29, July 27 |  | The menu entries only |
| Multi Player > Restore two-player Race, Face Off and Pursuit |  |  | all 2 |  |
| Fixes > Fix July 27 sound bugs | July 27 |  |  | The pause-menu, Restart, and post-race chime parts were added after the hand test; the last two have not been run |
| Front end > Restore the main menu | PAL demo |  |  |  |
| Refresh rate (enable one) > Always 60 Hz |  |  | PAL demo |  |

## Burnout 2: Point of Impact (GameCube)

Builds: NTSC-U (`GB4E51`) and PAL (`GB4P51`).

| Toggle | Played by hand | Seen in scripted runs only | Not run | Notes |
|---|---|---|---|---|
| Text > Fix typos and capitalization |  |  | all 2 |  |
| Developer cameras (enable one) > Top-down (replaces bumper camera) |  | NTSC-U, PAL |  |  |
| Developer cameras (enable one) > Low top-down (replaces bumper camera) |  | PAL | NTSC-U |  |
| Developer cameras (enable one) > Free camera (replaces bumper camera) |  | PAL | NTSC-U |  |
| Progression > Unlock everything and award all medals | NTSC-U |  | PAL |  |
| Front end > Skip the startup logos |  | NTSC-U | PAL |  |
| Front end > Skip the press-Start screen |  |  | all 2 |  |
| Front end > Force metric distances (km) |  | NTSC-U | PAL |  |
| Front end > Attract demos replay their finish |  | NTSC-U, PAL |  |  |
| Front end > No attract demos when idle |  | NTSC-U | PAL | NTSC-U: controlled title and main-menu idle waits; normal input resumes navigation |
| Speedometer > Digital speedometers in km/h |  | NTSC-U, PAL |  |  |
| Speedometer > Needle for the km/h dial textures |  | NTSC-U, PAL |  |  |
| HUD > Hide the HUD |  | NTSC-U, PAL |  |  |
| HUD > Hide checkpoint, start, and finish markers |  | NTSC-U | PAL |  |
| HUD > Hide the chevrons and X signs at closed routes |  | NTSC-U, PAL |  |  |
| HUD > Hide flaming message text |  |  | all 2 |  |
| HUD > Hide rival position markers |  |  | all 2 |  |
| HUD > Hide a wrecked rival's position marker |  | NTSC-U | PAL |  |
| HUD > Hide pursuit markers |  |  | all 2 |  |
| Audio > Mute HUD sound cues |  |  | all 2 |  |
| Audio > Mute the race countdown and timer voice | NTSC-U |  | PAL |  |
| Vehicle lights (enable one) > Always on |  | NTSC-U, PAL |  |  |
| Vehicle lights (enable one) > Always off |  |  | all 2 |  |
| Visual > Stop police lights strobing |  |  | all 2 |  |
| Visual > Remove motion blur |  | NTSC-U, PAL |  |  |
| Visual > Remove street light glows |  | NTSC-U, PAL |  |  |
| Gameplay > Disable the race timer |  | NTSC-U, PAL |  |  |
| Gameplay > Hardcore: a wreck is final |  | NTSC-U, PAL |  | In English; the music pause, added on November 28, was run |
| Gameplay > The game's AI drives your car |  | NTSC-U | PAL |  |
| Collisions > Takedowns | NTSC-U | PAL |  | Changed on November 28: a hit alone no longer wrecks, and the steering loss, traffic, and squeeze were added (all run, on NTSC-U with opponents placed by the test) |
| Collisions > Traffic checking: hit light traffic out of your way |  | NTSC-U, PAL |  | Runs in the debugger's code room, PS2's later version since November 30; the release of loose panels was run, and no wreck vanished in 22 plows on NTSC-U and 23 on PAL |
| Collisions > Traffic checking also in Crash mode |  | NTSC-U, PAL |  |  |
| Collisions > Opponents take the full hit |  | NTSC-U | PAL | With Takedowns, a strong hit wrecks outright (added November 28, run) |
| Collisions > Opponents do not swerve away from you | NTSC-U |  | PAL |  |
| Collisions > Boost rewards: TAKEDOWN! and CHECK |  | NTSC-U, PAL |  | The TAKEDOWN! half was changed after the hand test; the award line (MAD LAD, now CHECK) and the score part were added later |
| Collisions > Traffic contacts do not spin you out |  | NTSC-U | PAL |  |
| Collisions > Opponents recover from spins |  |  | all 2 | Not shown: in 12 placements no stock opponent spun out without crashing |
| Collisions > Drive through chevron and X walls |  |  | all 2 |  |
| Collisions > Remove the wrong-way wall |  |  | all 2 |  |
| Visual damage > Panels break off in every mode |  | NTSC-U, PAL |  |  |
| Force the race car (enable one) > Compact |  |  | all 2 |  |
| Force the race car (enable one) > SUV |  |  | all 2 |  |
| Force the race car (enable one) > Coupe |  |  | all 2 |  |
| Force the race car (enable one) > Pickup |  |  | all 2 |  |
| Force the race car (enable one) > Sport |  |  | all 2 |  |
| Force the race car (enable one) > Roadster |  |  | all 2 |  |
| Force the race car (enable one) > Muscle |  |  | all 2 |  |
| Force the race car (enable one) > Hot Rod |  |  | all 2 |  |
| Force the race car (enable one) > Cop Car |  |  | all 2 |  |
| Force the race car (enable one) > Oval Racer |  |  | all 2 |  |
| Force the race car (enable one) > Classic |  |  | all 2 |  |
| Force the race car (enable one) > Japanese Muscle |  |  | all 2 |  |
| Force the race car (enable one) > Gangster |  |  | all 2 |  |
| Force the race car (enable one) > Supercar |  | NTSC-U, PAL |  |  |
| Force the race car (enable one) > Custom Compact |  |  | all 2 |  |
| Force the race car (enable one) > Custom Sport |  |  | all 2 |  |
| Force the race car (enable one) > Custom SUV |  |  | all 2 |  |
| Force the race car (enable one) > Custom Coupe |  |  | all 2 |  |
| Force the race car (enable one) > Custom Pickup |  |  | all 2 |  |
| Force the race car (enable one) > Custom Roadster |  |  | all 2 |  |
| Force the race car (enable one) > Custom Muscle |  |  | all 2 |  |
| Force the race car (enable one) > Driver's Ed |  |  | all 2 |  |
| Opponents > Opponents drive cars of any class |  | NTSC-U | PAL |  |
| Opponents > Opponents may drive cars you have not unlocked |  |  | all 2 |  |
| Opponents > Opponents drive your car |  | PAL | NTSC-U |  |
| Debug > AI rival debug overlay |  | NTSC-U, PAL |  |  |
| Weather (enable one) > Every race in its wet or alternate conditions |  | PAL | NTSC-U |  |
| Weather (enable one) > Always dry |  |  | all 2 |  |
| Weather (enable one) > Rain on every track |  | NTSC-U, PAL |  |  |
| Traffic density (enable one) > None |  | NTSC-U, PAL |  |  |
| Traffic density (enable one) > Sparse (up to 24 vehicles) |  | NTSC-U, PAL |  |  |
| Traffic density (enable one) > Maximum (about twice as much traffic) |  | PAL | NTSC-U |  |
| Traffic vehicle types (enable one) > Cars only |  | PAL | NTSC-U |  |
| Traffic vehicle types (enable one) > Taxis only |  | NTSC-U | PAL |  |
| Traffic vehicle types (enable one) > Vans only |  | NTSC-U | PAL |  |
| Traffic vehicle types (enable one) > Buses only |  | NTSC-U, PAL |  |  |
| Traffic vehicle types (enable one) > Trucks only |  | NTSC-U, PAL |  |  |
| Traffic vehicle types (enable one) > Buses and trucks only |  | NTSC-U | PAL |  |
| Traffic vehicle types (enable one) > Every type on every road |  | NTSC-U | PAL |  |
| Traffic vehicle types (enable one) > Compact cars only |  | PAL | NTSC-U |  |
| Traffic vehicle types (enable one) > Estate cars only |  | NTSC-U | PAL |  |
| Traffic vehicle types (enable one) > Sports cars only |  | PAL | NTSC-U |  |
| Traffic vehicle types (enable one) > People carriers only |  | NTSC-U | PAL |  |
| Traffic vehicle types (enable one) > Pickups only |  | PAL | NTSC-U |  |
| Traffic vehicle types (enable one) > SUVs only |  | PAL | NTSC-U |  |
| Traffic vehicle types (enable one) > Utility vans only |  | PAL | NTSC-U |  |
| Traffic vehicle types (enable one) > Soft-drinks vans only |  | PAL | NTSC-U |  |
| Traffic vehicle types (enable one) > Town buses only |  | PAL | NTSC-U |  |
| Traffic vehicle types (enable one) > Standard buses only |  | NTSC-U | PAL |  |
| Traffic vehicle types (enable one) > Airport buses only |  | PAL | NTSC-U |  |
| Traffic vehicle types (enable one) > Truck cab 1 only |  | PAL | NTSC-U |  |
| Traffic vehicle types (enable one) > Truck cab 2 only |  | PAL | NTSC-U |  |
| Traffic vehicle types (enable one) > Trucks with a cable-drum trailer only |  | NTSC-U | PAL |  |
| Traffic vehicle types (enable one) > Trucks with a container trailer only |  | NTSC-U, PAL |  |  |
| Traffic vehicle types (enable one) > Trucks with a flatbed trailer only |  | NTSC-U | PAL |  |
| Traffic vehicle types (enable one) > Trucks with a pipe trailer only |  | NTSC-U | PAL |  |
| Traffic vehicle types (enable one) > Trucks with a tanker trailer only |  | NTSC-U, PAL |  |  |
| Traffic vehicle types (enable one) > Trucks with a tarpaulin trailer only |  | NTSC-U | PAL |  |
| Traffic vehicle types > Also in Crash mode |  | NTSC-U | PAL |  |
| Traffic vehicle types > Keep every truck and trailer wheel | NTSC-U |  | PAL |  |
| Truck trailers (enable one) > Every truck pulls a container |  | NTSC-U | PAL |  |
| Truck trailers (enable one) > Some trucks run without a trailer |  | PAL | NTSC-U |  |
| Truck trailers (enable one) > All trucks run without a trailer |  | NTSC-U | PAL |  |

## Burnout 2: Point of Impact (Xbox)

Builds: NTSC-U and PAL. Every run was in xemu. The PAL runs used an NTSC console identity and a disc copy with the region flags changed, because the PAL disc did not start in that setup unchanged; the cause, found on December 1, is the game's disc authentication check, which xemu does not answer; region plays no part (*Fixes > Skip the disc check (for xemu)*).

| Toggle | Played by hand | Seen in scripted runs only | Not run | Notes |
|---|---|---|---|---|
| Fixes > Skip the disc check (for xemu) | PAL |  | NTSC-U |  |
| Text > Fix typos and capitalization | PAL |  | NTSC-U |  |
| Developer cameras (enable one) > Top-down (replaces bumper camera) |  | NTSC-U, PAL |  |  |
| Developer cameras (enable one) > Low top-down (replaces bumper camera) |  | NTSC-U, PAL |  |  |
| Developer cameras (enable one) > Free camera (replaces bumper camera) |  | NTSC-U, PAL |  |  |
| Progression > Unlock everything and award all medals | PAL | NTSC-U |  |  |
| Front end > Skip the startup logos | PAL | NTSC-U |  |  |
| Front end > Skip the press-Start screen | PAL | NTSC-U |  |  |
| Front end > Force metric distances (km) | PAL | NTSC-U |  |  |
| Front end > Play attract demos to the end | PAL | NTSC-U |  |  |
| Front end > No attract demos when idle | PAL | NTSC-U |  | NTSC-U: controlled title and main-menu idle waits; normal input resumes navigation |
| Speedometer > Digital speedometers in km/h | PAL | NTSC-U |  |  |
| Speedometer > Needle for the km/h dial textures | PAL | NTSC-U |  |  |
| HUD > Hide the HUD |  | NTSC-U, PAL |  |  |
| HUD > Hide checkpoint, start, and finish markers |  | NTSC-U, PAL |  |  |
| HUD > Hide the chevrons and X signs at closed routes |  | NTSC-U, PAL |  |  |
| HUD > Hide flaming message text |  | NTSC-U | PAL |  |
| HUD > Hide rival position markers |  | NTSC-U, PAL |  |  |
| HUD > Hide a wrecked rival's position marker |  |  | all 2 |  |
| HUD > Hide pursuit markers |  | NTSC-U, PAL |  |  |
| Audio > Mute HUD sound cues |  | NTSC-U | PAL |  |
| Audio > Mute the race countdown and timer voice |  | NTSC-U | PAL |  |
| Vehicle lights (enable one) > Always on |  | NTSC-U, PAL |  |  |
| Vehicle lights (enable one) > Always off |  |  | all 2 |  |
| Visual > Stop police lights strobing |  | NTSC-U, PAL |  |  |
| Visual > Remove motion blur |  | NTSC-U, PAL |  |  |
| Visual > Remove street light glows |  | NTSC-U | PAL |  |
| Gameplay > Disable the race timer |  | NTSC-U | PAL |  |
| Gameplay > Hardcore: a wreck is final |  | NTSC-U, PAL |  | Run with a build that differs from the published one only in one byte of the Italian results text |
| Gameplay > The game's AI drives your car |  | NTSC-U, PAL |  |  |
| Collisions > Takedowns | PAL | NTSC-U |  | Tested in xemu only, never on a console |
| Collisions > Traffic checking: hit light traffic out of your way |  | NTSC-U, PAL |  | Counted: runs of the published build (with the wreck push, December 4); runs of earlier builds are not counted |
| Collisions > Traffic checking also in Crash mode | PAL | NTSC-U |  |  |
| Collisions > Opponents take the full hit | PAL | NTSC-U |  | Tested in xemu only, never on a console |
| Collisions > Opponents do not swerve away from you | PAL | NTSC-U |  |  |
| Collisions > Boost rewards: TAKEDOWN! and CHECK |  |  | all 2 | Not run as published: CHECK and the score part have static tests only. The TAKEDOWN! half and the award line (then MAD LAD) ran in xemu with earlier builds, which are not counted |
| Collisions > Traffic contacts do not spin you out | PAL |  | NTSC-U |  |
| Collisions > Opponents recover from spins | PAL |  | NTSC-U |  |
| Collisions > Drive through chevron and X walls |  |  | all 2 |  |
| Collisions > Remove the wrong-way wall |  | NTSC-U | PAL |  |
| Visual damage > Panels break off in every mode |  | NTSC-U | PAL | Counted: runs of the published build (NTSC-U, December 4); runs of the earlier panel gate alone are not counted |
| Force the race car (enable one) > Compact |  |  | all 2 |  |
| Force the race car (enable one) > SUV |  |  | all 2 |  |
| Force the race car (enable one) > Coupe |  |  | all 2 |  |
| Force the race car (enable one) > Pickup |  |  | all 2 |  |
| Force the race car (enable one) > Sport |  |  | all 2 |  |
| Force the race car (enable one) > Roadster |  |  | all 2 |  |
| Force the race car (enable one) > Muscle |  |  | all 2 |  |
| Force the race car (enable one) > Hot Rod |  |  | all 2 |  |
| Force the race car (enable one) > Cop Car |  |  | all 2 |  |
| Force the race car (enable one) > Oval Racer |  |  | all 2 |  |
| Force the race car (enable one) > Classic |  |  | all 2 |  |
| Force the race car (enable one) > Japanese Muscle |  |  | all 2 |  |
| Force the race car (enable one) > Gangster |  |  | all 2 |  |
| Force the race car (enable one) > Supercar |  | NTSC-U, PAL |  |  |
| Force the race car (enable one) > Custom Compact |  |  | all 2 |  |
| Force the race car (enable one) > Custom Sport |  |  | all 2 |  |
| Force the race car (enable one) > Custom SUV |  |  | all 2 |  |
| Force the race car (enable one) > Custom Coupe |  | NTSC-U, PAL |  |  |
| Force the race car (enable one) > Custom Pickup |  |  | all 2 |  |
| Force the race car (enable one) > Custom Roadster |  |  | all 2 |  |
| Force the race car (enable one) > Custom Muscle |  |  | all 2 |  |
| Force the race car (enable one) > Driver's Ed |  |  | all 2 |  |
| Opponents > Opponents drive cars of any class |  | NTSC-U | PAL |  |
| Opponents > Opponents may drive cars you have not unlocked |  | NTSC-U | PAL |  |
| Opponents > Opponents drive your car |  | NTSC-U | PAL |  |
| Debug > AI rival debug overlay |  | NTSC-U, PAL |  |  |
| Weather (enable one) > Every race in its wet or alternate conditions |  | PAL | NTSC-U |  |
| Weather (enable one) > Always dry |  |  | all 2 |  |
| Weather (enable one) > Rain on every track |  | NTSC-U, PAL |  |  |
| Traffic density (enable one) > None |  | NTSC-U, PAL |  |  |
| Traffic density (enable one) > Sparse (up to 24 vehicles) |  | NTSC-U, PAL |  |  |
| Traffic density (enable one) > Maximum (more traffic, cap 254) |  | NTSC-U, PAL |  |  |
| Traffic vehicle types (enable one) > Cars only |  | PAL | NTSC-U |  |
| Traffic vehicle types (enable one) > Taxis only |  | PAL | NTSC-U |  |
| Traffic vehicle types (enable one) > Vans only |  | PAL | NTSC-U |  |
| Traffic vehicle types (enable one) > Buses only |  | NTSC-U, PAL |  |  |
| Traffic vehicle types (enable one) > Trucks only |  | NTSC-U, PAL |  |  |
| Traffic vehicle types (enable one) > Buses and trucks only |  | PAL | NTSC-U |  |
| Traffic vehicle types (enable one) > Every type on every road |  | PAL | NTSC-U |  |
| Traffic vehicle types (enable one) > Compact cars only |  | PAL | NTSC-U |  |
| Traffic vehicle types (enable one) > Estate cars only |  | PAL | NTSC-U |  |
| Traffic vehicle types (enable one) > Sports cars only |  | PAL | NTSC-U |  |
| Traffic vehicle types (enable one) > People carriers only |  | PAL | NTSC-U |  |
| Traffic vehicle types (enable one) > Pickups only |  | PAL | NTSC-U |  |
| Traffic vehicle types (enable one) > SUVs only |  | PAL | NTSC-U |  |
| Traffic vehicle types (enable one) > Utility vans only |  | PAL | NTSC-U |  |
| Traffic vehicle types (enable one) > Soft-drinks vans only |  | PAL | NTSC-U |  |
| Traffic vehicle types (enable one) > Town buses only |  | PAL | NTSC-U |  |
| Traffic vehicle types (enable one) > Standard buses only |  | PAL | NTSC-U |  |
| Traffic vehicle types (enable one) > Airport buses only |  | PAL | NTSC-U |  |
| Traffic vehicle types (enable one) > Truck cab 1 only |  | PAL | NTSC-U |  |
| Traffic vehicle types (enable one) > Truck cab 2 only |  | PAL | NTSC-U |  |
| Traffic vehicle types (enable one) > Trucks with a cable-drum trailer only |  | PAL | NTSC-U |  |
| Traffic vehicle types (enable one) > Trucks with a container trailer only |  | PAL | NTSC-U |  |
| Traffic vehicle types (enable one) > Trucks with a flatbed trailer only |  | PAL | NTSC-U |  |
| Traffic vehicle types (enable one) > Trucks with a pipe trailer only |  | PAL | NTSC-U |  |
| Traffic vehicle types (enable one) > Trucks with a tanker trailer only |  | PAL | NTSC-U |  |
| Traffic vehicle types (enable one) > Trucks with a tarpaulin trailer only |  | PAL | NTSC-U |  |
| Traffic vehicle types > Also in Crash mode |  | NTSC-U, PAL |  |  |
| Traffic vehicle types > Keep every truck and trailer wheel | PAL | NTSC-U |  | Seen by a counter of dropped wheels, not on screen |
| Truck trailers (enable one) > Every truck pulls a container |  | NTSC-U, PAL |  |  |
| Truck trailers (enable one) > Some trucks run without a trailer |  |  | all 2 |  |
| Truck trailers (enable one) > All trucks run without a trailer |  | PAL | NTSC-U |  |

## Burnout (PS2)

Builds: NTSC-U, PAL, NTSC-J (Jan 3 2002), NTSC-U demo, PAL demo.

| Toggle | Played by hand | Seen in scripted runs only | Not run | Notes |
|---|---|---|---|---|
| Progression > Unlock everything |  | NTSC-U, PAL, NTSC-J (Jan 3 2002) |  |  |
| Front end > Play attract demos to the end |  | NTSC-U, PAL, NTSC-J (Jan 3 2002), NTSC-U demo, PAL demo |  |  |
| Starting position (enable one) > 1st (front) | build not recorded | NTSC-U, PAL, NTSC-J (Jan 3 2002), NTSC-U demo, PAL demo |  |  |
| Starting position (enable one) > 2nd |  | NTSC-U, PAL, NTSC-J (Jan 3 2002), NTSC-U demo, PAL demo |  |  |
| Starting position (enable one) > 3rd |  | NTSC-U, PAL, NTSC-J (Jan 3 2002), NTSC-U demo, PAL demo |  |  |

## Burnout (GameCube)

Builds: NTSC-U (`GBOE51`) and PAL (`GBOP51`).

| Toggle | Played by hand | Seen in scripted runs only | Not run | Notes |
|---|---|---|---|---|
| Progression > Unlock everything |  | NTSC-U, PAL |  |  |
| Starting position (enable one) > 1st (front) |  | NTSC-U, PAL |  |  |
| Starting position (enable one) > 2nd |  | NTSC-U, PAL |  |  |
| Starting position (enable one) > 3rd |  | NTSC-U, PAL |  |  |

## Burnout (Xbox)

Builds: NTSC-U and PAL. Every run was in xemu. The PAL runs used an NTSC console identity and a disc copy with the region flags changed, because the PAL disc did not start in that setup unchanged; the cause is being checked.

| Toggle | Played by hand | Seen in scripted runs only | Not run | Notes |
|---|---|---|---|---|
| Progression > Unlock everything |  | NTSC-U, PAL |  |  |
| Starting position (enable one) > 1st (front) |  | NTSC-U, PAL |  |  |
| Starting position (enable one) > 2nd |  | NTSC-U, PAL |  |  |
| Starting position (enable one) > 3rd |  | NTSC-U, PAL |  |  |

## Totals

Counted per toggle and build. Hand tests whose build was not noted are not counted.

| Game | Toggle-build pairs | Played by hand | Scripted runs only | Not run |
|---|---|---|---|---|
| Burnout 2: Point of Impact (PS2) | 1159 | 24 | 326 | 809 |
| Burnout 2: Point of Impact (GameCube) | 206 | 5 | 89 | 112 |
| Burnout 2: Point of Impact (Xbox) | 208 | 17 | 99 | 92 |
| Burnout (PS2) | 23 | 0 | 23 | 0 |
| Burnout (GameCube) | 8 | 0 | 8 | 0 |
| Burnout (Xbox) | 8 | 0 | 8 | 0 |
