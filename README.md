# AllPie 1.6.32 — Context and Workflow Documentation

- Refresh the README to match the current Preferences navigation and menu editor.
- Document the separate UV Editor context and the Image Editor's View, Paint, Mask and All Modes subcontexts.
- Explain the mutually exclusive Common 2D and Common 3D registration groups.
- Replace retired Operators-page and Custom Presets instructions with the current unified slot picker, preset controls and right-click radial assignment workflow.
- Clarify that AllPie menu contexts determine shortcut availability; Blender operators determine whether an individual action can execute in the current Blender context.
- Documentation and add-on version metadata only. No runtime code, menu assignments or configuration schema changes.

# AllPie 1.6.31 — Image Editor Subcontexts

- Add an **Image Editor** menu subcontext enum: **View**, **Paint**, **Mask**, and **All Modes**.
- Keep Image Editor as one parent context while allowing menus to target one UI mode independently.
- Register Image Editor shortcuts through Blender's Image Generic child keymap, which is scoped to the Image Editor and remains available across View, Paint and Mask.
- Route each physical Image Editor shortcut to the menu assigned to the active subcontext; menus in View, Paint and Mask can reuse the same shortcut without duplicate Blender keymap items.
- Pass through context-mismatched keymap invocations so Blender can continue to another eligible editor/mode keymap; this preserves separation when Blender shares a child keymap such as Image Paint between 3D Texture Paint and Image Editor Paint.
- Keep the Image Editor mode-switching operator out of the UV Editor; it is available only in the ordinary Image Editor.
- Preserve the built-in **Image Editor Mode** menu in all three modes so users can always switch between View, Paint and Mask.
- Keep disabled subcontext menus represented by inactive keymap entries and route only to enabled menus.
- Migrate existing schema-v16 Image Editor menus to **All Modes**, preserving their previous availability.
- Keep UV Editor separate from Image Editor subcontexts and preserve Common 2D / Common 3D registration behavior.

# AllPie 1.6.30 — Separate 2D and 3D Common Menus

- Add a **2D Views** checkbox to Common menus. Checked menus register only in the UV Editor, Image Editor and Node Editor; unchecked menus retain the original six 3D Viewport contexts.
- Keep 2D and 3D Common menus mutually exclusive, with one menu assigned to one group at a time.
- Migrate existing schema-v15 Common menus to 3D Common by default and preserve their current key registrations.
- Display **Common 2D** or **Common 3D** in the menu list so the selected registration group is visible.
- Keep right-click captures tagged to the concrete editor/mode where the button was clicked, and tag slot-created presets against the selected Common group.
- Add Node Editor to the 2D Common group.

# AllPie 1.6.29 — Menu Category Cleanup

- Remove **Other** and **Third Party** from the Menu Configuration category selector.
- Derive menu browser categories from the registered Blender keymap context, regardless of whether a menu is local or contributed by another addon.
- Keep third-party menus visible in **All** and in the matching context category when their keymap is recognized.
- Keep custom or unrecognized keymap contexts visible in **All** without a separate **Other** category.
- Migrate saved **Other** and **Third Party** browser selections to **All**; retain third-party ownership and custom-keymap data.
- Preserve menu IDs, keymap registrations, configuration schema, radial behavior, and existing assignments.

# AllPie 1.6.28 — Right-Click and Menu Editor Cleanup

- Remove the retired slot-list chooser and clean up its registered Blender operator when upgrading in place.
- Keep empty-slot right-click menus free of unused separators.
- Preserve the simplified right-click capture workflow, radial assignment mode, preset cleanup safeguards, schema v15, and existing menu assignments.

# AllPie 1.6.26 — Radial Assignment State Isolation Fix

- Use a dedicated `view3d.modal_radial_assignment` operator for captured-operator assignment while preserving `view3d.modal_radial_menu` exclusively for normal shortcuts.
- Share the radial rendering and modal implementation between both operator types without sharing assignment-only RNA properties.
- Prevent Blender's remembered assignment properties from leaking into normal menu activation and opening operator setup instead of executing the assigned action.
- Keep assignment cancellation, Main/Spaced destination mapping, empty-slot rendering, schema v15, preset identities and saved assignments unchanged.

