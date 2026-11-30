Burnout 2: Point of Impact (Xbox) patcher kit

Needs Python 3. Keep these files together; the folder can sit anywhere.

  python -B patchiso.py list
      prints the toggle names

  python -B patchiso.py "PATH\TO\GAME.iso" "Unlock everything" "Hide the HUD" "Top-down"
      copies the image once to GAME.patched.iso beside it and writes the
      chosen toggles into that copy. The original image is never written.

  python -B patchiso.py "PATH\TO\GAME.iso"
      with no toggle names: puts the original executable back in the copy.

  python -B patchiso.py "PATH\TO\GAME.iso" --from my-toggles.txt
      one toggle name per line.

A toggle is named by its full label ("Group\Name"), its name alone, the
start of its name, or any part that fits one toggle only. Each run starts
from the original, so the copy holds exactly the toggles of the last run.
Toggles of an "(enable one)" group are alternatives: pick one.

Your own dump of the retail NTSC-U or PAL disc works even when it is not
byte for byte the reference copy: it is accepted when every byte the
toggles change matches that build, and refused, naming the toggles,
when any of them differs.

Before you play, set xemu's audio (xemu 0.8.139 or later): HRTF off and
Real-time DSP processing on. With HRTF on, which is xemu's default, the
race slows down and stalls at its start. If your xemu has no HRTF option in
Settings, Audio, set both in xemu's settings file instead. Close xemu first,
then add these lines to xemu.toml (beside xemu.exe for a portable copy,
otherwise in %APPDATA%\xemu\xemu\):

  [audio]
  hrtf = false
  use_dsp = true

If the file already has an [audio] section, change the two lines in it
instead of adding a second one.

Takedowns (wreck opponents by impact) and Opponents take the full hit keep
their working tables in the executable's header page, past the header:
tested in xemu, not checked on a real Xbox.

Boot the .patched.iso in xemu.
After Machine > Load Disc, choose Machine > Reset: loading a disc does not
restart the console (or start xemu with -dvd_path GAME.patched.iso).

Profiles the game shows as "unusable" cannot be overwritten in the game.
With xemu closed:
  python -B clear_profiles.py list "PATH\TO\xbox_hdd.qcow2"
  python -B clear_profiles.py clear "PATH\TO\xbox_hdd.qcow2" --out "PATH\TO\xbox_hdd-cleared.qcow2"
then point xemu's hard disk (Settings, System) at the -cleared copy.
The original image is never written. Or clear the image itself, after a
dated backup copy of it beside it:
  python -B clear_profiles.py clear "PATH\TO\xbox_hdd.qcow2" --in-place
