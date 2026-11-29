# AllPie — Pie Menus Everywhere

**AllPie is a context-driven radial and marking menu system for Blender.** It is designed around fast access to frequently used operations, consistent spatial layouts, and workflows that work well with a pen or display tablet.

## Installation

After AllPie is published, install it from **Blender Preferences → Get Extensions** by searching for **AllPie**. For a local package or a pre-release build, use **Install from Disk** and select the AllPie ZIP archive. Open AllPie Preferences after installation to configure its menus, shortcuts and radial appearance.

See [changelist.md](changelist.md) for version-by-version release history.

## Philosophy
AllPie is built around three ideas:

**Frequency** — Frequently used operations should be easy to reach.

**Context** — Related operations should be grouped into focused menus instead of one large command list.

**Spatial Memory** — Menu positions stay consistent so frequently used operations can become muscle memory.

AllPie is especially aimed at workflows where one hand stays near the keyboard while the other hand remains on a pen tablet or display tablet.
## Design for Tablet Workflows
AllPie is designed to reduce the need to move between the mouse or pen and a large collection of keyboard shortcuts.

The goal is not to replace every Blender shortcut. Instead, AllPie concentrates frequently used tools into consistent spatial menus so that the same hand movement can become a repeatable action.

This is particularly useful for pen-display workflows where one hand remains on the tablet and the other hand controls a small set of modifier keys and menu hotkeys.
## How the Radial Menu Works
AllPie uses an **8-slot radial layout**.

Press an AllPie hotkey and move the mouse in the direction of the desired slot. Holding the key opens the visible pie menu. Releasing the key executes the active slot.

AllPie also supports quick **marking-style gestures**. Before the full pie is opened, the mouse movement is shown as a short gesture line with markers at the center and endpoint. This allows frequently used operations to be selected through spatial movement rather than visually searching the menu every time.

### Editor and Mode Contexts

A menu's **AllPie context** determines where its shortcut can open the radial menu. It is separate from the Blender context requirements of the operator assigned to an individual slot. AllPie does not duplicate Blender's operator-poll rules: Blender decides whether the selected operator can execute in the current context.

AllPie supports these 3D Viewport mode contexts:

- **Object Mode**
- **Mesh** — Mesh Edit Mode
- **Sculpt**
- **Texture Paint**
- **Vertex Paint**
- **Weight Paint**

It also supports these editor contexts:

- **UV Editor** — a distinct AllPie context for Blender's UV editing workspace. It remains available independently of Object Mode or Edit Mode; individual operators determine whether they can run.
- **Image Editor** — one parent context with a selectable subcontext: **View**, **Paint**, **Mask**, or **All Modes**. A menu set to one mode opens only in that mode. **All Modes** makes it available in View, Paint and Mask. New Image Editor menus default to View; menus migrated from older configurations use All Modes to preserve their previous availability. Menus in different specific subcontexts can reuse the same shortcut; an All Modes menu overlaps those subcontexts and is checked by shortcut validation.
- **Node Editor** — one shared context for the Shader Editor, Geometry Nodes, Compositor and Texture Node editors. These editor types do not currently have separate AllPie subcontexts.

Blender uses the same underlying Image Editor space for UV editing and ordinary image viewing. AllPie resolves **UV Editor** separately from the Image Editor's View/Paint/Mask subcontexts, so the Image Editor mode-switching menu does not appear in UV editing.

The editor contexts use the same radial interaction, Main Slots and optional Spaced Slots as 3D Viewport menus.

### Common Menus: 2D and 3D

**Common** keeps one menu definition, one menu ID, one shortcut and one set of slots. The **2D Views** checkbox selects which registration group that menu uses:

- **Unchecked — Common 3D:** Object Mode, Mesh, Sculpt, Texture Paint, Vertex Paint and Weight Paint.
- **Checked — Common 2D:** UV Editor, Image Editor and Node Editor.