# AllPie 1.6.26 — Radial Assignment Mode and Empty Slot Rendering

- Replace the right-click **Add to AllPie Menu** slot-list popup with the selected menu's real radial layout in a dedicated assignment mode.
- Hover a direction and click to choose its destination; existing actions are displayed but never executed during assignment.
- Use **Space** to switch between Main and enabled Spaced Slots. **Esc** or right-click cancels without changing any assignment.
- Reuse the existing captured-operator replacement confirmation and RNA-driven configuration flow after a destination is selected.
- Render all eight radial positions, including explicit **Empty** slots, even when a menu has no assignments.
- Keep enabled-but-empty Spaced Slots available for assignment and normal radial display; disabled Spaced Slots remain unavailable.
- Preserve schema v15, preset IDs, existing assignments, radial geometry, and keymap dispatch.

# AllPie 1.6.26 — Spaced Slots State Fix and Operators Tab Removal

- Persist Spaced Slots enabled state independently from slot occupancy (`spaced_slots_enabled`).
- Migrate schema v14 configurations to v15, preserving populated Spaced Slot assignments and inferring empty grids as disabled because the previous schema did not retain that distinction.
- Use the explicit state consistently in the menu editor, operator picker, captured-operator setup and compiled runtime registry.

- Remove the standalone Operators page from the visible Preferences navigation. A saved legacy page selection redirects to Menus.
- Keep one operator workflow: slot search shows saved presets and registered Blender operators; right-click capture still adds operators to the library; the slot gear edits a shared preset.
- Add in-place edit and delete controls to saved preset results in the unified search. Deletion is limited to user-created local presets, confirms before clearing any assigned Main/Spaced slots, and is disabled while a menu draft is unapplied.
- Move operator RNA preset validation into the Configuration page.
- Move Refresh Operator Catalog into the unified operator search header.
- Remove the duplicate Custom Presets manager and its transient preferences state. Preset creation, editing, deletion, and discovery now live in the existing picker and slot workflows.
- Keep schema v15, permanent preset IDs and enum values, all existing menu assignments, the radial engine, and keymap dispatch unchanged.

## AllPie 1.6.25 — Operator Search Performance and Preset Reuse

- Keep the complete registered Blender/add-on operator catalog in a plain Python metadata cache. Opening a slot picker now materializes only saved AllPie presets; live Blender operators are searched from the cache and only matching rows are copied into the UI collection.
- Limit live Blender search results to the best 200 matches, prioritizing exact and leading name/operator-ID matches. The UI explains when results are capped and prompts the user to refine the query.
- Continue catalog discovery in short timer batches. Matching operators discovered while a picker is open are appended incrementally; completed scans refresh only the current query results.
- Avoid rebuilding thousands of Blender UI rows after preset edits. Search collection updates preserve the preset list and refresh only query-matched live operator rows.
- Build preset usage/context indexes once per search population, keeping saved-preset listing and usage calculation linear in presets plus occupied menu slots.
- Canonicalize captured and configured operator properties against Blender RNA defaults. Explicit default values are omitted so an action such as `mesh.primitive_cube_add` reuses an equivalent sparse `ADD_CUBE` preset instead of creating a duplicate.
- When an exact same-name, same-operator, same-invoke, same-effective-properties duplicate is found, merge its contexts and menu references into the canonical preset, then remove the redundant record. Distinct non-default property variants remain separate.
- Preserve the permanent `preset_id` and persistent enum identity model (schema v14 at the time of 1.6.25).
- When an existing configuration contains an exact default-valued duplicate preset from an earlier build, re-adding the same Blender operator with its current RNA schema merges it into the canonical preset, remaps all references and removes the duplicate warning. Non-default variants are retained.
- Keep the radial engine, runtime registry, slot identity representation and keymap dispatch unchanged.

# AllPie 1.6.24 — Menu Editor Layout Refinement

