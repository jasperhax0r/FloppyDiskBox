# Knob-Indexed 3.5" Floppy Disk Holder

A 3D-printable, open-source recreation of a 1980s floppy disk storage box. Turn the knob and the disks rise **one at a time**, about 21 mm, so you can read each label. Each disk then drops back as the next one comes up. Stop on the one you want and lift it out.

The mechanism follows **US Patent 4,609,231**, *"Floppy Diskette Storage Container"* (1986), and was redesigned from scratch for FDM printing. It holds **20 × 3.5" disks**.

<p align="center">
  <img src="images/floppy-holder-demo.gif" alt="Turning the knob raises one disk at a time" width="360">
</p>

> **Status:** v0.3 concept. v0.1 and v0.2 were printed and tested (see [Design history](#design-history)). v0.3 came from that testing and so far has only been checked in simulation. **Print the 3-slot test rig first.**

---

## Contents

- [Photos](#photos)
- [How it works](#how-it-works)
- [Printed parts](#printed-parts)
- [Hardware](#hardware)
- [Assembly](#assembly)
- [Key dimensions](#key-dimensions)
- [Design history](#design-history)
- [Known limits and ideas](#known-limits-and-ideas)
- [Modifying the design](#modifying-the-design)
- [Original patent and legal notes](#original-patent-and-legal-notes)
- [License](#license)

---

## Photos

<p align="center">
  <img src="images/photo-front.jpg" alt="Front view with disks loaded" width="45%">
  <img src="images/photo-disk-raised.jpg" alt="One disk raised so its label can be read" width="45%">
</p>
<p align="center">
  <img src="images/photo-disk-raised-angle.jpg" alt="Raised disk, seen from an angle" width="45%">
  <img src="images/photo-top-down.jpg" alt="Top-down view of the slots and guide ribs" width="45%">
</p>

*Pictured: the v0.2 box with the v0.1 arms, cam discs and knob. The cam discs are clamped together on a threaded rod. This test box was printed shorter than the design to save print time, so the disks stand higher above the rim than they will in the full-height box from the STLs. The v0.3 camshaft, cover plate and knob haven't been printed yet.*

---

## How it works

![Cross-section: at rest and at peak lift](images/section.png)

Each disk sits in its own slot on a **support arm** that pivots on a common hinge rod. Each arm has a short **lever tab** hanging below it. One **camshaft** runs the length of the box. It has one tooth per disk, and each tooth is 18° further round than the last (360° ÷ 20).

When you turn the knob, each tooth in turn catches its arm's lever and tips the arm up about 24°, which lifts the disk about 21 mm. The tooth then slips off the lever tip and the arm drops back. Nothing springs the arm back down: the disk's own weight does it. Because the teeth are 18° apart and each lift takes about 21° of knob rotation, only one disk is up at a time.

![Lift timing for all 20 arms](images/timing.png)

### Why 20 disks?

The original patent says "approximately 20" for 3.5" disks. One turn of the knob covers the whole stack, so more disks means a smaller angle per disk:

- With proportions like the patent's, the practical limit is about **24–30 disks**.
- A larger cam radius relative to the lever could push that to about **36–40**.
- Beyond that you'd want two rows of disks with two camshafts, or a camshaft that also slides along its axis as it turns.

The code is parametric if you want to experiment, but 20 is the tested count.

---

## Printed parts

All STLs are in `stl/` and are already oriented for printing.

| File | Qty | Print orientation | Notes |
|---|---|---|---|
| `box_x1.stl` | 1 | Upright, open top | 97 × 127 × 130 mm. No supports. Includes the slot ribs, the hinge comb, the arm rest stop, the front cam opening and the screw pad. |
| `camshaft_x1.stl` | 1 | Standing on its front collar | 26 mm across, 127 mm tall. **No supports, but use a brim.** |
| `cover_plate_x1.stl` | 1 | Flat | Holds the camshaft in place. |
| `knob_x1.stl` | 1 | Grip face down | 10 mm hex drive, 20 grip ridges, pointer notch. |
| `arm_x20.stl` | 20 | Flat | 90 × 15 × 3 mm. |
| `test_rig_3_slots/` | 1 set | As above | A 3-slot box, camshaft, cover plate and knob for checking fit cheaply. |
| `assembly_preview_not_for_print.stl` | – | – | The whole assembly with one disk raised, for viewing only. |

**Suggested settings:** PLA or PETG, 0.2 mm layers, and 3–4 walls on the arms and the camshaft.

**Tinkercad users:** these STLs import directly. If you restyle the box, don't move the hinge comb, the rest stop, the two rod holes or the cam opening. The arms and the camshaft line up with those exact positions.

---

## Hardware

| Item | Qty | Notes |
|---|---|---|
| 3 mm rod, about 124 mm long | 1 | Hinge rod. Steel or brass rod, or straight 2.85 mm filament. |
| M3 × 10 screw | 4 | Hold the cover plate on. They self-tap into 2.5 mm pilot holes. |
| M3 × 30–35 screw | 1 | Optional. Goes down the centre of the knob into the camshaft so the knob can't pull off. |

No glue is needed.

---

## Assembly

![Front end cutaway](images/front_end_section.png)

1. **Fit the camshaft.** With **no arms** in the box, slide the camshaft in through the front opening, rear stub first, until the stub sits in the hole in the back wall.
2. **Fit the cover plate.** Screw it onto the front pad with 4 × M3. It traps the camshaft's collar, which holds the camshaft in place.
3. **Fit the knob.** Push its hex through the cover plate into the camshaft. Add the centre screw if you want it.
4. **Fit the arms.** Drop one arm into each slot, lever tab on the camshaft side. Each arm rests on the stop bar.
5. **Fit the hinge rod.** Push it through the end wall, the comb teeth and every arm hub.
6. **Load the disks** and turn the knob **clockwise** (as you face it).

**To take it apart,** pull the hinge rod, lift out the arms, remove the cover plate, then slide out the camshaft.

---

## Key dimensions

All of these are constants at the top of `source/build.py`.

| | |
|---|---|
| Slots | 4 mm wide, separated by 2 mm ribs (6 mm pitch). 91 mm wall to wall, 95 mm tall. |
| 3.5" disk | 90 × 94 × 3.3 mm. Disks rest 35 mm above the inside floor, and the rim is 2 mm below the top of a resting disk. |
| Side ribs | 3 mm deep, plus deep guide ribs where the arms swing: 12 mm deep up to z = 42 on the left, 15 mm deep up to z = 64 on the right. |
| Hinge | 3 mm rod at x = 38, z = 31, left of centre so every arm rests on the stop, loaded or empty. |
| Lever tab | Extends 10 mm to the right of the hinge, bottom edge at z = 20. |
| Camshaft | Axis at x = 59, z = 16. Teeth reach 13 mm, core radius 9 mm, 18° per step. |
| Motion | 24.4° arm tilt, 21.3 mm disk lift, about 21° of knob rotation per lift. |
| Clearances | 0.3–0.5 mm between moving parts. 0.3 mm on the shaft fits. |

---

## Design history

### Starting point: reading the patent

The patent has two camshaft versions: bare radial teeth (Fig. 6), and teeth joined by webs into a "staircase" (Fig. 7). The arms in the patent are a one-piece polypropylene "lifter tree" with living hinges.

Changes for 3D printing:

- **Living hinges became a pin hinge.** Hinges that bend repeatedly fatigue in PLA and PETG. A separate arm on a 3 mm rod, guided by a comb in the floor, is simpler and lasts longer. The arm doesn't need a spring, because the disk's weight returns it.
- **No weighted arm ends.** The patent makes one end of each arm heavier so empty arms tip out of the cam's reach. Here the hinge is placed left of centre, so every arm settles on a fixed stop the same way.
- **Cam geometry from simulation.** The hinge, lever and cam sizes were chosen with a 2D simulation. The goals were a lift of about 20 mm, a smooth push, and each lift finishing within about one 18° step. A 3D check then turns the full assembly through a whole revolution looking for collisions.

### v0.1: first print

- 20 separate cam discs, each a tooth plus a stair web, stacked on a 5 mm rod with locating pegs and glued.
- The knob joined the first disc with a small peg.
- **Problem found in testing:** the arms came out of their tracks after being lifted. At full lift the ends of each arm move about 4–6 mm inward, which took them clear of the 3 mm side ribs. The only thing then holding an arm was its short hub on the rod, which has enough play for the arm to twist sideways and land on top of a rib.

### v0.2: deeper guide ribs

- The side ribs were made much deeper in the zone the arms swing through, so the arm ends stay between ribs for the whole lift.
- **Result:** the mechanism worked.
- **Remaining problems found in testing:**
  - Gluing 20 discs into a straight stack was tedious.
  - The small peg between the knob and the first disc broke, and the joint was hard to reach to glue. The workaround was gluing washers in and running the knob further out.
  - The working build in the photos and the GIF holds the cam discs together on a threaded rod through the stack instead of glue.

### v0.3: one-piece cam, front loading, hex drive

- **One-piece camshaft.** Behind each tooth is a filled step that supports the next layer up, so it prints standing on end without supports. The worst overhang is 1.5 mm. Each tooth still lies flat in the print layers, so the lever pushes along the layers, which is the strong direction.
- **Front loading.** The front wall has a 27.2 mm opening, so the whole camshaft slides in from the front. A screw-on cover plate traps its collar. There's no gluing inside the box.
- **Hex knob drive.** A 10 mm hex goes 12 mm into the camshaft, with an optional M3 screw down the centre. It replaces the fragile peg.
- The 5 mm camshaft rod is no longer needed.

---

## Known limits and ideas

- **Clockwise only.** Turning the knob backwards drives a tooth straight into a lever tip, so don't force it. A 20-notch ratchet on the knob would fix this.
- **No detent yet.** A disk is fully raised just before it drops, so it's easy to turn past it. A detent should stop the knob just before each drop. It could be combined with the ratchet.
- **Disks drop about 21 mm when released,** so there's a clack each time. The original works the same way. Shaping each tooth so the lever comes down more gradually could make it quieter.
- **Ideas for contributions:** a 5.25" version (bigger slots, same mechanism), a lid, label windows, a 30-disk variant.

---

## Modifying the design

Everything is generated from Python in `source/`.

```
pip install manifold3d trimesh shapely numpy matplotlib
cd source
python export.py                                         # regenerate the STLs into ./floppy-indexer/stl
python check.py                                          # turn the assembly through a full revolution and report collisions
FLOPPY_N=3 OUT=test PREFIX=test_ python export.py        # regenerate the 3-slot test rig
python render.py && python render_front.py               # redraw the images
```

| File | Purpose |
|---|---|
| `build.py` | All dimensions, plus the definitions of every part. |
| `sim3.py`, `make_curve.py` | 2D cam and lever simulation that produces `curve.npy`, the arm angle at every cam angle. |
| `check.py` | 3D interference check. |
| `export.py` | Writes the STLs, already oriented for printing. |

If you change the hinge, lever or cam numbers in `build.py`, change them to match in `sim3.py`, run `make_curve.py`, and then run `check.py`.

The render scripts write to `floppy-indexer/` by default, so change the paths if you're running them from elsewhere.

---

## Original patent and legal notes

This project is an independent, from-scratch design inspired by an expired patent. It is not affiliated with, endorsed by, or derived from the files of the original manufacturer.

**Original patent**

| | |
|---|---|
| Patent | US 4,609,231, *"Floppy Diskette Storage Container"* |
| Inventor | Eli Neuman, Chatsworth, California |
| Assignee | Perfectdata Corporation, Chatsworth, California |
| Filed | December 24, 1984 |
| Granted | September 2, 1986 |
| Full text | [Google Patents](https://patents.google.com/patent/US4609231A/en) |

**Patent status: expired.** Google Patents lists it as *"Expired – Fee Related"*: it lapsed on **September 2, 1990** because its maintenance fees weren't paid. Even if the fees had been paid, its term would have ended on December 24, 2004. Once a patent expires, anyone may make and use the invention.

**Copyright.** No drawings, text or CAD from the original patent or product are included in this repository. All models, code, diagrams and documentation here are original work. The patent is cited and linked for reference only.

**Trademarks.** "Perfectdata" and any other names are used only to identify the historical source of the idea. All trademarks belong to their respective owners.

*This is not legal advice. If you plan to sell copies, check your own situation.*

---

## License

This project is **fully open source**. You are free to download, print, modify, remix, share and build on it, including commercially, as long as you give credit.

- **3D models, images and documentation** (`stl/`, `images/`, this README): [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). See [`LICENSE-DESIGNS.md`](LICENSE-DESIGNS.md).
- **Source code** (`source/`): [MIT License](LICENSE).

**Attribution:** *Knob-Indexed Floppy Disk Holder* by Jasper ([@jasperhax0r](https://github.com/jasperhax0r)), after US Patent 4,609,231.

If you build one, share a photo. If you improve it, pull requests are welcome.
