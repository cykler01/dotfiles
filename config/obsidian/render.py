#!/usr/bin/env python3
"""Render the cykler-caelestia theme for Obsidian.

Reads the live scheme at $XDG_STATE_HOME/caelestia/scheme.json (defaults to
~/.local/state/caelestia/scheme.json) and installs a full Material You theme
into every registered vault at <vault>/.obsidian/themes/cykler-caelestia/,
then selects it in appearance.json. It supersedes the old `caelestia` colour
snippet, which gets disabled. Safe to re-run; follows the wallpaper via the
caelestia theme.postHook in ~/.config/caelestia/cli.json.
"""

import colorsys
import json
import os
import pathlib

HOME = pathlib.Path.home()
SCHEME = pathlib.Path(os.environ.get("XDG_STATE_HOME", HOME / ".local/state")) / "caelestia" / "scheme.json"
OBSIDIAN_JSON = HOME / ".config/obsidian/obsidian.json"
THEME_NAME = "cykler-caelestia"
OLD_SNIPPET = "caelestia"
VERSION = "1.0.0"

MANIFEST = {
    "name": THEME_NAME,
    "version": VERSION,
    "minAppVersion": "1.0.0",
    "author": "cykler",
    "authorUrl": "",
}

TEMPLATE = """/* cykler-caelestia - Material You theme for Obsidian
 * Generated from ~/.local/state/caelestia/scheme.json - do not edit by hand.
 * Regenerate with: python3 ~/.config/obsidian/render.py
 * scheme: {name} / {variant} / {mode}
 */

/* ============================================================
 * Palette
 * ============================================================ */
body,
.theme-dark,
.theme-light {{
  /* raw caelestia tokens, handy for snippets */
  --cael-surface: {surface};
  --cael-surface-low: {surfaceContainerLow};
  --cael-surface-container: {surfaceContainer};
  --cael-surface-high: {surfaceContainerHigh};
  --cael-surface-highest: {surfaceContainerHighest};
  --cael-on-surface: {onSurface};
  --cael-on-surface-variant: {onSurfaceVariant};
  --cael-outline: {outline};
  --cael-outline-variant: {outlineVariant};
  --cael-primary: {primary};
  --cael-on-primary: {onPrimary};
  --cael-primary-container: {primaryContainer};
  --cael-on-primary-container: {onPrimaryContainer};
  --cael-secondary: {secondary};
  --cael-secondary-container: {secondaryContainer};
  --cael-on-secondary-container: {onSecondaryContainer};
  --cael-tertiary: {tertiary};
  --cael-tertiary-container: {tertiaryContainer};
  --cael-on-tertiary-container: {onTertiaryContainer};
  --cael-error: {error};
  --cael-success: {success};

  /* shape - Material 3 corner scale */
  --cael-radius-xs: 6px;
  --cael-radius-s: 10px;
  --cael-radius-m: 14px;
  --cael-radius-l: 20px;
  --cael-radius-xl: 28px;
  --cael-radius-full: 999px;
  --cael-ease: cubic-bezier(0.2, 0, 0, 1);
  --cael-dur: 180ms;

  --radius-s: var(--cael-radius-s);
  --radius-m: var(--cael-radius-m);
  --radius-l: var(--cael-radius-l);
  --radius-xl: var(--cael-radius-xl);
  --button-radius: var(--cael-radius-full);
  --input-radius: var(--cael-radius-m);
  --checkbox-radius: var(--cael-radius-xs);
  --callout-radius: var(--cael-radius-l);
  --code-radius: var(--cael-radius-m);
  --embed-border-radius: var(--cael-radius-m);
  --image-radius: var(--cael-radius-m);
  --modal-radius: var(--cael-radius-xl);
  --menu-radius: var(--cael-radius-l);
  --tab-radius-active: var(--cael-radius-m);
  --clickable-icon-radius: var(--cael-radius-s);

  /* typography (your appearance font settings still win) */
  --font-interface-theme: "Google Sans Flex", "Google Sans", "Rubik", "Inter", sans-serif;
  --font-text-theme: "Google Sans Flex", "Google Sans", "Rubik", "Inter", sans-serif;
  --font-monospace-theme: "CaskaydiaCove NF", "CaskaydiaCove Nerd Font", "JetBrains Mono", monospace;
  --line-height-normal: 1.65;
  --bold-weight: 650;
  --h1-weight: 750;
  --h2-weight: 700;
  --h3-weight: 650;
  --h4-weight: 600;
  --h5-weight: 600;
  --h6-weight: 600;

  /* accent */
  --accent-h: {accent_h};
  --accent-s: {accent_s}%;
  --accent-l: {accent_l}%;
  --color-accent: {primary};
  --color-accent-1: {primaryDim};
  --color-accent-2: {primaryFixedDim};

  /* base ramp (Obsidian derives lots from these) */
  --color-base-00: {surfaceContainerLowest};
  --color-base-05: {surfaceDim};
  --color-base-10: {surfaceContainerLow};
  --color-base-20: {surfaceContainer};
  --color-base-25: {surfaceContainerHigh};
  --color-base-30: {surfaceContainerHighest};
  --color-base-35: {outlineVariant};
  --color-base-40: {outlineVariant};
  --color-base-50: {outline};
  --color-base-60: {outline};
  --color-base-70: {onSurfaceVariant};
  --color-base-100: {onSurface};

  --color-red: {red};
  --color-red-rgb: {red_rgb};
  --color-orange: {peach};
  --color-orange-rgb: {peach_rgb};
  --color-yellow: {yellow};
  --color-yellow-rgb: {yellow_rgb};
  --color-green: {green};
  --color-green-rgb: {green_rgb};
  --color-cyan: {teal};
  --color-cyan-rgb: {teal_rgb};
  --color-blue: {blue};
  --color-blue-rgb: {blue_rgb};
  --color-purple: {mauve};
  --color-purple-rgb: {mauve_rgb};
  --color-pink: {pink};
  --color-pink-rgb: {pink_rgb};

  /* surfaces */
  --background-primary: {surface};
  --background-primary-alt: {surfaceContainerLow};
  --background-secondary: {surfaceContainer};
  --background-secondary-alt: {surfaceContainerLow};
  --background-modifier-border: {outlineVariant};
  --background-modifier-border-hover: {outline};
  --background-modifier-border-focus: {primary};
  --background-modifier-hover: {onSurface}14;
  --background-modifier-active-hover: {primary}24;
  --background-modifier-message: {inverseSurface};
  --background-modifier-form-field: {surfaceContainerHighest};
  --background-modifier-error: {errorContainer};
  --background-modifier-error-hover: {error};
  --background-modifier-success: {successContainer};
  --background-modifier-cover: {scrim}99;
  --divider-color: {outlineVariant}aa;
  --titlebar-background: {surfaceContainer};
  --titlebar-background-focused: {surfaceContainer};
  --ribbon-background: {surfaceContainer};
  --ribbon-background-collapsed: {surfaceContainer};
  --tab-container-background: {surfaceContainer};
  --tab-background-active: {surface};
  --tab-text-color-focused-active: {onSecondaryContainer};
  --tab-text-color-focused-active-current: {onPrimaryContainer};
  --tab-outline-color: transparent;
  --tab-divider-color: transparent;
  --status-bar-background: {surfaceContainerHigh};
  --status-bar-text-color: {onSurfaceVariant};
  --status-bar-border-color: transparent;
  --modal-background: {surfaceContainerHigh};
  --modal-border-color: transparent;
  --prompt-border-color: transparent;
  --menu-background: {surfaceContainer};
  --menu-border-color: {outlineVariant}66;
  --shadow-s: 0 1px 2px {shadow}4d, 0 1px 3px 1px {shadow}26;
  --shadow-l: 0 4px 8px 3px {shadow}26, 0 1px 3px {shadow}4d;

  /* text */
  --text-normal: {onSurface};
  --text-muted: {onSurfaceVariant};
  --text-faint: {outline};
  --text-accent: {primary};
  --text-accent-hover: {tertiary};
  --text-on-accent: {onPrimary};
  --text-on-accent-inverted: {onPrimary};
  --text-error: {error};
  --text-success: {success};
  --text-warning: {yellow};
  --text-selection: {primary}40;
  --text-highlight-bg: {tertiaryContainer}59;
  --text-highlight-bg-active: {tertiary}66;

  /* interactive */
  --interactive-normal: {surfaceContainerHighest};
  --interactive-hover: {surfaceBright};
  --interactive-accent: {primary};
  --interactive-accent-hover: {primaryFixed};
  --interactive-accent-hsl: var(--accent-h), var(--accent-s), var(--accent-l);
  --checkbox-color: {primary};
  --checkbox-color-hover: {primaryFixed};
  --checkbox-border-color: {outline};
  --checkbox-border-color-hover: {primary};
  --checkbox-marker-color: {onPrimary};
  --checklist-done-color: {onSurfaceVariant};
  --toggle-thumb-color: {onPrimary};
  --slider-thumb-border-color: {primary};
  --slider-track-background: {surfaceContainerHighest};
  --nav-item-background-active: {secondaryContainer};
  --nav-item-color-active: {onSecondaryContainer};
  --nav-item-background-hover: {onSurface}14;
  --nav-item-color-hover: {onSurface};
  --nav-indentation-guide-color: {outlineVariant}88;

  /* headings */
  --h1-color: {primary};
  --h2-color: {tertiary};
  --h3-color: {secondary};
  --h4-color: {primaryFixedDim};
  --h5-color: {tertiaryFixedDim};
  --h6-color: {onSurfaceVariant};
  --inline-title-color: {primary};

  /* links, tags, quotes */
  --link-color: {primary};
  --link-color-hover: {tertiary};
  --link-decoration: none;
  --link-decoration-hover: underline;
  --link-external-color: {secondary};
  --link-external-color-hover: {tertiary};
  --link-unresolved-color: {outline};
  --link-unresolved-opacity: 1;
  --link-unresolved-decoration-color: {outlineVariant};
  --tag-background: {secondaryContainer};
  --tag-background-hover: {primaryContainer};
  --tag-color: {onSecondaryContainer};
  --tag-color-hover: {onPrimaryContainer};
  --tag-border-color: transparent;
  --tag-border-color-hover: transparent;
  --tag-radius: var(--cael-radius-full);
  --tag-padding-x: 0.6em;
  --tag-padding-y: 0.15em;
  --blockquote-border-color: {tertiary};
  --blockquote-border-thickness: 4px;
  --blockquote-color: {onSurfaceVariant};
  --blockquote-background-color: {surfaceContainerLow};
  --hr-color: {outlineVariant};
  --list-marker-color: {primary};
  --list-marker-color-collapsed: {tertiary};
  --bold-color: {onSurface};
  --italic-color: {secondary};

  /* code */
  --code-background: {surfaceContainerLow};
  --code-normal: {onSurface};
  --code-comment: {outline};
  --code-function: {blue};
  --code-important: {peach};
  --code-keyword: {mauve};
  --code-operator: {sky};
  --code-property: {teal};
  --code-punctuation: {onSurfaceVariant};
  --code-string: {green};
  --code-tag: {red};
  --code-value: {peach};

  /* tables */
  --table-header-background: {surfaceContainerHigh};
  --table-header-background-hover: {surfaceContainerHighest};
  --table-row-background-hover: {onSurface}0d;
  --table-border-color: {outlineVariant}aa;
  --table-selection: {primary}33;

  /* graph */
  --graph-line: {outlineVariant};
  --graph-node: {onSurfaceVariant};
  --graph-node-unresolved: {outline};
  --graph-node-focused: {primary};
  --graph-node-tag: {tertiary};
  --graph-node-attachment: {secondary};
  --graph-text: {onSurface};

  /* scrollbars */
  --scrollbar-bg: transparent;
  --scrollbar-thumb-bg: {outlineVariant};
  --scrollbar-active-thumb-bg: {outline};
}}

/* ============================================================
 * Workspace shell - editor floats as a rounded card
 * ============================================================ */
.workspace,
.workspace-split.mod-root,
.workspace-split.mod-root .workspace-tab-header-container {{
  background-color: var(--background-secondary);
}}

.workspace-split.mod-root .workspace-leaf-content {{
  background-color: var(--background-primary);
}}

.workspace-split.mod-root > .workspace-tabs .workspace-tab-container {{
  border-radius: var(--cael-radius-l);
  overflow: hidden;
  margin: 0 6px 6px 0;
}}

.workspace-ribbon,
.workspace-split.mod-left-split,
.workspace-split.mod-right-split {{
  border: none;
}}

.workspace-ribbon .side-dock-ribbon-action {{
  border-radius: var(--cael-radius-full);
  transition: background-color var(--cael-dur) var(--cael-ease), color var(--cael-dur) var(--cael-ease);
}}

.workspace-ribbon .side-dock-ribbon-action:hover {{
  background-color: {secondaryContainer};
  color: {onSecondaryContainer};
}}

.workspace-split.mod-horizontal > .workspace-leaf-resize-handle,
.workspace-split.mod-vertical > * > .workspace-leaf-resize-handle {{
  border-color: transparent;
}}

/* ---- tabs as pills ---- */
.workspace-tab-header-container {{
  border-bottom: none;
}}

.workspace-tab-header {{
  border-radius: var(--cael-radius-full) !important;
  transition: background-color var(--cael-dur) var(--cael-ease);
}}

.workspace-tab-header::before,
.workspace-tab-header::after,
.workspace-tab-header-inner::after {{
  display: none !important;
}}

.workspace-tab-header:not(.is-active):hover {{
  background-color: {onSurface}14;
}}

.workspace-tab-header.is-active {{
  background-color: {secondaryContainer} !important;
  box-shadow: none !important;
}}

.workspace-tab-header.is-active .workspace-tab-header-inner-title,
.workspace-tab-header.is-active .workspace-tab-header-inner-icon,
.workspace-tab-header.is-active .workspace-tab-header-inner-close-button {{
  color: {onSecondaryContainer} !important;
}}

.mod-root .workspace-tab-header.is-active.mod-active {{
  background-color: {primaryContainer} !important;
}}

.mod-root .workspace-tab-header.is-active.mod-active .workspace-tab-header-inner-title,
.mod-root .workspace-tab-header.is-active.mod-active .workspace-tab-header-inner-icon,
.mod-root .workspace-tab-header.is-active.mod-active .workspace-tab-header-inner-close-button {{
  color: {onPrimaryContainer} !important;
}}

.workspace-tab-header-inner {{
  padding-inline: 12px;
}}

.view-header {{
  border-bottom: none;
}}

.view-header-title {{
  color: var(--text-muted);
}}

/* ---- status bar as floating pill ---- */
.status-bar {{
  border-radius: var(--cael-radius-full);
  margin: 0 12px 10px 0;
  padding: 3px 12px;
  border: none;
  box-shadow: var(--shadow-s);
}}

/* ============================================================
 * File explorer / nav
 * ============================================================ */
.nav-file-title,
.nav-folder-title,
.tree-item-self {{
  border-radius: var(--cael-radius-full);
  transition: background-color var(--cael-dur) var(--cael-ease), color var(--cael-dur) var(--cael-ease);
}}

.nav-file-title.is-active,
.tree-item-self.is-active {{
  background-color: {secondaryContainer} !important;
  color: {onSecondaryContainer} !important;
  font-weight: 600;
}}

.nav-folder-title {{
  font-weight: 550;
}}

.nav-file-tag {{
  background-color: {tertiaryContainer};
  color: {onTertiaryContainer};
  border-radius: var(--cael-radius-full);
  padding: 0 6px;
}}

/* ============================================================
 * Editor content
 * ============================================================ */
.inline-title,
.markdown-rendered h1,
.HyperMD-header-1 {{
  letter-spacing: -0.02em;
}}

.markdown-rendered h2 {{
  padding-bottom: 0.2em;
  border-bottom: 2px solid {outlineVariant}88;
}}

strong,
.cm-strong {{
  color: var(--bold-color);
}}

em,
.cm-em {{
  color: var(--italic-color);
}}

mark,
.cm-highlight {{
  color: {onSurface};
  border-radius: var(--cael-radius-xs);
  padding: 0 0.15em;
}}

/* inline code chip */
.markdown-rendered :not(pre) > code,
.cm-s-obsidian span.cm-inline-code {{
  background-color: {secondaryContainer} !important;
  color: {onSecondaryContainer} !important;
  border-radius: var(--cael-radius-xs);
  padding: 0.1em 0.4em;
}}

/* code blocks */
.markdown-rendered pre {{
  border: 1px solid {outlineVariant}66;
  border-radius: var(--cael-radius-m);
  padding: 1em 1.2em;
}}

.markdown-rendered pre .copy-code-button {{
  border-radius: var(--cael-radius-full);
  background-color: {surfaceContainerHighest};
  color: {onSurfaceVariant};
}}

/* blockquote as a tonal card */
.markdown-rendered blockquote {{
  background-color: var(--blockquote-background-color);
  border-radius: 0 var(--cael-radius-m) var(--cael-radius-m) 0;
  padding: 0.6em 1.1em;
}}

/* tables */
.markdown-rendered table {{
  border-collapse: separate;
  border-spacing: 0;
  border: 1px solid var(--table-border-color);
  border-radius: var(--cael-radius-m);
  overflow: hidden;
}}

.markdown-rendered th,
.markdown-rendered td {{
  border: none;
  border-bottom: 1px solid var(--table-border-color);
}}

.markdown-rendered tr:last-child td {{
  border-bottom: none;
}}

.markdown-rendered th {{
  color: {primary};
  font-weight: 650;
}}

.markdown-rendered hr {{
  border-top-width: 2px;
}}

input[type="checkbox"] {{
  border-radius: var(--cael-radius-xs);
  transition: background-color var(--cael-dur) var(--cael-ease), border-color var(--cael-dur) var(--cael-ease);
}}

.markdown-rendered img {{
  border-radius: var(--cael-radius-m);
}}

.markdown-embed,
.internal-embed.file-embed {{
  border-radius: var(--cael-radius-m);
  background-color: {surfaceContainerLow};
  border: 1px solid {outlineVariant}66;
}}

/* ============================================================
 * Callouts - tonal palette
 * ============================================================ */
.callout {{
  border: none;
  padding: 0.9em 1.2em;
  background-color: rgba(var(--callout-color), 0.12);
}}

.callout-title {{
  font-weight: 650;
}}

.callout[data-callout="note"] {{ --callout-color: {blue_rgb}; }}
.callout[data-callout="abstract"],
.callout[data-callout="summary"],
.callout[data-callout="tldr"] {{ --callout-color: {teal_rgb}; }}
.callout[data-callout="info"] {{ --callout-color: {sapphire_rgb}; }}
.callout[data-callout="todo"] {{ --callout-color: {lavender_rgb}; }}
.callout[data-callout="tip"],
.callout[data-callout="hint"],
.callout[data-callout="important"] {{ --callout-color: {tertiary_rgb}; }}
.callout[data-callout="success"],
.callout[data-callout="check"],
.callout[data-callout="done"] {{ --callout-color: {green_rgb}; }}
.callout[data-callout="question"],
.callout[data-callout="help"],
.callout[data-callout="faq"] {{ --callout-color: {yellow_rgb}; }}
.callout[data-callout="warning"],
.callout[data-callout="caution"],
.callout[data-callout="attention"] {{ --callout-color: {peach_rgb}; }}
.callout[data-callout="failure"],
.callout[data-callout="fail"],
.callout[data-callout="missing"],
.callout[data-callout="danger"],
.callout[data-callout="error"],
.callout[data-callout="bug"] {{ --callout-color: {red_rgb}; }}
.callout[data-callout="example"] {{ --callout-color: {mauve_rgb}; }}
.callout[data-callout="quote"],
.callout[data-callout="cite"] {{ --callout-color: {secondary_rgb}; }}

/* ============================================================
 * Controls
 * ============================================================ */
button,
.clickable-icon {{
  transition: background-color var(--cael-dur) var(--cael-ease), color var(--cael-dur) var(--cael-ease), box-shadow var(--cael-dur) var(--cael-ease);
}}

button:not(.clickable-icon) {{
  border-radius: var(--cael-radius-full);
  box-shadow: none;
  padding-inline: 1.1em;
}}

button.mod-cta {{
  background-color: {primary};
  color: {onPrimary};
}}

button.mod-cta:hover {{
  background-color: {primaryFixed};
  box-shadow: var(--shadow-s);
}}

button.mod-warning {{
  background-color: {error};
  color: {onError};
}}

input[type="text"],
input[type="search"],
input[type="email"],
input[type="password"],
input[type="number"],
textarea,
select,
.dropdown {{
  border: 1px solid transparent;
  box-shadow: none !important;
  transition: border-color var(--cael-dur) var(--cael-ease);
}}

input[type="text"]:focus,
input[type="search"]:focus,
textarea:focus,
select:focus,
.dropdown:focus {{
  border-color: {primary};
}}

.search-input-container input {{
  border-radius: var(--cael-radius-full);
}}

/* toggles - M3 switch */
.checkbox-container {{
  background-color: {surfaceContainerHighest};
  border: 2px solid {outline};
  box-shadow: none;
}}

.checkbox-container::after {{
  background-color: {outline};
  box-shadow: none;
}}

.checkbox-container.is-enabled {{
  background-color: {primary};
  border-color: {primary};
}}

.checkbox-container.is-enabled::after {{
  background-color: {onPrimary};
}}

/* ============================================================
 * Overlays: modals, menus, prompts, notices
 * ============================================================ */
.modal,
.prompt {{
  box-shadow: var(--shadow-l);
  border: none;
}}

.prompt {{
  border-radius: var(--cael-radius-xl);
  overflow: hidden;
}}

.prompt-input-container input {{
  border-radius: var(--cael-radius-full) !important;
  background-color: {surfaceContainerHighest};
}}

.suggestion-item,
.menu-item {{
  border-radius: var(--cael-radius-full);
}}

.suggestion-item.is-selected,
.menu-item.selected:not(.is-disabled):not(.is-label) {{
  background-color: {secondaryContainer};
  color: {onSecondaryContainer};
}}

.menu {{
  padding: 6px;
  box-shadow: var(--shadow-l);
}}

.notice {{
  background-color: {inverseSurface};
  color: {inverseOnSurface};
  border-radius: var(--cael-radius-m);
  box-shadow: var(--shadow-l);
}}

.tooltip {{
  background-color: {inverseSurface};
  color: {inverseOnSurface};
  border-radius: var(--cael-radius-s);
  border: none;
}}

.tooltip .tooltip-arrow {{
  display: none;
}}

/* settings */
.vertical-tab-header {{
  background-color: {surfaceContainer};
}}

.vertical-tab-nav-item {{
  border-radius: var(--cael-radius-full);
}}

.vertical-tab-nav-item.is-active {{
  background-color: {secondaryContainer} !important;
  color: {onSecondaryContainer} !important;
}}

/* ============================================================
 * Scrollbars, selection, canvas
 * ============================================================ */
::selection {{
  background-color: {primary}40;
}}

::-webkit-scrollbar-thumb {{
  border-radius: var(--cael-radius-full) !important;
  border: 3px solid transparent !important;
  background-clip: padding-box !important;
}}

.canvas-wrapper {{
  --canvas-background: {surface};
  --canvas-dot-pattern: {outlineVariant};
}}

.canvas-node-container {{
  border-radius: var(--cael-radius-l);
}}
"""