- Remove manual Menu ID entry from the Add Menu dialog.
- Generate a valid stable menu ID from the user-entered menu name (uppercase, normalized, underscore-separated, and prefixed with `CUSTOM.`).
- Show a read-only generated-ID preview that updates as the menu name changes.
- Resolve duplicate generated IDs with deterministic numeric suffixes (`_2`, `_3`, etc.).
- Existing menu IDs are never changed when an existing menu is renamed.
- Preserve an optional explicit `menu_id` argument in the Blender-independent `menu_data.add_menu()` helper for compatibility callers.

# AllPie 1.6.22 — Permanent Operator Identity and Data-Integrity Fixes

- Assign every global and third-party operator preset a permanent unique `preset_id`. Existing schema-v12 presets receive deterministic IDs based on their legacy storage key and owner namespace; newly created presets receive random unique IDs.
- Add a persistent unique `enum_value` to every preset. Main and Spaced slot EnumProperty items use the permanent preset ID as their string identifier and the stored numeric value as Blender's enum number, so library sorting or insertion cannot change existing slot identity.
- Migrate schema v12 → v13 for permanent IDs and canonical slot references, then v13 → v14 for persistent enum values. Existing operator storage keys remain as compatibility aliases.
- Use the shared preset `name` as the canonical visible name. `search_name` is retained only as a search alias. Slot-specific display-name overrides remain removed.
- Keep Active Brush assignment compatible with the detached menu draft by using the same three-field slot-assignment contract as operator assignment.
- Fix menu-package merge handling and update package format to v4. Continue importing package formats v1–v3, migrating legacy references and assigning stable preset IDs and enum values. Resolve ID/enum collisions when importing into a configuration that already contains those identities.
- Defer each AllPie right-click menu/slot-selection continuation until its parent popup handler has returned, so the AllPie popup chain can close before the next selector or Configure Operator Preset dialog is opened. Blender's native Add menu and the separate Add Operator capture path are unchanged.
- Preserve the radial engine, runtime radial adapter and keymap dispatch implementation.

# AllPie 1.6.20 — Shared Operator Preset Names

- Remove per-slot display-name overrides. Every slot now displays the name of its shared operator preset.
- The gear button edits the shared preset name and properties; renaming a preset updates every slot that references it.
- Add schema-v11 to v12 migration to remove legacy `slot_labels` and `spaced_slot_labels` from global and third-party menus.
- New menu packages use format version 1 without slot labels. Imports continue to accept older version-2 packages and discard their deprecated slot-label data.
- Preserve presets, menu assignments, Spaced Slots, radial behavior, and keymap registration/dispatch.

# AllPie 1.6.19 — Spaced Slots Draft Editing

- Keep Main Slot and Spaced Slot search/configure controls available while the menu editor has unapplied changes.
- Store a detached full-configuration draft for the menu editing session so slot assignment and operator preset configuration remain part of the same Apply/Discard transaction.
- Allow the unified operator picker to search presets added or edited in the pending draft.
- Make Configure Operator read and update the pending draft for the currently edited menu, including presets created earlier in that same draft.
- Keep active brush assignment and slot assignments draft-aware.
- Apply commits the complete draft; Discard drops menu changes and newly created/edited presets without modifying the active configuration.
- Preserve schema v11, existing menu configuration, radial engine, keymap dispatch, and the separate right-click popup workflow.

# AllPie 1.6.18 — Direct Operator Assignment

- Simplify menu slots: remove separate Add (+) and Clear (−) buttons; clicking the slot opens the unified operator/preset search, and the gear remains for quick configuration.
- Clear a slot from the slot button's right-click context menu. Brush assets can be captured directly from Blender's Asset Shelf using the same **Add to AllPie Menu** workflow as other operators.
- Remove the redundant editable Mode(s) control from the selected menu details. The selected menu category/context remains the source of truth; the editor shows the context as read-only information.
- Add **Add to AllPie Operator** and **Add to AllPie Menu** to Blender's operator-button right-click menu.
- **Add to AllPie Operator** opens Configure Operator Preset and saves a reusable preset without assigning it.
- **Add to AllPie Menu** shows enabled menus registered in the current Blender context, then their Main Slots and optional Spaced Slots. Disabled Spaced Slots are visibly unavailable.
- If a target slot is occupied, ask before replacing it. After approval, Configure Operator Preset opens; confirming saves/reuses the preset and assigns it in one config transaction. Cancelling leaves both the preset library and slot unchanged.
- Preset Name starts with Blender's original RNA operator label as an editable suggestion. AllPie does not replace that suggestion with automatic property-derived names.
- Remove the selected-menu dependency from the slot picker and save path so right-click assignment can target another menu in the current context without navigating Preferences first.
- Keep both saved AllPie presets and raw Blender RNA operators in the unified search, including raw operator entries whose operator IDs already have saved presets. Expand discovery using both `bpy.ops` and registered `bpy.types` operator RNA classes.
- Preserve schema v11, existing presets, menu-package compatibility, radial interaction, and keymap registration/dispatch.

