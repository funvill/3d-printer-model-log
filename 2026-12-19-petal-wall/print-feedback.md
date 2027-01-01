# Feedback from the first full print

These were the notes in issue #1 of the old `3d-wall-art` repository, copied here when the project moved. File paths are as they were then: `site/` is now `editor/site/`.

Feedback from printing and assembling a complete wall made with **version 1.0.8** of the generator. All of the parts were printed; tiny zip ties (zap straps) joined the bases instead of the M3 bolts.

**Design:** [open it in the generator](https://blog.abluestar.com/petal-wall/#v=1.0.8&rings=2&tipCurl=0.3&extraReach=0&numbers=false&seed=0) (generator 1.0.8, `preset.json` from 2026-12-14). Hex outline, 2 rings, 19 bases, 19 petal pieces, agave leaf, tip curl 0.3, **Numbers on bases off**, seed 0, everything else at its default.

Nothing has been changed yet. Each point below has the feedback as written, what the code does today, and suggestions to choose from.

---

## 1. Bases printed as many small pieces

> The base could have been printed in a few larger pieces instead of many small pieces.

**What the code does now**

- Every base is its own 50 mm hex cup (`site/src/base.js`). Neighbours join with a cone peg and socket plus an M3 bolt and nut on every shared face. This design needed 42 bolts and nuts.
- `plates/` lays the separate bases out on a 250 × 210 mm bed: 19 bases took two plates.
- The 19 bases together span about 257 × 223 mm, so the whole panel can't print as one piece on that bed. Groups of bases can.

**Suggestions**

- Add a "bases per piece" setting: single (as now), rows, or clusters. The joints inside a piece become solid shared walls, and the cone pegs, bolts and wire gaps stay only on the outside edges of each piece.
  - A cluster of 7 (one base and its ring) is about 150 × 144 mm and fits the bed. A 19-base wall would then be one 7-cluster plus two 6-base pieces.
  - Rows are simpler to lay out. A 5-base row is exactly 250 mm wide, the full bed width, so rows of 4 or fewer are safer.
- **Trade-offs:**
  - A big, flat 2 mm plate warps more than a small one, and one failed print wastes more plastic.
  - The wall loses its "any base fits anywhere" modularity.
  - The generator would need a check that each piece fits the bed.
- The zip ties worked as joiners. If they become the plan, the bolt holes (3.4 mm) and nut pockets could become proper zip-tie slots: a slot each side of the joint with a channel between them, sized for a 2.5 mm tie.

## 2. Filament pins fall through the base

> Using Filament as the connector between the petals and the base was an okay idea, but because the bottom of the filament holes are open in the bases, the filament sometimes falls through the bottom of the base, making it hard to know if it's actually connected into the petal. I think I'll need to use glue to attach the filament rods to the flowers petals side before putting them into the base.

**What the code does now**

- Since 1.0.7 a petal has three 1.75 mm filament pins. The holes in the petal's foot are blind, 4 mm deep.
- In the base, the four corner holes **go right through**, on purpose, so a pin cut too long just pokes out the back (`plainBase` in `site/src/base.js`). Only the two holes over the cleat posts (top and bottom) have a floor.
- Step 4 of `assembly_order.txt` already says "glue 3 into the holes under each petal's foot. Then press the petals in". So the glue-first order is intended, but it's easy to miss, and nothing in the parts stops a loose pin from dropping through.

**Suggestions**

- Give every base hole a floor 5.5 mm down: the 5 mm the pin goes in plus 0.5 mm spare. That is the same depth as the post holes. A dropped pin then stays put, and a pin cut too long shows as a petal that won't sit flat. Cutting the pins to 9 mm as the sheet says (8 to 10 mm) leaves room.
- Make the petal hole a light press fit (0.05 mm clearance instead of 0.15) and leave the base hole looser. The pin then stays in the petal without glue while you work, and pulls out of the base. That needs a separate clearance for each fit; one setting currently sizes both, as well as the cone sockets.
- Make the glue step stand out on the order sheet, with "glue the pins into the petals the day before" as a step of its own.
- Add a "pin fit" row to the test pack: a petal-foot coupon and a base coupon, so the push-fit and the glue fit can be tried before printing 19 of each.

## 3. Petal IDs are hidden under the foot

> Because the ID numbers are on the petal's base I have to disconnect and reconnect the petals from the base to be able to tell which number is which.

**What the code does now**

- Every petal has its number and an up triangle cut 0.6 mm into the **underside** of its foot (`plateMarks`). They can't be seen once the petal is on its base.
- This design had **Numbers on bases** off, so the bases carry no numbers at all. When numbers are on, a base has its own number and its neighbours' numbers inside the cup, seen from behind, but still none on the front.
- Small wording bug: step 4 says "the petal number beside it matches the base". With numbers off there is no number on the base to match.

**Suggestions**

- Also put the ID on a **side face of the hex foot**. The foot is 6 mm tall, enough for 4 mm digits recessed into a vertical face, which prints cleanly. You can read it with the petal in place, and the up triangle can go on the same face.
- Or put the ID on the back of the petal, near its root, where it can be seen from the side.
- With **Numbers on bases** on, also mark the base where it shows on the front: on the rim of the cup beside the foot, on the face that matches the foot's ID face.
- If petals become types (point 7), the mark becomes a big type letter, which is easier to read than a 2-digit number.
- Fix the step 4 wording when numbers are off: "the number under its foot matches the petal map".

## 4. The petal tips are all slightly different

> All of the tips of the flowers are slightly different at its pointiest point. I think the petal needs to have a rounded tip, not a pointy tip.

**What the code does now**

- The agave outline narrows to **zero width** at the tip (`outline()` in `site/src/petalShape.js`); Tip sharpness only changes how fast it gets there. The petal's thickness tapers toward the edges too.
- So every tip ends in a point narrower than the nozzle, printed on the last few tiny layers at the top of an 70–80 mm part. The slicer drops or merges whatever is thinner than a line width, a little differently on each petal. Tip curl bends each tip a different amount as well.
- The thin-wall check skips the thinnest 1% of each part ("every sharp edge runs out to nothing"), so it never reports this.

**Suggestions**

- Add a **tip radius** setting, defaulting to about 1.5 mm. The outline stops narrowing at that half-width, ends in a semicircle, and keeps at least two nozzle widths (about 0.9 mm) of thickness right to the end. Every tip then prints the same, and a rounded tip suits the succulent look.
- Or keep the point but stop the outline at the first width a slicer can print (about 0.8 mm), so the tip is a small flat end and not left to chance.
- In the slicer meanwhile: set a minimum layer time (or slow down small layers), add extra cooling, and turn off "detect thin walls" and "ironing" for the petals.

## 5. Little room for the LED's spare wire

> The base barely fits the LED, making it hard to put the excess wire on the LED cable wrapped around the LED base so it can fit into the bases of the together base.

**What the code does now**

- The cup is 16 mm deep with a 2 mm plate and 3 mm walls, so the inside is about 44 mm across the flats and 14 mm deep. 16 mm is the smallest Depth the page allows (the setting runs from 16 to 40).
- The LED box is 22 × 20 × 10 mm and hangs from the back of the plate. That leaves roughly 10 to 12 mm to the wall each side, less where the corner bosses, the two cleat posts and the nut pockets stick in, and about 4 mm behind the box.
- The wire leaves through a 6 × 6 mm gap in the middle of each face.

**Suggestions**

- Print at a greater **Depth**: 20 to 24 mm adds a 6 to 10 mm deep space behind the LED box for a coil of spare cable. A second bolt per face starts at 26 mm. Consider raising the default from 16 mm.
- Shape the inside of the cup for the cable: a ring-shaped channel around the LED box at the back, or a smaller corner boss on the corners that have no cleat post.
- Make the wire gaps larger (8 × 8 mm) so a bundle of spare cable can pass between bases, not only one cable.
- Note in the order sheet how much cable each base holds, so the LED string's spacing can be chosen to match (about 50 mm per base, plus the coil).

## 6. The LED mount works well

> The bases LED mount works well. It snaps in really nicely.

Good to hear. The LED hole is the **LED hole** setting (12.2 mm), and the snap tabs on the LED go through it. Keep this as it is, and note in `docs/spec.md` that a full print confirmed this fit, so later changes to the base keep it.

## 7. Why print every petal individually?

> There seems to be only two styles of petals (towards face, and towards corner), I am not sure why I needed to print all of the petals individually. Think of a way to simplify the printing by giving the different styles a count and a type.

**What the code does now**

- In this design all 19 petals really are different, but only because of a deliberate random jitter. `petalPlan` in `site/src/pose.js` gives every petal its own length (±8%), tilt (±4°) and turn (±8°) from the seed, so no two match.
- Without the jitter, each petal depends only on how far its base is from the centre and which way it faces, and many repeat. Bases at the same distance and the same angle to the hex (counting mirror images) get the same petal:

  | Rings | Bases | Petal types (no jitter) | How many of each |
  | --- | --- | --- | --- |
  | 1 | 7 | 2 | 1 + 6 |
  | 2 (this wall) | 19 | 4 | 1 + 6 + 6 + 6 |
  | 3 | 37 | 6 | 1 + 6 + 6 + 6 + 6 + 12 |
  | 4 | 61 | 9 | 1 + 6 + 6 + 6 + 6 + 12 + 6 + 12 + 6 |
  | 5 | 91 | 12 | 1 + 6 + 6 + 6 + 6 + 12 + 6 + 12 + 6 + 6 + 12 + 12 |

- For this wall those are the centre cluster, the 6 inner-ring petals, and two kinds in the outer ring. The two outer kinds are the corner-facing and face-facing ones you noticed.
- Groups of 12 are mirror pairs, 6 of each hand: two STLs, not one.
- **Exceptions:** Spiral twist other than 0, Sweep across, and the rectangle and round outlines all break some of these repeats, and the counts would be larger.

**Suggestions**

- Add a **Variation** setting from 0 to 1. At 0 every petal of a type is identical; 1 is the current look.
- Export **one STL per type** with a count, such as `petal_B.stl` (print 6), and lay out the print plates by type.
- Under the foot (and on its side, see point 3), mark the type letter instead of a unique number. A type's petals are interchangeable, so the map would show the type letter and the arrow in each hex. The insertion order stays per position on the map.
- Keep some variety without unique parts: apply the jitter per type, not per petal.
- **The catch:** the hand-carved look comes partly from every petal differing. With 6 identical petals in a ring, the wall looks more regular. Showing both versions in the page would make the choice easy to judge.

---

Suggestions only; nothing has been changed. The plan is to agree which of these to do, then make each change as its own version (1.0.9 onward).

<img width="958" height="1273" alt="image" src="https://github.com/user-attachments/assets/09442ad5-712c-4adc-b0ac-41737a293374" />

<img width="958" height="1273" alt="image" src="https://github.com/user-attachments/assets/7f4627ee-e7ea-4673-9bff-06d2c4ba7319" />

<img width="958" height="1273" alt="image" src="https://github.com/user-attachments/assets/3e4dd208-5663-4818-9ac0-421fee6380f7" />

<img width="958" height="1273" alt="image" src="https://github.com/user-attachments/assets/871b8b1a-6532-4c1c-85fa-193c5a9dc2b8" />

---

# Follow-up notes

## Other ways to fix these

The issue above lists changes to the current design. These are different kinds of fix: most remove the cause instead of adjusting the part. My pick for each point is marked ★. The photos support points 1, 2 and 5: zip ties at every joint, a pin poking through the front of a base, and spare LED cable looped across the back.

**Where this stands:** point 7 is built in **1.0.9**, but it is not published yet; the live generator is still 1.0.8. Nothing else has changed.

### 1. Bases printed as many small pieces

- ★ **Make the back panel a flat cut sheet.** The generator already writes a DXF for the cleat. It could also write one for a 3 mm plywood, hardboard or acrylic sheet, with an LED hole and pin holes for every base. The bases become plain hex rings with no plate, glued or clipped onto the sheet. They print faster, the flat sheet can't warp, and there are no joints between bases and no bolts or ties. *Cost:* a laser cutter or CNC, or a jigsaw and a drill with the DXF as a template.
- **Sliding dovetails on the faces of each base, running front to back.** Each base slides in from behind beside its neighbours, in any order, with no hardware. *Cost:* it needs a test-pack coupon, and the 3 mm walls may be too thin for a strong dovetail.
- **Glue the bases together for good.** The cone pegs line them up, a drop of CA glue sets each joint, and the bolt holes go. *Cost:* a broken base can't be replaced.

### 2. Filament pins fall through the base

- ★ **Put the pins in the base, not the petal.** Fix them in the base, with a floor under each hole, so they stand up out of the cup. You can see all three before the petal goes on, and the petal just drops onto them. The step becomes "check three pins stand up" in place of "glue pins into a hidden hole".
- **Close the bottom of each base hole with a single layer.** A 0.2 mm skin holds a pin that drops in, but a pin cut too long pushes through it, so today's intent (a long pin pokes out the back) stays.
- **Use small magnets instead of pins.** Two 6 × 2 mm disc magnets per foot, in pockets in the petal and the base: about 40 for this wall. Petals snap on, come off to read IDs or swap, and nothing can fall through. *Cost:* buying magnets, and getting the polarity right.

### 3. Petal IDs are hidden under the foot

- ★ **Use the map as a sorting mat.** `assembly_map.svg` prints at 1:1. Put each petal on its hex as it comes off the printer, then carry them to the wall in that layout. It needs no code, only a line on the order sheet. With petal types (1.0.9, Variation 0), any copy fits any hex with its letter, so only the pile matters.
- **A break-off label tab.** Each petal gets a small flag with its number, joined to the foot by a thin bridge you can see from the front. Snap it off once the petal is in. *Cost:* a small mark where it breaks off.
- **Make wrong petals impossible to fit.** Key each ring's foot, for example with a notch in a different place, so a petal only fits bases of its ring, and nothing needs reading. *Cost:* the bases stop being identical.

### 4. The petal tips are all slightly different

- **1.0.9 already removes half the cause.** At Variation 0, every petal of a type has the same geometry. What's left is print noise on the last tiny layers.
- ★ **End the tip at a fixed thickness of material**, sized in nozzle widths, so the slicer lays down the same lines on every petal. This differs from the tip radius above: it depends on the nozzle, not the shape.
- **Print the tips at the same time.** Petals of one height on a plate finish their tips on the same final layers, with the same cooling and timing. Plates already group petals by type.

### 5. Little room for the LED's spare wire

- ★ **Keep the spare cable behind the panel, not inside the cups.** The cleat already holds the panel 10 to 12 mm off the wall (`CLEAT_T` = 11; the spec leaves this gap for wiring). Small printed hooks or clips on the back of the bases would hold neat loops there, in place of the loose ones in the photo.
- **Buy LED strings with spacing to match.** Base centres are 50 mm apart. Bullet pixel strings are sold with custom spacing, or a standard one can be cut and re-soldered, leaving no spare wire. *Cost:* sourcing or soldering.
- **A cable bobbin on the LED holder.** A printed spool around the LED box takes up the slack the same way in every base.

### 6. The LED mount works well

Nothing to change.

### 7. Petal types (built in 1.0.9, not yet published)

1.0.9 adds a **Variation** setting (0 to 1, default 1, so existing links and presets rebuild the same wall). At 0, petals that come out the same are grouped into types: one file per type with a count (`petal_A.stl` and so on), the type letter under the foot, and the letter and growth arrow in each hex of the map. This wall becomes 4 files: A ×1, b ×6, C ×6, d ×6.

**Correction to the table above:** with the hex outline, 3, 4 and 5 rings give **7, 11 and 16** types, not 6, 9 and 12.

What types leave open, and other ways to handle it:

- Mirror pairs still need two files; one part can't be printed as its mirror image.
- The wall looks more regular. To keep some variety without unique parts:
  - **A few variants per type:** 2 or 3 jittered versions of each type, printed 2 or 3 times each.
  - **Vary only the tip:** keep the foot and body identical and vary the tip curl, which is out of the way of the fit.

### Overall pick

A cut back sheet with the pins standing in it (points 1 and 2 together), the map as a sorting mat (point 3), and hooks behind the panel (point 5). Those remove the problem instead of reducing it.

