# AllPie Changelist
## 1.6.41 — Fixed Shading Operator 

- Fixed Shading operator consistency.

## 1.6.40 — Isolated Operator Property State

- Replace blanket RNA-default argument reconstruction with per-call cleanup of Blender's remembered operator properties.
- Before an AllPie action runs, clear remembered values for writable operator properties omitted by that preset; pass only explicitly configured values to `bpy.ops`.
- Preserve Blender's native `is_property_set()` semantics so operators can derive context-sensitive placement, alignment, transforms and other defaults when a property is not explicitly supplied.
- Prevent unrelated last-used settings from leaking into sparse AllPie presets without materializing defaults as explicit arguments.
- Preserve explicitly captured hidden properties, including MIO3 UV's hidden alignment enum, and preserve implicit current-editor behavior for Blender tool-selection operators whose `space_type` is `EMPTY`.

## 1.6.39 — Context-Aware Blender Tool Activation

- Preserve Blender's implicit current-editor behavior for `wm.tool_set_by_id`, `wm.tool_set_by_index` and `wm.tool_set_by_brush_type` when their `space_type` is `EMPTY`.
- Do not materialize or pass the `EMPTY` sentinel as an explicit `space_type`; Blender interprets an unset property as the current editor, while an explicitly set `EMPTY` space cannot activate a tool.
- Treat legacy presets that explicitly stored `space_type: "EMPTY"` as context-inferred so existing tool presets recover without manual editing.
- Preserve explicitly selected target editors such as `VIEW_3D` and `IMAGE_EDITOR`.
- Clarify in the Configure Operator Preset dialog that leaving Target Editor as Empty uses the editor where the radial menu was opened.
- Keep deterministic RNA default reconstruction for all other supported operator properties.

## 1.6.38 — Deterministic Operator Defaults

- Materialize omitted writable RNA defaults immediately before `bpy.ops` execution for supported scalar, enum-flag and numeric-array properties.
- Execute sparse presets from a deterministic baseline instead of allowing Blender's retained last-used operator-button values to leak into later AllPie actions.
- Give explicitly configured preset values precedence over reconstructed defaults, while keeping persistent operator presets sparse.

## 1.6.37 — Hidden Operator Property Capture

- Preserve supported hidden operator properties when capturing Blender UI buttons through the right-click **Add to AllPie Menu** workflow.
- Keep captured hidden properties in the internal operator preset and execution schema while hiding them from the Configure Operator Preset dialog.
- Preserve button-specific parameters for operators that use one operator ID with hidden enum values to represent different actions, including MIO3 UV Align (`uv.mio3_align.type`).
- Continue excluding unsupported hidden RNA properties from the setup schema to avoid surfacing irrelevant internal fields.
- Invalidate and rebuild cached operator property groups after updating the property schema.

## 1.6.36 — Blender Extensions Package

- Prepare the AllPie package for distribution through the Blender Extensions platform, including its manifest, listing metadata, supported tags and filesystem permission declaration.
- Keep the extension package self-contained and store persistent configuration in the user's Blender configuration directory.
- Remove the bundled Retopology Tools and Curve Tools modules from the extension.
- Remove the Edit Mode Retopology pie and its five Retopology-specific operator presets.
- Preserve ordinary Blender actions shared with other Edit Mode menus, including Knife, Loop Cut and Bridge Edge Loops.
- Keep `CustomOperators.py` and its custom operators registered and available.
- Add schema-v17 to v18 migration to remove the retired Retopology menu and clear references to retired Retopology and Curve Tools operators from existing user configurations.
- Preserve all other menus, operator presets, radial behavior, keymaps and configuration workflows.

## 1.6.35 — Radial Label and Corner Refinement

- Render each slot number inline as a compact `1.` prefix, followed by a small gap and the action name.
- Keep the first-line number visually smaller than the action label and center the combined label group within its button.
- Replace sharp rectangular corners with subtly rounded corners while retaining detached rectangular buttons.
- Preserve colors, empty-slot opacity, button height, radial layout, center visibility, slot indices and all interaction behavior; dynamic button width accounts for the inline prefix.
- Visual-only update; no operator, keymap, assignment or configuration-schema changes.

## 1.6.34 — Radial Menu Visual Polish

- Make unassigned radial slots visually quieter by reducing fill, outline and label opacity while preserving the configured RGB palette.
- Add subtle 1–8 slot numbers to every radial position, matching the existing one-based slot numbering in Menu Configuration.
- Keep the current detached rectangular buttons, eight-direction layout, centered action labels, center area, configured colors and active-slot appearance.
- Visual-only update: no operator execution, slot mapping, keymap registration, assignment workflow or configuration schema changes.