# AllPie 1.6.17 — Operator Library Redesign

- Reorganized the Operators preferences page around one Operator Library manager.
- Preferences Add Operator, menu-slot +, and right-click capture all use the same preset creation and persistence path; they do not maintain separate operator catalogs.
- Replaced the separate Blender-operator search and custom-action manager sections with one Operator Library, one Add Operator search entry point, and a compact Custom Presets manager.
- Removed the global Add to Context control and its unused preference state. Library-created presets are untagged and available in every menu context.
- Right-click capture tags a preset with the editor/mode where the button was clicked; adding from a menu slot merges the target menu context into the preset.
- Context tags are optional discovery metadata. The + beside the search field opens optional context filters; those filters narrow saved presets only, while live Blender operators remain discoverable. Filters reset when the picker is reopened so they cannot carry over silently to another menu.
- Preset diagnostics are collapsed by default.
- No configuration schema change; existing presets, menu slots, and keymaps are retained.

# AllPie — Blender Addon

## 1.6.16 — Unified Slot Operator Picker

- Keep the existing slot label picker, but make the slot **+** button open a unified searchable operator picker.
- Search one list containing saved AllPie presets and currently registered Blender operators. Saved presets are shown instead of duplicate raw operator entries for the same Blender operator.
- Select a search result to open the existing RNA-driven Configure Blender Operator dialog; confirm to create/reuse the preset and assign it directly to the target Main or Spaced slot.
- Add optional multi-select context filters inside the search window. With no filter selected, the complete saved-preset and Blender-operator catalog remains searchable. With filters selected, show saved presets tagged for any selected context.
- Right-click capture remains available and stores its inferred AllPie context as discovery metadata. When a captured preset is chosen for another menu, source contexts are preserved and merged with the target menu context.
- Detect Blender 5.x UV Editor context using `SpaceImageEditor.mode == "UV"` / `show_uvedit`, not the separate `ui_mode` property.
- Remove the separate global Menus-page context filter; context filters now live alongside search in the slot picker. The normal slot selector remains unfiltered.
- Preserve the schema v11 configuration format, radial engine, keymap dispatch, and menu package compatibility.

## 1.6.15 — Optional Operator Context Filtering

- Keep the existing Blender operator search workflow unchanged.
- Right-click capture now tags a preset with the AllPie context inferred from the editor where the operator button was clicked.
- Remove the separate capture-time context selector, which duplicated the editor context and could be confused with Blender operator target properties.
- Add an optional **Filter by Context** toggle to the Menus editor. It is disabled by default, so every saved action preset remains searchable from every menu. The existing **+ Blender Operator Search** remains unfiltered.
- When enabled, the slot picker is limited to presets explicitly tagged for the selected menu context or already referenced by menus in that context.
- Preserve Blender operator properties (including `space_type`) independently from AllPie context tags.


## 1.6.14 — Explicit AllPie Context for Captured Operators

- Separate the captured operator's Blender target editor (for example, `wm.tool_set_by_id.space_type = IMAGE_EDITOR`) from the AllPie menu context used to discover the preset.
- Add an **Available In** selector to right-click operator capture, defaulted from the editor/mode where the button was clicked.
- Support explicit UV Editor, Image Editor, Node Editor, built-in mode, Common and custom keymap contexts.
- Relabel `wm.tool_set_by_id.space_type` as **Target Editor** and explain that it does not control AllPie slot availability.
- Preserve existing operator properties, preset names, menu-package compatibility, and radial/keymap execution behavior.