The groups are mutually exclusive. One Common menu registers in either the 3D group or the 2D group, never both. Common 2D is available throughout the Image Editor's View, Paint and Mask subcontexts. Because it spans all three modes, shortcut validation checks it for overlaps with mode-specific Image Editor menus. Common menus appear once in the menu list and are identified as **Common 2D** or **Common 3D**.
### Spaced Menus
Some pies have a secondary **spaced menu**. While a pie is active, pressing `Space` switches between the normal menu and its secondary menu.

The current secondary menus are used for:

- Edit Mode Edge
- Edit Mode Vertex
- Edit Mode Face
- Edit Mode Selection
- Sculpt Mode Essential Brushes
- Sculpt Mode Mask
## Radial Menu Settings
The addon preferences provide controls for the radial menu itself, including:

- Key hold time - how long you have to hold the key before menu appears.
- Pie menu deadzone - how far you have to move the mouse before the slot is selected.
- Mark color
- Slot color
- Active slot color
- Font color
- Active font color
- Outline color
- Separate colors for spaced menus

This allows the visual behaviour of the pies to be adjusted without changing the menu implementation.

## Workflows

The bundled workflow set is currently focused on the 3D Viewport:

- Object Mode
- Mesh Edit Mode
- Sculpt Mode
- Texture Paint
- Vertex Paint
- Weight Paint

The shared **Mode**, **View** and **Shading** menus are stored once as Common 3D menus and registered across the six 3D Viewport mode contexts. Object, Mesh Edit and Sculpt retain their additional workflow-specific menus.

UV Editor, Image Editor and Node Editor are supported menu contexts and use the same radial engine. They can be configured independently in the Menus editor. The bundled Image Editor **Mode** menu lets users switch between View, Paint and Mask; it is separate from the Common 3D Mode menu.

## Object Mode
Object Mode currently includes pies for:

- Add Object 
- Add Modifier 
- Subdivision
- Apply Transforms
- Selection & Hide
- Tool Select
- View
- Shading
- Mode

The Add Object provides quick access to common primitives as well as Blender's Add menu and Add-menu search.
The Add Modifier provides direct access to frequently used modifiers such as Array, Subdivision, Mirror, Multires, Solidify, Displace and Shrinkwrap, together with modifier search.
The Subdivision pie provides quick controls for subdivision levels, render levels, viewport/edit/render visibility and cage display.
## Edit Mode
Edit Mode is the main focus of AllPie.

Blender naturally separates mesh editing into three selection contexts:
**Vertex → Edge → Face**

AllPie gives each context its own dedicated pie so the available operations stay relevant to the selected geometry.
### Edit Mode pies

- Vertex
- Edge
- Face
- Selection & Hide
- Deletion
- Merge & Separate
- Tool Select
- UV
- Origin
- Subdivision
- View
- Shading
- Mode

The Vertex, Edge and Face pies contain geometry-specific modelling operations such as extrude, bevel, merge, fill, loop operations, inset, face shading and other commonly used mesh tools.
The Edit Mode space menus provide additional focused workflows without requiring another permanent keyboard shortcut.

## Sculpt Mode
Sculpt Mode has the largest collection of workflow-specific menus.
### Sculpt Mode pies

- Essential Brushes
- Paint Brushes
- Brush Settings
- Remesh
- Symmetry
- Multires
- Tool Select
- Visibility
- Mask
- View
- Shading
- Mode

### Essential Sculpt Brushes
The Essential Brushes pie is configured from the **Menus** preferences page, using the same slot editor as other menus. Search for an Essentials brush action and assign it to a normal or spaced slot. The normal menu has eight slots; the spaced menu reserves its first slot for Blender's Asset Shelf and uses the remaining seven for brush actions.

### Brush Asset Actions

Brush assets are captured from Blender's Asset Shelf through the regular **Add to AllPie Menu** context-menu workflow. The captured `brush.asset_activate` action is a normal reusable AllPie operator preset and can be assigned to any menu. No special menu type is required.

### Brush Settings

