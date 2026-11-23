# Installing the patches

## PCSX2 2.x

1. Find your build's CRC: PCSX2 shows it in the game's *Properties > Summary*. The file name is `<serial>_<CRC>.pnach`; several Burnout 2 builds share the serial *SLUS-20497*, so match the CRC.
2. Copy that file from `pnach/` into PCSX2's *patches* folder (*Settings > Folders* shows where it is).
3. In the game's *Properties > Patches*, tick the toggles you want. They are grouped; in a group marked *(enable one)*, tick at most one.
4. For a km/h speedometer dial, also install the textures (see *Km/h speedometer* below). The patch toggles alone don't change the dial.

If you used earlier Burnout 2 patch or cheat files, check PCSX2's *cheats* folder and the game's *Properties > Cheats* too. An old cheat that is still enabled applies alongside these toggles and can break the game.

If the Patches list shows toggles twice, or toggles from other builds, PCSX2 is showing every file for the serial. In a game's own Properties, the *All CRCs* box under the list has a third state, "use the global setting", which looks unticked but makes the list behave as if it were ticked. Click the box until it is plainly empty: once to tick it, once more to clear it. Only the list is affected; PCSX2 applies only the file whose CRC matches the game you run.

Use only the file whose CRC matches your game. The addresses are exact for that build, and on any other build the writes land in unrelated code.

## Dolphin

1. Copy your game's file (Burnout: `GBOE51.ini` for NTSC-U or `GBOP51.ini` for PAL; Burnout 2: `GB4E51.ini` for NTSC-U or `GB4P51.ini` for PAL) into Dolphin's *User/GameSettings/* folder under that name. If a file of that name is already there, add the patch sections to it rather than replacing it, so your own settings and codes stay.
2. In the game's *Properties > Patches*, tick the patches you want, before you boot the game. In a group marked *(enable one)*, tick at most one.
3. Some patches put code where Dolphin's Gecko code handler lives; the header of the file says which. With those on, enable no Gecko codes for this game.

## Km/h speedometer (PCSX2 texture replacement)

`PS2/Burnout 2/textures/` holds km/h faces for the ten cars with an analog speedometer (two pairs of cars share a dial, hence eight images). Each keeps that car's own tachometer. There is one copy per retail serial, since PCSX2 looks textures up by serial; the four retail builds share the same dials.

1. Copy your build's serial folder (for example `textures/SLES-51044`) into PCSX2's *textures* folder (*Settings > Folders* shows where it is).
2. In *Settings > Graphics > Texture Replacement*, enable *Load Textures*. This needs a hardware renderer.

The dial then reads km/h in every race, whichever patch toggles are on; remove the folder to go back to mph. Enable *Speedometer > Km/h needle* with them, or the needle still sweeps the mph scale and reads about 5% high. For the cars with a digital speedometer, enable *Speedometer > Km/h digital speedometers*.
