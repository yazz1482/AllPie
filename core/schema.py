"""AllPie configuration schema and runtime data structures.

This module deliberately has no Blender dependency. JSON is the persistent
representation; the dataclasses below are the compiled, in-memory form used
by the runtime menu system.
"""

from __future__ import annotations

from copy import deepcopy
from dataclasses import dataclass
from typing import Any, Dict, Mapping, Optional, Tuple

SCHEMA_VERSION = 18
SLOT_COUNT = 8
SLOT_IDS = tuple(str(index) for index in range(1, SLOT_COUNT + 1))

# Common menus are deliberately separated into mutually exclusive 3D and 2D
# context groups. The per-menu ``common_2d`` flag selects exactly one group.
BUILTIN_KEYMAPS = (
    "Object Mode",
    "Mesh",
    "Sculpt",
    "Image Paint",
    "Vertex Paint",
    "Weight Paint",
)

BUILTIN_2D_KEYMAPS = (
    "UV Editor",
    "Image",
    "Node Editor",
)

# Reserved menu keymap value. A menu assigned to this scope is registered in
# either the 3D group (default) or 2D group, never both.
COMMON_KEYMAP = "Common"

# Image Editor menus share Blender's Image Generic keymap, but AllPie can
# restrict a menu to one of the editor's three UI modes. ALL preserves the pre-v17
# behavior and is also used by the built-in Image Editor mode-switch menu.
IMAGE_EDITOR_SUBCONTEXTS = ("ALL", "VIEW", "PAINT", "MASK")

# Blender's keymap definitions pair a display name with a space/region scope.
# The Image Paint keymap is shared by viewport texture painting and the Image
# Editor's Paint mode, so editor-specific menu selection is handled by the
# radial dispatcher instead of changing this global keymap scope.
EDITOR_KEYMAP_SPECS = {
    "uv editor": ("EMPTY", "WINDOW"),
    "image": ("IMAGE_EDITOR", "WINDOW"),
    # AllPie stores one logical Image Editor parent context. Blender's
    # Image Generic child keymap is active across View, Paint and Mask modes,
    # so subcontext routing happens in the AllPie dispatcher.
    "image generic": ("IMAGE_EDITOR", "WINDOW"),
    "node editor": ("NODE_EDITOR", "WINDOW"),
}


def keymap_registration_spec(keymap: str) -> Tuple[str, str]:
    """Return Blender space and region identifiers for a keymap name."""
    value = str(keymap or "").strip().casefold()
    return EDITOR_KEYMAP_SPECS.get(value, ("EMPTY", "WINDOW"))


def keymap_contexts(keymap: str, common_2d: bool = False) -> Tuple[str, ...]:
    """Expand a menu scope into the exact Blender keymap contexts it targets.

    Common menus are mutually exclusive: ``common_2d=True`` selects UV,
    Image and Node editors; otherwise Common selects the existing six 3D
    Viewport mode contexts. Ordinary and custom keymaps remain single-context.
    """
    value = str(keymap or "").strip()
    if value.casefold() == COMMON_KEYMAP.casefold():
        return BUILTIN_2D_KEYMAPS if bool(common_2d) else BUILTIN_KEYMAPS
    return (value,) if value else ()


