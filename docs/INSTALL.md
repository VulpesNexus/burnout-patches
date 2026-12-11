# Installing the patches

## PCSX2 2.6 or later

1. Find your build's CRC: PCSX2 shows it in the game's *Properties > Summary*. The file name is `<serial>_<CRC>.pnach`; several Burnout 2 builds share the serial *SLUS-20497*, so match the CRC.
2. Copy that file from `pnach/` into PCSX2's *cheats* folder (*Settings > Folders* shows where it is).
3. In the game's *Properties > Cheats*, tick *Enable Cheats* at the top, then tick the toggles you want. They are listed in folding groups, each with its description; in a group marked *(enable one)*, tick at most one, and don't use *Enable All*.
4. Most toggles take effect as soon as you tick them, even during a race; some act from the next race, and a few, such as the save folder toggles, from the next boot. Unticking a toggle takes effect after a restart (*System > Reset*).
5. For a km/h speedometer dial, also install the textures (see *Speedometer in km/h* below). The toggles alone don't change the dial.

PCSX2 turns cheats off in RetroAchievements hardcore mode.

Other cheat files for the same game appear in the same list. An old cheat that is still enabled applies alongside these toggles and can break the game.

If the *Cheats* list shows toggles twice, or toggles from other builds, PCSX2 is showing every file for the serial. In a game's own *Properties*, the *All CRCs* box under the list has a third state, "use the global setting", which looks unticked but makes the list behave as if it were ticked. Click the box until it is plainly empty: once to tick it, once more to clear it. Only the list is affected; PCSX2 applies only the file whose CRC matches the game you run.

Use only the file whose CRC matches your game. The addresses are exact for that build, and on any other build the writes land in unrelated code.

## Dolphin

1. Copy your game's file (Burnout: `GBOE51.ini` for NTSC-U or `GBOP51.ini` for PAL; Burnout 2: `GB4E51.ini` for NTSC-U or `GB4P51.ini` for PAL) into Dolphin's *User/GameSettings/* folder under that name. If a file of that name is already there, add the patch sections to it rather than replacing it, so your own settings and codes stay.
2. In the game's *Properties > Patches*, tick the patches you want, before you boot the game. In a group marked *(enable one)*, tick at most one.
3. Some patches put code where Dolphin's Gecko code handler lives; the header of the file says which. With those on, enable no Gecko codes for this game.

## After an update

PCSX2 and Dolphin remember which toggles you ticked by their titles, so a toggle renamed in an update comes back unticked: tick it again once. The update of December 12, 2026 renamed three Burnout 2 toggles on every console: *Plow through light traffic* is now *Collisions > Traffic checking: hit light traffic out of your way*, *Plow through light traffic also in Crash mode* is now *Traffic checking also in Crash mode*, and *Boost rewards: TAKEDOWN! and MAD LAD* is now *Boost rewards: TAKEDOWN! and CHECK*.

On Xbox, BxT stores its selections by toggle id, which the renaming did not change. The kit takes toggle names on each run, so name the renamed toggles by their new titles.

## Speedometer in km/h (Dolphin texture pack, Burnout 2)

`GameCube/Burnout 2/textures/` holds km/h dial faces for the ten cars with an analog speedometer: one folder per disc, *GB4E51* (NTSC-U) and *GB4P51* (PAL), 16 images each. It is a separate download from the INIs and changes only the dial pictures.

1. In Dolphin, *File > Open User Folder*, then open *Load/Textures/*. Copy the folder for your disc there, so the images end up in *Load/Textures/GB4E51/* (or *GB4P51*).
2. In *Graphics > Advanced*, tick *Load Custom Textures*.
3. In the game's *Properties > Patches*, tick *Speedometer > Needle for the km/h dial textures*, or the needle still sweeps the mph scale. For the cars with a digital speedometer, tick *Speedometer > Digital speedometers in km/h*.

Remove the folder to go back to mph.

## Speedometer in km/h (PCSX2 texture replacement)

`PS2/Burnout 2/textures/` holds km/h faces for the ten cars with an analog speedometer (two pairs of cars share a dial, hence eight images). Each keeps that car's own tachometer. There is one copy per retail serial, since PCSX2 looks textures up by serial; the four retail builds share the same dials.

1. Copy your build's serial folder (for example `textures/SLES-51044`) into PCSX2's *textures* folder (*Settings > Folders* shows where it is).
2. In *Settings > Graphics > Texture Replacement*, enable *Load Textures*. This needs a hardware renderer.

The dial then reads km/h in every race, whichever toggles are on; remove the folder to go back to mph. Enable *Speedometer > Needle for the km/h dial textures* with them, or the needle still sweeps the mph scale and reads about 5% high. For the cars with a digital speedometer, enable *Speedometer > Digital speedometers in km/h*.

## Xbox (patcher kit, for xemu)

`Xbox/Burnout 2/` holds a patcher kit and the toggle data; `Xbox/Burnout 1/` holds the toggle data for Burnout, used with the same kit. See the README in each folder.

For Burnout and Burnout 2: Point of Impact, download *BurnoutXemuToggles.exe* from the [2026.12.03 release](https://github.com/VulpesNexus/burnout-patches/releases/tag/bxt-2026.12.03), then run it. The ZIP contains the same single executable and a guide. BxT supports copied and direct outputs, presets, save-image selection, and external patches. See the [BxT guide](BXT.md). BxT carries the toggle list it was built with. The 2026.12.03 release predates the Xbox kit's update of December 12, 2026: it keeps the former titles *Plow through light traffic* and *Boost rewards: TAKEDOWN! and MAD LAD*, and has none of that update's changes (the new titles and CHECK, the score part of *Boost rewards*, the wrecked opponents pushed aside by *Traffic checking*, and the rest of *Panels break off in every mode*). The kit in *Xbox/Burnout 2/* has the current toggles.

With the kit, in short:

1. You need your own dump of the game's disc image (Burnout 2: retail NTSC-U or PAL) and Python 3.
2. The kit writes the toggles you pick into a copy of the image (`python -B patchiso.py "GAME.iso" "Toggle name" ...`); the original is never written. Run it with no toggle names to put the original executable back in the copy. For Burnout 2, include *Skip the disc check (for xemu)* unless your image already starts in xemu: without it, an image that has not been edited before goes back to the dashboard, whatever its region (the same applies in BxT).
3. Set xemu's audio before you play: HRTF off and real-time DSP on (*Settings > Audio*, or `[audio]` with `hrtf = false` and `use_dsp = true` in *xemu.toml*). With HRTF on, which is xemu's default, the race slows down and stalls.
4. Boot the patched copy in xemu. After *Machine > Load Disc*, choose *Machine > Reset*.

The Xbox toggles are edits to the game's *default.xbe*, since xemu has no cheat or patch engine.