## 1.6.13 — Named Right-Click Operator Presets

- Ask for an editable AllPie preset name when capturing an operator from Blender's right-click button context menu.
- Suggest node-specific names for `node.add_node` captures using Blender's registered node RNA label (for example, “Add Principled BSDF” or “Add Math”).
- Require a non-empty preset name for context-captured operators so different settings are not silently stored under the same generic label.
- At the time, preset names and optional per-slot display names were separate; the per-slot naming feature was later removed in 1.6.20.
- Preserve the existing property capture, RNA configuration dialog, and radial/keymap execution paths.

## 1.6.12 — Context-Captured Operator Fallback

- Allow right-click captures to save valid Blender operators even when they are intentionally omitted from AllPie's searchable operator catalog.
- Resolve the live RNA label and description as a fallback after catalog lookup, including generic search operators used by editor menus.
- Keep the searchable catalog exclusions unchanged; context capture is an explicit user action and uses the same preset persistence path.

## 1.6.11 — Right-Click Operator Capture

- Add **Add to Operator Library** to Blender's shared UI button context menu when right-clicking an operator button or menu item.
- Capture the clicked operator's RNA identifier and supported non-default property values.
- Reuse the existing RNA-driven setup dialog so captured settings can be reviewed before saving.
- Infer the AllPie context from the active editor/mode, and report advanced properties that cannot be represented by the JSON-backed setup controls.
- Preserve Blender's and other add-ons' context-menu entries; remove AllPie's callback cleanly during unregister and refresh.

## 1.6.10 — Menu Package Compatibility

- Earlier 1.6.10 builds used package format version 2 when exporting per-slot display names; 1.6.20 removes those fields and returns new exports to version 1.
- Continue importing version 1 packages from 1.6.8 and earlier.
- Preserve compatibility with 1.6.9 version 1 packages that already contain slot display names.
- Keep menu-package validation consistent between file loading and direct package merging.

## 1.6.9 — Custom Per-Slot Display Names (retired in 1.6.20)

- Add optional custom display names to individual normal and Spaced Menu slots without changing reusable operator presets.
- Include a slot-local name field in the operator settings popup; leaving it empty keeps automatic operator naming.
- Apply custom labels consistently to built-in, brush, Asset Shelf and third-party menu actions.
- Preserve slot labels through full configuration and individual menu package import/export.
- Add schema v10-to-v11 migration; existing configurations keep automatic naming by default.

## 1.6.8 — UV Editor Mode Menu Isolation

- Prevent the Image Editor View/Paint/Mask mode menu from opening while the shared Image Editor space is displaying UV editing.
- Keep the Image Editor mode-switch operator unavailable in UV editing contexts.
- Preserve existing UV Editor menus and all 3D View Common menu behavior.

## 1.6.7 — Image Editor Mode Menu

- Separate the Image Editor's mode menu from the Common 3D View mode menu.
- Add Image Editor View, Paint and Mask actions under the Image keymap.
- Resolve the shared Image Paint keymap to an Image Editor-specific Mode menu when invoked from the Image Editor.
- Migrate existing schema-v9 configurations by adding the Image Editor Mode menu without overwriting existing menus or shortcuts.

## 1.6.6

- Add radial menu drawing support for the UV/Image Editor and Node Editor using Blender's corresponding Space draw-handler APIs.
- Add dedicated UV Editor, Image Editor and Node Editor menu contexts with editor-specific keymap space/region metadata.
- Keep the Common menu scope limited to the original six viewport mode contexts.
- Execute editor-specific actions inside the original window, area and region context captured when the radial menu was invoked.

## 1.6.5

- Process `MOUSEMOVE` and `INBETWEEN_MOUSEMOVE` through one pointer-update path.
- Ignore Space when the active menu has no populated Spaced Menu, without changing menu state or interrupting the hold timer.
- Reserve Space and Esc as internal radial controls and reject them as menu-opening shortcuts in configuration validation and the shortcut editor.
- Skip conflicting reserved shortcuts during one-time legacy keybind migration so other migrated settings remain intact.