The Sculpt Brush Settings pie provides access to Blender's brush panels and several frequently used controls, including automasking and stabilised stroke settings.
### Mask workflow

Sculpt Mode also includes a dedicated Mask pie for common mask operations such as inversion, clearing, sharpening, smoothing, contrast changes, growing and shrinking.

Its spaced menu provides additional mask workflows such as cavity masks, facesets from masks, masking from Edit Mode, mask extraction, mask slicing and mask-from-faceset operations.

## Shared Menus
Several workflows reuse common pies so the same spatial interaction remains consistent across Blender modes.
### Mode
The shared Mode menu provides quick access to:

- Object Mode
- Edit Mode — Vertex Select
- Edit Mode — Edge Select
- Edit Mode — Face Select
- Sculpt Mode
- Texture Paint
- Vertex Paint
- Weight Paint

### View
The shared View menu provides quick access to:

- Top
- Front
- Right
- Bottom
- Left
- Back
- Camera
- View Selected

### Shading
The shared Shading menu provides access to Blender's shading panel plus quick switching between:

- Wireframe
- Solid
- Material Preview
- Rendered
- Studio
- Matcap
- Flat

## Keybinds & Customisation
AllPie keybinds are configurable from the addon preferences.

Each menu shortcut is assigned through Blender’s native keymap event field. Click the shortcut button, then choose a keyboard or mouse event with its modifier combination. Shift, Ctrl, Alt, OSKey and Hyper are supported. Use the X button beside the shortcut to leave a menu unassigned. Changes remain in the editor draft until Apply is pressed.

### Default Object Mode Keybinds

| Key          | Menu             |
| ------------ | ---------------- |
| `Ctrl + Tab` | Mode             |
| `Shift + Q`  | Modifiers        |
| `Ctrl + Q`   | View             |
| `W`          | Tool Select      |
| `A`          | Selection & Hide |
| `Shift + A`  | Add Object       |
| `Ctrl + A`   | Apply Transforms |
| `D`          | Subdivision      |
| `Z`          | Shading          |

### Default Edit Mode Keybinds

| Key          | Menu             |
| ------------ | ---------------- |
| `Ctrl + Tab` | Mode             |
| `1`          | Vertex           |
| `2`          | Edge             |
| `3`          | Face             |
| `Ctrl + Q`   | View             |
| `W`          | Tool Select      |
| `A`          | Selection & Hide |
| `Shift + S`  | Origin           |
| `D`          | Subdivision      |
| `X`          | Deletion         |
| `M`          | Merge & Separate |
| `U`          | UV               |
| `Z`          | Shading          |

### Default Sculpt Mode Keybinds

| Key          | Menu              |
| ------------ | ----------------- |
| `Ctrl + Tab` | Mode              |
| `1`          | Essential Brushes |
| `2`          | Paint Brushes     |
| `Ctrl + Q`   | View              |
| `W`          | Tool Select       |
| `E`          | Visibility        |
| `R`          | Remesh            |
| `A`          | Mask              |
| `S`          | Symmetry          |
| `D`          | Multires          |
| `Z`          | Shading           |
| `X`          | Brush Settings    |

### Default Texture Paint Keybinds

| Key          | Menu    |
| ------------ | ------- |
| `Ctrl + Tab` | Mode    |
| `Ctrl + Q`   | View    |
| `Z`          | Shading |

### Default Vertex Paint Keybinds

| Key          | Menu    |
| ------------ | ------- |
| `Ctrl + Tab` | Mode    |
| `Ctrl + Q`   | View    |
| `Z`          | Shading |

### Default Weight Paint Keybinds

| Key          | Menu    |
| ------------ | ------- |
| `Ctrl + Tab` | Mode    |
| `Ctrl + Q`   | View    |
| `Z`          | Shading |
## Custom Operators
Some AllPie workflows use custom operators where Blender's built-in operator alone is not enough for the intended interaction.

The current addon includes custom functionality for areas such as:

- Sculpt symmetry controls
- Remesh controls
- Shading switching
- Multires controls
- Color selector popup
- QuadriFlow access
- Sculpt brush search and assignment
- Sculpt automasking toggles
- Mask creation from facesets
- Origin operations
- Edit Mode selection switching
- Subdivision controls
- Crease operations

These operators are used to keep the menu data itself simple while allowing AllPie-specific behaviour where necessary.

## Development
AllPie is an ongoing project focused on improving the speed and consistency of common Blender workflows.

The current project is intentionally focused on **high-frequency operations and workflow organisation** rather than trying to expose every Blender command through pies.

## Requirements
**Blender 5.2.0 or newer**

## License
AllPie is licensed under **GPL-3.0-or-later**.
See the repository for the complete license text.
## Author
Created by **YAZZ**.

## Editing Menus and Shortcuts

AllPie Preferences has three pages:

- **General** — radial timing and appearance settings.
- **Menus** — create, browse and edit radial menus, shortcuts and slot assignments.
- **Configuration** — import, export and restore the full AllPie configuration.

There is no separate Operators preferences page. Operator search, preset configuration and preset cleanup are part of the Menus workflow.

### Create and configure a menu

Open **Preferences → AllPie → Menus** and use **+** to create a menu. Enter its name and choose its context. The menu ID is generated from the name and remains stable if the menu is renamed. A new menu starts disabled, with eight empty Main Slots and a default shortcut value; assign its actual shortcut in the menu editor.

For a **Common** menu, use the **2D Views** checkbox in Menu Settings to choose Common 2D or Common 3D. For an **Image Editor** menu, use the **Subcontext** enum to select **View**, **Paint**, **Mask** or **All Modes**. These controls do not turn UV Editor into an Image Editor subcontext; UV Editor remains its own context.

Use the shortcut button to open Blender's native event-capture field, including modifier keys. The X button clears the shortcut. Menu changes are held in an editor draft until **Apply** is pressed; use **Discard** to abandon unapplied edits. Applying a menu rebuilds its Blender keymap registration.

### Assign actions to slots

The menu editor presents **Normal Slots** and **Spaced Slots** as two side-by-side lists of eight positions. Enable Spaced Slots with the control beside its heading. During radial-menu use, press `Space` to switch between the normal and spaced layouts.

Click a slot's **+** control to open the unified searchable picker. It contains saved AllPie operator presets and currently registered Blender operators. Search by operator name or identifier. Selecting a result opens **Configure Operator Preset**, where its name and supported RNA properties can be reviewed. Confirm to save or reuse the preset and assign it to the selected slot. A saved preset can be reused by multiple menu slots.

The picker’s optional **Filter by Context** menu narrows saved presets using their context tags. Multiple selected filters use OR matching. These filters are discovery aids only: they do not restrict where a preset can execute, and live Blender operator results remain searchable while filters are active. Clear the filters to show all saved presets again.

Right-click an assigned slot to configure its action or clear the assignment. The menu's context is displayed in the menu list; the right-hand settings show the extra controls that apply to the selected context, such as **2D Views** for Common or **Subcontext** for Image Editor.

### Menu browser categories

The Category selector groups menus by their registered context:

- **All**
- **Common Menus** — includes both Common 2D and Common 3D menus.
- **Object**, **Mesh**, **Sculpt**, **Texture Paint**, **Vertex Paint** and **Weight Paint**
- **UV Editor**, **Image Editor** and **Node Editor**

Each menu appears once. Its context label is shown in the menu list: Common menus are labelled **Common 2D** or **Common 3D**, and Image Editor menus show their selected subcontext. Third-party menus are grouped by their registered Blender keymap context just like local menus; there are no separate **Third Party** or **Other** browser categories. Custom or unrecognized keymap contexts remain available under **All**.

### Add an operator from Blender's interface