def hex_to_rgb(value: str) -> str:
    v = value.lstrip("#")
    return ", ".join(str(int(v[i : i + 2], 16)) for i in (0, 2, 4))


def accent_hsl(value: str) -> tuple[int, int, int]:
    v = value.lstrip("#")
    r, g, b = (int(v[i : i + 2], 16) / 255 for i in (0, 2, 4))
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    return round(h * 360), round(s * 100), round(l * 100)


def luminance(value: str) -> float:
    v = value.lstrip("#")
    out = []
    for i in (0, 2, 4):
        c = int(v[i : i + 2], 16) / 255
        out.append(c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * out[0] + 0.7152 * out[1] + 0.0722 * out[2]


def contrast(a: str, b: str) -> float:
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


# (background, text, fallbacks) - some scheme variants (e.g. "content") make
# containers bright, so the paired "on" colour can end up unreadable.
READABLE_PAIRS = [
    ("primary", "onPrimary", ["onPrimaryFixed", "surface", "onSurface"]),
    ("primaryContainer", "onPrimaryContainer", ["onPrimaryFixed", "surface", "onSurface"]),
    ("secondaryContainer", "onSecondaryContainer", ["onSecondaryFixed", "onSurface", "surface"]),
    ("tertiaryContainer", "onTertiaryContainer", ["onTertiaryFixed", "surface", "onSurface"]),
    ("error", "onError", ["surface", "onSurface"]),
    ("inverseSurface", "inverseOnSurface", ["surface", "onSurface"]),
]
MIN_CONTRAST = 6.0


def fix_contrast(colours: dict[str, str]) -> None:
    for bg, fg, fallbacks in READABLE_PAIRS:
        options = [colours[fg]] + [colours[f] for f in fallbacks if f in colours]
        good = [c for c in options if contrast(colours[bg], c) >= MIN_CONTRAST]
        colours[fg] = good[0] if good else max(options, key=lambda c: contrast(colours[bg], c))


def find_vaults() -> list[pathlib.Path]:
    if not OBSIDIAN_JSON.is_file():
        return []
    try:
        data = json.loads(OBSIDIAN_JSON.read_text())
    except json.JSONDecodeError:
        return []
    vaults = []
    for info in data.get("vaults", {}).values():
        path = info.get("path")
        if path and (pathlib.Path(path) / ".obsidian").is_dir():
            vaults.append(pathlib.Path(path))
    return vaults


def select_theme(vault: pathlib.Path) -> str:
    appearance = vault / ".obsidian" / "appearance.json"
    if appearance.is_file():
        try:
            data = json.loads(appearance.read_text())
        except json.JSONDecodeError:
            return "appearance.json unreadable - pick the theme by hand"
    else:
        data = {}

    changed = []
    if data.get("cssTheme") != THEME_NAME:
        data["cssTheme"] = THEME_NAME
        changed.append("theme selected")
    snippets = data.get("enabledCssSnippets", [])
    if OLD_SNIPPET in snippets:
        snippets.remove(OLD_SNIPPET)
        changed.append(f"old '{OLD_SNIPPET}' snippet disabled")
    if not changed:
        return "already selected"
    appearance.write_text(json.dumps(data, indent=2) + "\n")
    return ", ".join(changed)


def main() -> None:
    scheme = json.loads(SCHEME.read_text())
    raw = scheme["colours"]
    colours = {name: f"#{value.lower()}" for name, value in raw.items()}
    # primaryDim is only in newer caelestia-cli schemes; older ones (the 1.1.x
    # release, which is what Fedora gets) stop short of it
    colours.setdefault("primaryDim", colours["primary"])
    fix_contrast(colours)
    rgb = {f"{name}_rgb": hex_to_rgb(value) for name, value in raw.items()}
    h, s, l = accent_hsl(raw["primary"])

    css = TEMPLATE.format(
        name=scheme.get("name"),
        variant=scheme.get("variant"),
        mode=scheme.get("mode"),
        accent_h=h,
        accent_s=s,
        accent_l=l,
        **colours,
        **rgb,
    )
    manifest = json.dumps(MANIFEST, indent=2) + "\n"

    vaults = find_vaults()
    if not vaults:
        print("no obsidian vaults found")
        return

    for vault in vaults:
        out = vault / ".obsidian" / "themes" / THEME_NAME
        out.mkdir(parents=True, exist_ok=True)
        (out / "theme.css").write_text(css)
        (out / "manifest.json").write_text(manifest)
        print(f"{vault.name}:")
        print(f"  themes/{THEME_NAME}/ written")
        print(f"  {select_theme(vault)}")


if __name__ == "__main__":
    main()
