# Cinema Studio — User Guide

**S.T.A.L.K.E.R. Cinema Studio** is a G.A.M.M.A. mod for making films right inside the game: place actors and vehicles, give them timed commands, record battles, set up cameras and flythroughs, change the weather and light — and watch it all through the scene cameras.

[Русская версия](guide_ru.md) · [Download](https://github.com/TRUESTALKERyt/cinema-studio-release/releases/latest) · [Trailer](https://www.youtube.com/watch?v=6HtkkE6ZUx4)

> The studio UI starts in Russian. Switch it to English in the top menu: **«Настройки» (Settings) → English** — it remembers your choice. The English UI text was translated with the help of AI and may be inaccurate in places. All screenshots in this guide use the English UI.

## Contents

1. [First launch](#1-first-launch)
2. [The studio screen](#2-the-studio-screen)
3. [Scene, Window and Settings menus](#3-menus)
4. [Layout: asset browser and the world](#4-layout)
5. [In the scene list, layers and groups](#5-in-the-scene-layers-groups)
6. [NPC properties](#6-npc-properties)
7. [Sequence: timeline and commands](#7-sequence-timeline-and-commands)
8. [Fighting from cover](#8-fighting-from-cover)
9. [Squads and groups](#9-squads-and-groups)
10. [Vehicles: BTRs and helicopters](#10-vehicles)
11. [Props, light, effects, lightning, surroundings](#11-props-light-effects)
12. [Weather and time of day](#12-weather)
13. [Baking](#13-baking)
14. [Shooting: cameras, flythroughs, cuts](#14-shooting)
15. [GoPro and cameras on actors](#15-gopro)
16. [Depth of field](#16-depth-of-field)
17. [Animation viewer](#17-animations)
18. [Hotkeys](#18-hotkeys)
19. [Files, backups and logs](#19-files-and-logs)

---

## 1. First launch

1. Install the studio (see the [README](../README.md)).
2. Start the game on DX11 (`bin\AnomalyDX11.exe` or DX11 in the launcher).
3. **Bind the overlay key.** Main menu → **Options → Control → Keybinds**, the **General** section, the **ImGui Editor** row. It is **F11** by default; I use my own key, **F8, because other programs were catching F11**.

   ![Overlay key in the controls settings](img/00_keybind.jpg)

4. Load a save and press the key you set.

**A separate save for filming.** The **Scene** menu has **Turn the current save into Cinema Studio**: extras are hidden, game time is frozen and level transitions are disabled. The mark is written into the save for good, so save to a separate slot. In such a save the Scene menu also shows **Game time frozen** and **Go to location**.

## 2. The studio screen

![The studio screen in Layout](img/02_overview.jpg)

- **Top bar** — the Scene, Window and Settings menus; on the right — the version and the scene name (an asterisk means unsaved edits).
- **Left** — the **In the scene** list: everything placed in the scene (NPCs, vehicles, props, anomalies, effects), by layer.
- **Centre** — the viewport. Click an object to select it (there are two ways to pick — by the object's box or by its icon; the switch is in the top bar, between the camera and the layers).
- **Right** — **Properties** of the selection.
- **Bottom** — the workspace tabs, and under them the asset browser or the timeline, depending on the workspace.

**Workspaces** (tabs at the bottom):

| Tab | What's in it |
|---|---|
| **Layout** | Viewport, In the scene, asset browser, properties. To put an object into the world, drag and drop it: hold the asset you need and drag it onto the level. |
| **Sequence** | Timeline: commands, cameras. |
| **Animations** | Browse every animation on a mannequin in the viewport. |
| **Weather** | Scene weather and the timeline for timelapse keys. |
| **Shooting** | Look through the scene cameras: cameras, lens settings, flythroughs, Action. In this workspace the timeline shows cameras only. |

![Workspace tabs](img/03_tabs.jpg)

**Moving around.** **F3** — free camera: **WASD** to fly, **Q / E** up / down, **1–7** speed (0.5…32 m/s), **RMB + mouse** or **numpad 4 6 8 5** to turn. **Double-click** an asset in the In the scene panel to fly to it.

**Display mode.** Top right — **Box** (pick by clicking the object's box) and **Icon** (icons under objects, pick by clicking the icon). **Shift+F1** hides the panels to preview the frame.

## 3. Menus

### Scene

![Scene menu](img/04_menu_scene.jpg)

| Item | What it does |
|---|---|
| **New scene** | Creates a new scene on the current level. Before that, choose what to do with the current scene: save it or not. |
| **Save** (Ctrl+S) / **Save as new scene** / **Save over** | Save the scene to a slot. |
| **Load** | Load a scene from a slot. |
| **Backups** | Earlier versions of the scene — one is made on every save. |
| **Scenes: rename, delete...** | The list of all scenes. |
| **Extras** | **As in game** — the game world lives its own life, these NPCs are not baked; **Traders and story NPCs** — only story NPCs and traders stay; **Nobody but actors** — a completely empty scene, all NPCs are hidden. |
| **Bake** | Bake the scene (Ctrl+B). Bake speed 1 … 1/16 — good for crowded scenes with a lot going on. Clear the bake of the current layer (Ctrl+Shift+B). |
| **Show NPC paths** | Shows the paths of all NPCs / objects. |
| **Axis moves key at playhead** | Moving the timeline and an object sets a new key. |
| **Undo / Redo** | Ctrl+Z / Ctrl+Y. |

### Window

Choose which UI elements are shown.

### Settings

![Settings menu](img/05_menu_settings.jpg)

| Item | What it does |
|---|---|
| **Frame rate** | 24, 25, 30, 50, 60 frames per second. |
| **Scene length, s** | Total length of the scene. |
| **Flythrough key step, s** | How often keys are set while recording a flythrough live. |
| **Countdown before take, s** | Pause before a take. |
| **Walk speed / Run speed, m/s** | NPC speed (applies to the whole scene). |
| **Clapper** | A red circle for 1 frame at the start of a take — for syncing frames in a video editor. |
| **Icons on buttons** | Icons in the UI. |
| **Mannequins: turn 180°** | If a mannequin walks backwards. |
| **Model preview in the world on hover** | Hovering a model in the browser stands it in front of the camera in the game. |
| **Русский / English** | UI language. |

## 4. Layout

![Asset browser](img/06_browser.jpg)

**Asset browser**: a row of icon tabs, search and tiles. **Hold a tile and drag it into the world** — the object appears where you drop it. **Search** looks through all assets.

| Tab | What's there |
|---|---|
| **Stalkers** | Every stalker model by faction. Places a live NPC — an actor you give commands to. |
| **Mutants** | Mutants. |
| **Props** | Set dressing: weapons, ammo and so on. |
| **Vehicles** | BTRs, helicopters. |
| **Light** | Light sources. |
| **Effects** | VFX. |
| **Lightning** | Plays a lightning strike with all its VFX at the right moment and place. |
| **Anomalies** | Anomalies. They deal damage and kill NPCs. |
| **Surroundings** | A flock of crows. |
| **Resident builder** | Your own character: model, faction, weapon, name; **Resident on marker** or **Scene actor in the world**. |
| **Places** | Smart-terrain jobs on the level (campfires, covers, posts) — for residents and populating levels only. |

The **Squad** field: how many NPCs one click places (up to 50). More than one — the squad is scattered around the point, already in a new group. **Mixed** — every fighter in the squad gets a different model and weapon of the faction.

**Corpse.** The **Corpse: dead from the scene start** checkbox in NPC properties — the body lies as a ragdoll from the first frame.

## 5. In the scene, layers, groups

![In the scene list](img/07_outliner.jpg)

- Objects are split by category.
- **Ctrl / Shift** — select several; **RMB** — menu: group, add to a group, remove from a group, **to layer**, hide / show, delete.
- **Eye** (hide). **Lock** (lock editing).
- **Drag** a row onto a layer header to move an NPC or vehicle to that layer.
- **Layers** let you bake in parts. More in [section 13](#13-baking).

## 6. NPC properties

![NPC properties](img/08_npc_props.jpg)

| Block | What you set |
|---|---|
| **Look** | Change model... |
| **Character preset** | Saves your settings of the selected NPC. |
| **Faction** | The NPC's faction. |
| **Weapon** | The actor's weapon. |
| **Position / start** | The NPC's position in the world. |
| **Run** | Two styles: combat and marching. |
| **No flashlight / Tracers** | Removes flashlights at night / adds tracers to the NPC's fire. |
| **Damage: real bullets kill** / **Health, %** | Lets the NPC take damage / how much health the NPC has in the scene. |
| **Bullets deal no damage** | Bullets pass through the NPC. |
| **Survives anomalies** | The NPC ignores the anomalies placed on the level by default. |
| **AI fight: fights on its own after its commands** | The fight is handed fully to the game's AI. |
| **Corpse: dead from the scene start** | The NPC is part of the scenery. |
| **Layer** | Which layer the NPC belongs to. |
| **Respawn** | Respawns the NPC with your edits. |

## 7. Sequence: timeline and commands

![Sequence](img/09_sequence.jpg)

The ruler shows all the actors' actions in the scene.

**Toolbar above the timeline:** Staging / Shooting, Cameras (show camera rows), Save, **Set key** (Ctrl+F10 / Enter), F3 — free camera.

**Moving along the timeline:** to range start, previous key (Ctrl+Left), play / pause, next key (Ctrl+Right), to range end, Loop range, frame, zoom out / zoom in / fit.

**Keys and blocks.** RMB — Go to key, Delete. Drag a command block as a whole, or by its edges to set its length. The ◀ ▶ arrows on a row jump to the previous / next key or block. Key interpolation: Constant, Linear, Auto (spline).

### NPC commands

![NPC commands](img/10_npc_commands.jpg)

NPC properties have **Commands at playhead**. A command is placed at the current timeline time.

| Command | What it does |
|---|---|
| **+ Run / + Walk / + Wounded** | Moves to a point with the matching animation. |
| **+ Crouch / + Stand**, **+ Pose** | Adds a specific pose and animation from the list. |
| **+ Engine fights** | Hand the fight over to the game's AI. |
| **+ Own animation (paste)** | An animation by name from the clipboard. |
| **+ Throw at point** | A grenade at a point; the grenade type is in the list to the left of the button. |
| **+ Fight from cover** | See [section 8](#8-fighting-from-cover). |
| **+ Go prone and fire** | Lies down at the chosen spot and fires. |
| **Interaction** (expand) | The target picker on top: a fighter, a vehicle or a group. The buttons depend on the target. |
| **+ Aim / + Fire** | Aim at the NPC; a burst of the set length (an RPG fires once at a vehicle). Mutants get the same under other names: **+ Look / + Attack**. |
| **+ Kill** | The target dies; you can pick the **death** animation. |
| **+ Grenade / + Grenade at the group / + Kill the group** | An explosion with a kill radius; the group dies at once or **one by one**. |

![Interaction: target and commands](img/10b_interaction.jpg)

Command properties: length, target, point, **Run now** (test without baking) and **Delete**.

## 8. Fighting from cover

![Fighting from cover](img/11_cover.jpg)

**+ Fight from cover** → click in the game world. The NPC runs up and takes cover behind it. Properties:

- the **cover spot** (on the AI mesh or not), the **loophole heading**;
- **Position**: where the NPC fires from;
- **Fire, s** / **Fire direction** — at the target or **Set by click**;
- the time line — how long the whole action takes;
- **Then get up and charge / Then vault over and charge** — what the NPC does next.

## 9. Squads and groups

![Squad commands](img/12_squad.jpg)

Select several NPCs (Ctrl / Shift) — **Commands for all at playhead** appear in Properties at once. **Group them** turns them into a lasting squad (or a mutant pack).

- damage and health for all, AI fight for all;
- **Formation**: as they stand, column, line, wedge; **Spacing**, **Time spread** (each starts a little after the other);
- **Run**: marching, combat, firing; + Run / + Walk / + Crouch / + Stand;
- target: + Aim, + Fire 2 s, + Grenade (first one throws), **+ From cover (2 clicks: a line)** — fighters line up along it.

## 10. Vehicles

![Vehicle properties](img/13_vehicle.jpg)

The **Vehicles** tab in the browser: **helicopters** (Mi-24) and **ground** vehicles (BTR). Click in the world where it appears; a helicopter appears above the point at height.

- **Start**: position, heading, height above ground;
- **Move by keys** or with **blocks**;
- **Fire at** a target or a point: rockets and the machine gun deal damage;
- **Wreck** — the helicopter **burns and falls** or **explodes in the air**; the wreck burns for N s. A vehicle can only be destroyed with the matching command.

## 11. Props, light, effects

**Props.** Position, heading, pitch, roll, scale; several props — **Group**. **Prop animation by keys**: Set key, the path is shown in the world (Ctrl+click on it adds a key), Hide / Show from playhead, **Attach at playhead** to an actor's bone.

**Light.** Lighting fixtures.

**Effects.** VFX.

**Lightning.** Strike lightning at the right place and the right time.

**Surroundings.** A crow flock to fill the frame.

**Campfires** (in **Places**): Light all nearby / Put out all nearby, **Seat people...** — fighters of a faction sit around the fire.

![Light and effects](img/14_light_fx.jpg)

## 12. Weather

![Weather](img/15_weather.jpg)

The **Weather** tab:

- **Take the game weather and edit** — set the scene's own weather;
- **Preset** — change the weather preset;
- **Lightning** — **Strike now** sets a key on the timeline;
- parameters by group: **Sun** (colour, shafts, preset), **Sky** (colour, rotation, texture), **Ambient** (colour, hemisphere, sounds), **Fog** (colour, distance, density, far plane), **Clouds**, **Rain**, **Wind** (velocity, direction, tree sway), **Storm** (thunderbolts, period, duration), **Water**. Each has **Back to the base value**;
- **Timelapse**: Set key — weather keys on the Weather row of the timeline.

## 13. Baking

![Baking and layers](img/16_bake.jpg)

**Ctrl+B** plays the scene live once from the range start to the end and records what the NPCs do. After the bake each NPC is replaced with a mannequin that repeats all the original's actions.

- **Bake speed** 1 … 1/16 — the world is slowed during the run, more frames are recorded, so falls and fast moves stay smooth.
- The **Layers:** strip in the top bar: all and the layer numbers, an **asterisk** — the layer is baked, + — a new layer.
- **Show baked** (Ctrl+Shift+B) — clears the bake of the current layer so you can edit.
- **Layers**: all the layers of the scene.
- **Take shift** — for small fixes: instead of re-baking the scene, move the baked block to where it should be.

## 14. Shooting

![Shooting: clean screen](img/17_shoot.jpg)

**Shooting** — the workspace for setting up cameras.

**Camera window (F4):**

![Camera window](img/18_camera_window.jpg)

The window is split into steps:

- **1. What we see** — Free flight, Still frame, or a scene camera / flythrough; **+ New camera**. **V** hides the whole UI.
- **2. Flythrough** — the chosen flythrough and its key count, Delete flythrough, **Key from view (Ctrl+F10)**; new ones — New flythrough by keys, Record a flythrough by flying.

   **GoPro**, **Depth of field**, **3. Close-ups: near clip** — see sections 15 and 16.

- **Show the flight path in the world** — shows the flythrough spline.
- **Smooth stop at the last key** — the camera eases to a stop at the last key.

**Recording a flythrough live:** Shift+Ctrl+F12 starts / stops; fly with the free camera and keys are set every N s (the Flythrough key step setting). **Space** pauses the world and the recording: line up the angle and fly on. **P** — smoothing of movement and turning.

**Lens** — focal length buttons; **Insert / Delete** — FOV, **numpad 3 / 2** — roll, **R / F** — reset roll / FOV.

**Action** (Ctrl+M) — starts the take.

![Flight path in the world](img/19_flythrough.jpg)

## 15. GoPro

![GoPro](img/20_gopro.jpg)

**GoPro - camera on an actor** — pick the bone to mount on, then adjust the angle with **WASD**.

**Flythrough on a bone** — Ctrl+F10 sets a key on the current bone. Here the bone works as "rails" for the camera.

## 16. Depth of field

The Camera window has a **Depth of field** section. The **Focus blur** checkbox turns DOF on.

- Sliders set the aperture and the focus distance.
- **Foreground** — the foreground is in focus. **Background** — the background is in focus.
- **Focus key on the timeline** — sets a key on the timeline to change the DOF during the scene.

**Close-ups: near clip** — for close shots, so the camera doesn't cut into textures.

![Depth of field](img/21_dof.jpg)

## 17. Animations

![Animation viewer](img/22_anims.jpg)

The **Animations** tab — every animation available in the game, on a mannequin for preview.

## 18. Hotkeys

The full list is in **Window → Hotkeys**.

| Key | Action |
|---|---|
| F3 | Free camera on / off. |
| W A S D, Q / E | Movement. |
| 1 – 7 | Fly speed. |
| Numpad 4 6 8 5 | Turn (in the overlay also RMB + mouse). |
| Numpad 3 / 2 | Roll. |
| Insert / Delete | FOV + / − |
| Numpad − / + | FOV change speed. |
| R / F | Reset roll / FOV. |
| P | Smoothing of movement and turning. |
| Space | Play / pause. |
| Shift+Ctrl+F12 | Flythrough recording start / stop. |
| Ctrl+F10 | Set a camera key. |
| F4 | Camera window in Shooting. |
| Ctrl+M | Action / stop. |
| Ctrl+B | Bake the scene / stop. |
| Ctrl+Shift+B | Clear the bake. |
| Ctrl+Z / Ctrl+Y | Undo / redo. |
| Shift+Left / Right | Jump 5 s. |
| Home / End | Range start / end. |
| I / O | Range start / end at the playhead. |
| \ | Fit range. |
| Enter | Key at playhead. |
| Ctrl+S | Save. |
| MMB | Scroll; Alt+wheel — zoom. |
| Shift+F1 | Hide panels. |

## 19. Files and logs

- **Scenes:** `Anomaly\appdata\cinema\scene_N.lua`, bakes — `scene_N.bake`.
- **Backups:** `Anomaly\appdata\cinema\backups\scene_N` — Scene menu → Backups.
- **Studio log:** `Anomaly\appdata\cinema_studio.log` — starts fresh on every launch; the three previous ones are `cinema_studio.1.log` (the last one) … `.3.log`.
- **Engine crashes:** `Anomaly\appdata\logs\xray_<name>.log`.

Found a bug? Send the log and describe what you were doing when it broke.
