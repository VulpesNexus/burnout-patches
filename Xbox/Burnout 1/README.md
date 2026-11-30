# Burnout (Xbox)

Toggle data for the retail NTSC-U and PAL discs, for use in xemu with the patcher in [Burnout 2](../Burnout%202/). Every toggle is off by default.

- `toggles.ntscu.json`: NTSC-U (it also accepts the 2002-03-21 prototype's executable, whose code is retail NTSC-U's).
- `toggles.pal.json`: PAL.

Toggles: *Progression > Unlock everything* (every car, track, Grand Prix, Face Off, Survival, and the other locked extras; no medal is awarded), and *Starting position (enable one)*: *1st (front)*, *2nd* or *3rd* on the grid, in Single Race and Grand Prix with four-car grids. At most one starting position may be enabled.

## Using it

Use `xbepatch.py` from the Burnout 2 folder on the game's *default.xbe*, with this folder's data file:

```
python -B xbepatch.py apply default.xbe --out default.patched.xbe --data toggles.ntscu.json --enable "1st (front)" "Progression\Unlock everything"
```

Use `toggles.pal.json` for PAL. The patcher edits a copy of *default.xbe* and never writes the original. Putting the patched executable back into a disc image is as for Burnout 2 (see its README); the Burnout retail images are full XGD1 dumps, which the kit's `xdvdfs.py` reads.

## Reverting

`python -B xbepatch.py revert default.patched.xbe --out default.xbe` restores the recorded original bytes (it needs the sidecar file `apply` wrote beside the patched file). Or use your original *default.xbe* again.

## xemu settings

Set xemu's audio before you play: HRTF off and real-time DSP on. With HRTF on, which is xemu's default, the race can slow down and stall. In *Settings > Audio*, or, with xemu closed, in *xemu.toml* (beside *xemu.exe* for a portable copy, otherwise in *%APPDATA%\xemu\xemu\*):

```
[audio]
hrtf = false
use_dsp = true
```

## Notes

- *Unlock everything* changes saves for good: a profile saved while it is on keeps the unlocks.
- The 2002-03-07 PAL review image is another build and is not covered.
- Burnout's PAL disc started in the project's xemu setup with no change to its start-up code (its test copy also had North America added to its region flags; whether that was needed was not checked). Burnout 2 needs its *Skip the disc check (for xemu)* toggle; Burnout's executable was not examined for that check.
- What was seen working is in [docs/EVIDENCE.md](../../docs/EVIDENCE.md).