## 1.6.4

- Avoid reporting a false execution warning when `mesh.select_mode` is cancelled because the requested selection mode is already active.
- Continue reporting genuine operator cancellations and preserve the existing radial action execution behavior.

## 1.6.3

- Restrict radial-menu drawing to the exact window, area and region that opened it.
- Centralize modal resource cleanup and make cleanup safe to call repeatedly.
- Remove radial timers and draw handlers when modal startup fails, the operator is cancelled, or the window loses focus.
- Validate the hold duration using a monotonic clock so unrelated TIMER events cannot reveal the menu early.
- Ignore repeated Space key events while switching between normal and spaced menus.
- Keep the radial menu capturing all input while active; viewport-navigation pass-through remains disabled.


## 1.6.1

- Full Configuration Export now includes the currently selected Menus editor draft, including brush-slot assignments and shortcut changes, even before Apply is pressed.
- Keep the live configuration unchanged when exporting a pending draft to a separate JSON file; exporting over the active configuration path commits the draft there.
- Clarify the difference between full-configuration JSON import/export and per-menu package import/export.

## 1.6.0

- Reuse semantically equivalent operator presets when importing menu JSON, including brush assets with equivalent normalized asset references.
- Remap imported menu slots to the reused canonical preset IDs and preserve imported context tags.
- Consolidate duplicate built-in Asset Shelf popover presets during schema v8-to-v9 migration.

## 1.5.7 — Brush Asset Reference Migration

- Treat `asset_library_identifier` as identity data only for `CUSTOM` brush libraries, matching Blender's Asset Shelf API.
- Normalize Essentials, Online Essentials and Local asset references even when Blender exposes a non-empty library identifier.
- Add a schema v5-to-v6 migration so configurations already migrated by 1.5.6 are repaired on upgrade.
- Merge confirmed duplicate brush presets by normalized asset reference, invocation mode and visible search label, redirecting menu-slot references.

## 1.5.6 — Brush Preset Deduplication

- Normalize brush asset references so empty optional non-CUSTOM library identifiers are equivalent to omitted identifiers.
- Reuse matching Essentials and custom brush presets instead of creating duplicates.
- Migrate confirmed duplicate presets created by 1.5.5, redirecting their menu-slot references and preserving distinct custom-library references.

## 1.5.5 — Custom Brush Assignment

- Brush assets can be captured directly from Blender's Asset Shelf and assigned to any AllPie menu.
- Uses Blender's active brush asset reference, including custom asset libraries.
- Regular menus retain the existing Blender operator search button.

**AllPie is a context-driven radial and marking menu system for Blender.**

It is designed around fast access to frequently used operations, consistent spatial layouts, and workflows that work well with a pen or display tablet.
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


## 1.5.8

- Normalize brush asset relative identifiers to forward slashes so Windows Asset Shelf references reuse existing Essentials presets.
- Migrate schema v6 brush presets to merge duplicate references with equivalent asset paths.


## 1.5.9

- Compare Essentials, Online Essentials and Local brush asset identifiers case-insensitively when reusing presets.
- Keep the original asset path casing when storing and activating brushes.
- Migrate schema v7 configurations to merge capitalization-only duplicate brush presets and redirect menu slots to the existing presets.
- Keep Custom asset-library identifiers and paths distinct and case-sensitive.


## 1.6.2

- Display complete menu shortcuts, including modifier keys, in the Menus browser list.
- Include shortcut modifiers in menu-list search and preserve the display across in-place addon updates.




### Add actions directly from Blender's UI

Right-click an operator button or menu item and choose **Add to AllPie Menu**. AllPie captures the operator identifier and supported non-default properties, then opens the existing radial assignment workflow. Choose a destination slot and review the captured values in the RNA-driven setup dialog before saving the reusable action preset. Properties that require unsupported pointer/collection handling are reported in the dialog and retain Blender defaults.


## 1.6.24 — Menu Editor Layout Refinement

- Combined menu name and shortcut controls on one row.
- Removed the redundant per-menu context label from the settings panel.
- Moved Apply and Discard controls to the bottom of the menu editor.
- No configuration schema or runtime behavior changes.