def keymap_conflict_contexts(menu: Mapping[str, Any]) -> Tuple[str, ...]:
    """Return logical scopes used to detect overlapping menu shortcuts.

    AllPie routes Image Editor View, Paint and Mask independently, so
    shortcuts may be reused between those subcontexts. Common 2D and Image
    Editor menus set to ALL overlap every mode. Blender keymaps which are
    shared between editors are context-filtered at invocation time and pass
    unmatched events through to the next eligible keymap.
    """
    keymap = str(menu.get("keymap", "") or "").strip()
    common_2d = bool(menu.get("common_2d", False))
    image_contexts = ("Image:VIEW", "Image:PAINT", "Image:MASK")
    result = []
    for context_name in keymap_contexts(keymap, common_2d):
        folded_context = context_name.casefold()
        if folded_context == "image":
            if keymap.casefold() == "image":
                subcontext = str(menu.get("image_editor_subcontext", "ALL")).upper()
                if subcontext in {"VIEW", "PAINT", "MASK"}:
                    result.append(f"Image:{subcontext}")
                else:
                    result.extend(image_contexts)
            else:
                # Common 2D expands into every Image Editor subcontext.
                result.extend(image_contexts)
        elif folded_context == "image generic":
            # Image Generic is exposed as an internal Blender child keymap.
            # Custom menus that target it overlap every Image Editor mode.
            result.extend(image_contexts)
        else:
            result.append(context_name)
    return tuple(dict.fromkeys(result))

SUPPORTED_MODIFIERS = frozenset({"SHIFT", "CTRL", "ALT", "OSKEY", "HYPER"})

# Defaults are based on the actual AllPiePreferences definitions in the
# current addon, rather than the fallback constants in RadialMenu.py.
DEFAULT_PREFERENCES: Dict[str, Any] = {
    "radial": {
        "hold_time": 0.125,
        "deadzone": 25,
    },
    "colors": {
        "slot_color": [0.02, 0.02, 0.02, 1.0],
        "active_slot_color": [0.14, 0.14, 0.14, 1.0],
        "spaced_slot_color": [0.02, 0.02, 0.02, 1.0],
        "spaced_active_slot_color": [0.14, 0.14, 0.14, 1.0],
        "font_color": [1.0, 1.0, 1.0, 1.0],
        "active_font_color": [0.45, 0.75, 0.97, 1.0],
        "spaced_font_color": [1.0, 1.0, 1.0, 1.0],
        "spaced_active_font_color": [0.82, 0.55, 0.33, 1.0],
        "outline_color": [0.18, 0.42, 0.70, 1.0],
        "spaced_outline_color": [0.82, 0.55, 0.33, 1.0],
        "mark_color": [1.0, 1.0, 1.0, 1.0],
    },
}

DEFAULT_CONFIG: Dict[str, Any] = {
    "schema_version": SCHEMA_VERSION,
    "Menus": {},
    "Operators": {},
    "ThirdParty": {},
    "Preferences": DEFAULT_PREFERENCES,
}


def make_default_config() -> Dict[str, Any]:
    """Return a fresh, independently mutable configuration using the current schema."""
    return deepcopy(DEFAULT_CONFIG)


@dataclass(frozen=True)
class OperatorPreset:
    """A reusable, fully specified action preset."""

    identifier: str
    name: str
    operator_id: str
    invoke: bool
    properties: Mapping[str, Any]
    search_name: str = ""
    description: str = ""
    addon_id: Optional[str] = None

    @property
    def execution_context(self) -> str:
        """Match the existing RadialMenu.execute_slot behavior."""
        return "INVOKE_DEFAULT" if self.invoke else "EXEC_DEFAULT"


@dataclass(frozen=True)
class CompiledMenu:
    """A menu with its eight slots resolved to reusable action objects."""

    identifier: str
    name: str
    key: str
    keymodifiers: Tuple[str, ...]
    keymap: str
    enabled: bool
    slots: Tuple[Optional[OperatorPreset], ...]
    slot_order: Tuple[int, ...]
    spaced_slots: Optional[Tuple[Optional[OperatorPreset], ...]]
    spaced_slot_order: Optional[Tuple[int, ...]]
    addon_id: Optional[str] = None
    common_2d: bool = False
    image_editor_subcontext: str = "ALL"


@dataclass(frozen=True)
class CompiledConfig:
    """Immutable top-level view of a compiled configuration."""

    schema_version: int
    menus: Mapping[str, CompiledMenu]
    operators: Mapping[str, OperatorPreset]
    preferences: Mapping[str, Any]