Right-click a Blender operator button or menu item and choose **Add to AllPie Menu**. The chooser lists enabled AllPie menus compatible with the current editor or mode. Select a menu to open its actual radial layout in assignment mode. Existing actions are displayed but are not executed. Click a destination slot; use `Space` to switch between Main Slots and enabled Spaced Slots. If the destination is occupied, AllPie asks before replacing it. Press `Esc` or right-click to cancel the assignment interaction.

After choosing a slot, **Configure Operator Preset** opens with Blender's operator label as the suggested preset name and the supported button properties captured for review. Confirm to create or reuse the preset and assign it. Cancelling the configuration does not change the slot assignment.

### Preset maintenance

Use **Clean Unused Presets** in the Menus page to find and remove eligible presets that are not referenced by menu slots. Bundled and third-party-owned presets are protected. Saved local presets can also be configured or deleted from their entries in the unified operator picker when the corresponding controls are available.

### Action names and descriptions

Each operator preset can define two optional editor-only fields:

- `search_name`: a human-readable label used by the configuration editor and search.
- `description`: an explanation shown when hovering an action in the searchable picker.

The existing `name` field remains the radial-menu label, so improving editor terminology does not change the appearance or behavior of existing pies. Older configurations without these fields remain valid; AllPie falls back to the preset name and, when available, the Blender operator's RNA description.


## Configuration Storage

AllPie loads its configuration from the per-user Blender configuration directory:

```text
Blender/
    config/
        AllPie/
            allpie_config.json
            allpie_config.json.bak
```

The add-on ships with a bundled default configuration. On first launch, AllPie
uses those defaults and migrates existing Blender AddonPreferences values and
legacy keybindings into the per-user JSON file. Later launches load the user
file, which is the single persistent source of truth for menus, operator presets,
keybindings, radial settings, colors and Essential Sculpt brush assignments.

Menu edits are validated, atomically saved and then published to the in-memory
menu registry. General preference controls are saved through a short debounce
so dragging color and slider controls does not write the file continuously.

The deprecated Blender keybind collection is retained only for one-time
migration from older AllPie versions; runtime keymaps are built directly from
the JSON menu definitions.


## Importing and Exporting Menus

The **Menus** page has separate **Import Menu** and **Export Menu** controls
for portable menu-package JSON files. Export writes the active menu plus only
the operator presets referenced by its Main and Spaced slots, including the
menu shortcut and modifier keys. Import adds the menu and its presets to the
current configuration; it does not replace global preferences, other menus or
the full configuration. Identical operator presets are reused.
When an imported menu or preset ID already exists with different data, AllPie
creates a unique ID and rewrites the imported slot references. Shortcut
conflicts are reported as configuration warnings rather than overwriting an
existing shortcut. A menu imported from a third-party namespace becomes a
regular user menu, with its referenced operator presets copied into the local
AllPie Operators collection.

## Importing and Exporting Configurations

The **Configuration** page provides full-configuration JSON import and export controls.

- **Export Config** writes the current menus, reusable action presets,
  third-party sections, shortcuts and preferences to a portable JSON file.
  It also includes the currently selected Menus editor draft, even when **Apply**
  has not been pressed. Exporting to a separate file does not apply that draft
  to the live configuration.
- **Import Config** parses and validates a selected file, applies any registered
  schema migrations, and displays a preview before replacing the active
  configuration. If a user configuration already exists, it is backed up as
  `allpie_config.json.bak` before the imported file is committed. On first import,
  the user configuration file is created without a backup.
- **Restore Bundled Defaults** replaces the user configuration with the default
  JSON shipped with AllPie, while preserving a backup of the previous user file.

**Restore Bundled Defaults** and **Import Config** replace the active
configuration, so any unapplied menu draft is discarded. AllPie displays a
warning about this when a draft is pending.

Import is transactional: an invalid file or failed save does not replace the
active runtime registry. A successful import updates Blender preference values
and rebuilds AllPie's keymaps. The radial menu continues to read only from the
compiled in-memory registry; it never parses JSON while opening a menu.
