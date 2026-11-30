# Burnout 2: Point of Impact (Xbox)

A patcher kit and toggle data for the retail NTSC-U and PAL discs, for use in xemu. Every toggle is off by default; you pick the ones you want.

There are two ways to apply the same toggles:

- **The app, Burnout xemu Toggles (BxT)**, for Windows, with no command line. Download *BurnoutXemuToggles-2026.12.01-windows-x64.zip* from the [bxt-2026.12.01 release](https://github.com/VulpesNexus/burnout-patches/releases/tag/bxt-2026.12.01), unzip it, and run *BurnoutXemuToggles.exe* inside the *BurnoutXemuToggles* folder (keep the folder whole). It carries its own copy of this folder's 103 toggles, so it needs neither Python nor the files below. Its tabs pick the disc image and the toggles, write them into *NAME.patched.iso* beside the image (the original is never written), check xemu's audio settings, start xemu, and clear profiles the game shows as "unusable". It knows Burnout 2 only; for Burnout, use the kit.
- **The kit** in this folder, with Python 3, described below.

- `toggles.json`: the 103 toggles, each with its description and the bytes it changes.
- `xbepatch.py`: the patcher for a single *default.xbe*.
- `patchiso.py`, `isotool.py`, `xdvdfs.py`: write the toggles into a copy of a disc image in one step.
- `clear_profiles.py`: clears profiles the game shows as "unusable".
- `README.txt`: the kit's command reference.

Needs Python 3. Keep the files together.

## What the patcher edits

xemu has no cheat or patch engine, so every toggle is a byte edit to the game's *default.xbe*. The patcher never writes the original: `patchiso.py` copies your disc image once to *GAME.patched.iso* and writes the toggles into the executable inside that copy; `xbepatch.py` reads a *default.xbe* and writes a second file. The XBE signature and section digests are not recomputed (a console kernel that enforces them would refuse the file).

```
python -B patchiso.py list
python -B patchiso.py "PATH\TO\GAME.iso" "Unlock everything and award all medals" "Hide the HUD"
```

A toggle is named by its full label, its name alone, or any part of its name that fits one toggle only. Toggles in an *(enable one)* group are alternatives. Your own dump works even when it is not byte for byte the reference copy: it is accepted when every byte the toggles change matches the NTSC-U or the PAL build, and refused, naming the toggles, when any differs.

Boot the *.patched.iso* in xemu. After *Machine > Load Disc*, choose *Machine > Reset*, or start xemu with `-dvd_path GAME.patched.iso`.

## Reverting

Delete the *.patched.iso*, or run `python -B patchiso.py "PATH\TO\GAME.iso"` with no toggle names, which puts the original executable back in the copy. With `xbepatch.py`, `python -B xbepatch.py revert default.patched.xbe --out default.xbe` restores the recorded original bytes (it needs the sidecar file `apply` wrote beside the patched file).

## xemu settings

Set xemu's audio before you play (xemu 0.8.139 or later): HRTF off and real-time DSP on. With HRTF on, which is xemu's default, the race slows down and stalls at its start. In *Settings > Audio*, or, with xemu closed, in *xemu.toml* (beside *xemu.exe* for a portable copy, otherwise in *%APPDATA%\xemu\xemu\*):

```
[audio]
hrtf = false
use_dsp = true
```

If the file already has an `[audio]` section, change the two lines in it.

## Notes

- *Unlock everything and award all medals* changes saves for good: a profile saved while it is on keeps the unlocks. Back up your saves first.
- *Takedowns* and *Opponents take the full hit* keep their working tables in the executable's header page, past the header. They were tested in xemu and not on a console.
- The PAL disc did not start in the project's xemu setup, which uses an NTSC console identity. The cause is being checked, and no workaround is provided here.
- What was and was not seen working, per build, is in [docs/EVIDENCE.md](../../docs/EVIDENCE.md).