## 1.6.33 — Separate Changelist

- Move the version-by-version release history out of `README.md` into `changelist.md`.
- Keep the README focused on AllPie features, workflows, setup and configuration.
- Exclude Markdown documentation from Blender extension build packages.
## 1.6.32 — Context and Workflow Documentation

- Refresh the README to match the current Preferences navigation and menu editor.
- Document the separate UV Editor context and the Image Editor's View, Paint, Mask and All Modes subcontexts.
- Explain the mutually exclusive Common 2D and Common 3D registration groups.
- Replace retired Operators-page and Custom Presets instructions with the current unified slot picker, preset controls and right-click radial assignment workflow.
- Clarify that AllPie menu contexts determine shortcut availability; Blender operators determine whether an individual action can execute in the current Blender context.
- Documentation and add-on version metadata only. No runtime code, menu assignments or configuration schema changes.

## 1.6.31 — Image Editor Subcontexts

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

## 1.6.30 — Separate 2D and 3D Common Menus

- Add a **2D Views** checkbox to Common menus. Checked menus register only in the UV Editor, Image Editor and Node Editor; unchecked menus retain the original six 3D Viewport contexts.
- Keep 2D and 3D Common menus mutually exclusive, with one menu assigned to one group at a time.
- Migrate existing schema-v15 Common menus to 3D Common by default and preserve their current key registrations.
- Display **Common 2D** or **Common 3D** in the menu list so the selected registration group is visible.
- Keep right-click captures tagged to the concrete editor/mode where the button was clicked, and tag slot-created presets against the selected Common group.
- Add Node Editor to the 2D Common group.

## 1.6.29 — Menu Category Cleanup

- Remove **Other** and **Third Party** from the Menu Configuration category selector.
- Derive menu browser categories from the registered Blender keymap context, regardless of whether a menu is local or contributed by another addon.
- Keep third-party menus visible in **All** and in the matching context category when their keymap is recognized.
- Keep custom or unrecognized keymap contexts visible in **All** without a separate **Other** category.
- Migrate saved **Other** and **Third Party** browser selections to **All**; retain third-party ownership and custom-keymap data.
- Preserve menu IDs, keymap registrations, configuration schema, radial behavior, and existing assignments.

## 1.6.28 — Right-Click and Menu Editor Cleanup

- Remove the retired slot-list chooser and clean up its registered Blender operator when upgrading in place.
- Keep empty-slot right-click menus free of unused separators.
- Preserve the simplified right-click capture workflow, radial assignment mode, preset cleanup safeguards, schema v15, and existing menu assignments.

## 1.6.26 — Radial Assignment State Isolation Fix

- Use a dedicated `view3d.modal_radial_assignment` operator for captured-operator assignment while preserving `view3d.modal_radial_menu` exclusively for normal shortcuts.
- Share the radial rendering and modal implementation between both operator types without sharing assignment-only RNA properties.
- Prevent Blender's remembered assignment properties from leaking into normal menu activation and opening operator setup instead of executing the assigned action.
- Keep assignment cancellation, Main/Spaced destination mapping, empty-slot rendering, schema v15, preset identities and saved assignments unchanged.

## 1.6.26 — Radial Assignment Mode and Empty Slot Rendering

- Replace the right-click **Add to AllPie Menu** slot-list popup with the selected menu's real radial layout in a dedicated assignment mode.
- Hover a direction and click to choose its destination; existing actions are displayed but never executed during assignment.
- Use **Space** to switch between Main and enabled Spaced Slots. **Esc** or right-click cancels without changing any assignment.
- Reuse the existing captured-operator replacement confirmation and RNA-driven configuration flow after a destination is selected.
- Render all eight radial positions, including explicit **Empty** slots, even when a menu has no assignments.
- Keep enabled-but-empty Spaced Slots available for assignment and normal radial display; disabled Spaced Slots remain unavailable.
- Preserve schema v15, preset IDs, existing assignments, radial geometry, and keymap dispatch.

## 1.6.26 — Spaced Slots State Fix and Operators Tab Removal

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

## 1.6.25 — Operator Search Performance and Preset Reuse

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

## 1.6.24 — Menu Editor Layout Refinement

- Remove manual Menu ID entry from the Add Menu dialog.
- Generate a valid stable menu ID from the user-entered menu name (uppercase, normalized, underscore-separated, and prefixed with `CUSTOM.`).
- Show a read-only generated-ID preview that updates as the menu name changes.
- Resolve duplicate generated IDs with deterministic numeric suffixes (`_2`, `_3`, etc.).
- Existing menu IDs are never changed when an existing menu is renamed.
- Preserve an optional explicit `menu_id` argument in the Blender-independent `menu_data.add_menu()` helper for compatibility callers.

