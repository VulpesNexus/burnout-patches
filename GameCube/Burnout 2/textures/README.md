# Burnout 2 (GameCube): km/h dial textures for Dolphin

Dial faces in km/h for the ten cars with an analog speedometer (Custom Compact, Custom Coupe, Custom Sport, Custom Roadster, Custom Pickup, Custom Muscle, Custom SUV, Oval Racer, Japanese Muscle, Supercar). Dolphin draws these pictures in place of the game's own; nothing in the game changes. This is separate from the INIs, which hold the toggles.

- `GB4E51/`: NTSC-U (16 images).
- `GB4P51/`: PAL (16 images).

## Installing

1. In Dolphin, *File > Open User Folder*, then open *Load/Textures/*. Copy the folder for your disc there, so the images end up in *Load/Textures/GB4E51/* (or *GB4P51*).
2. In *Graphics > Advanced*, tick *Load Custom Textures*.
3. In the game's *Properties > Patches*, tick *Speedometer > Needle for the km/h dial textures*. Without the dials the needle toggle reads about 5% low on the mph face, and the dials without the toggle read wrong, since the needle stays on the mph scale.

Remove the folder to go back to mph. The images are the PS2 km/h dial art with the GameCube dial's own transparency, at the same size, named as Dolphin names them.