## 1.6.22 — Permanent Operator Identity and Data-Integrity Fixes

- Assign every global and third-party operator preset a permanent unique `preset_id`. Existing schema-v12 presets receive deterministic IDs based on their legacy storage key and owner namespace; newly created presets receive random unique IDs.
- Add a persistent unique `enum_value` to every preset. Main and Spaced slot EnumProperty items use the permanent preset ID as their string identifier and the stored numeric value as Blender's enum number, so library sorting or insertion cannot change existing slot identity.
- Migrate schema v12 → v13 for permanent IDs and canonical slot references, then v13 → v14 for persistent enum values. Existing operator storage keys remain as compatibility aliases.
- Use the shared preset `name` as the canonical visible name. `search_name` is retained only as a search alias. Slot-specific display-name overrides remain removed.
- Keep Active Brush assignment compatible with the detached menu draft by using the same three-field slot-assignment contract as operator assignment.
- Fix menu-package merge handling and update package format to v4. Continue importing package formats v1–v3, migrating legacy references and assigning stable preset IDs and enum values. Resolve ID/enum collisions when importing into a configuration that already contains those identities.
- Defer each AllPie right-click menu/slot-selection continuation until its parent popup handler has returned, so the AllPie popup chain can close before the next selector or Configure Operator Preset dialog is opened. Blender's native Add menu and the separate Add Operator capture path are unchanged.
- Preserve the radial engine, runtime radial adapter and keymap dispatch implementation.

## 1.6.20 — Shared Operator Preset Names

- Remove per-slot display-name overrides. Every slot now displays the name of its shared operator preset.
- The gear button edits the shared preset name and properties; renaming a preset updates every slot that references it.
- Add schema-v11 to v12 migration to remove legacy `slot_labels` and `spaced_slot_labels` from global and third-party menus.
- New menu packages use format version 1 without slot labels. Imports continue to accept older version-2 packages and discard their deprecated slot-label data.
- Preserve presets, menu assignments, Spaced Slots, radial behavior, and keymap registration/dispatch.

## 1.6.19 — Spaced Slots Draft Editing

- Keep Main Slot and Spaced Slot search/configure controls available while the menu editor has unapplied changes.
- Store a detached full-configuration draft for the menu editing session so slot assignment and operator preset configuration remain part of the same Apply/Discard transaction.
- Allow the unified operator picker to search presets added or edited in the pending draft.
- Make Configure Operator read and update the pending draft for the currently edited menu, including presets created earlier in that same draft.
- Keep active brush assignment and slot assignments draft-aware.
- Apply commits the complete draft; Discard drops menu changes and newly created/edited presets without modifying the active configuration.
- Preserve schema v11, existing menu configuration, radial engine, keymap dispatch, and the separate right-click popup workflow.

## 1.6.18 — Direct Operator Assignment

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

## 1.6.17 — Operator Library Redesign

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

## 1.6.2

- Display complete menu shortcuts, including modifier keys, in the Menus browser list.
- Include shortcut modifiers in menu-list search and preserve the display across in-place addon updates.

## 1.6.1

- Full Configuration Export now includes the currently selected Menus editor draft, including brush-slot assignments and shortcut changes, even before Apply is pressed.
- Keep the live configuration unchanged when exporting a pending draft to a separate JSON file; exporting over the active configuration path commits the draft there.
- Clarify the difference between full-configuration JSON import/export and per-menu package import/export.

## 1.6.0

- Reuse semantically equivalent operator presets when importing menu JSON, including brush assets with equivalent normalized asset references.
- Remap imported menu slots to the reused canonical preset IDs and preserve imported context tags.
- Consolidate duplicate built-in Asset Shelf popover presets during schema v8-to-v9 migration.

## 1.5.9

- Compare Essentials, Online Essentials and Local brush asset identifiers case-insensitively when reusing presets.
- Keep the original asset path casing when storing and activating brushes.
- Migrate schema v7 configurations to merge capitalization-only duplicate brush presets and redirect menu slots to the existing presets.
- Keep Custom asset-library identifiers and paths distinct and case-sensitive.

## 1.5.8

- Normalize brush asset relative identifiers to forward slashes so Windows Asset Shelf references reuse existing Essentials presets.
- Migrate schema v6 brush presets to merge duplicate references with equivalent asset paths.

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
