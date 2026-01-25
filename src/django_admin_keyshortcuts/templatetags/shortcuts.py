"""Template tags for Django admin keyboard shortcuts.

This module provides template tags for generating keyboard shortcut help dialogs
and formatting keyboard shortcuts for display in the admin interface.
"""

import re
from typing import Any
from typing import Dict
from typing import Tuple

from django import template
from django.conf import settings
from django.http import HttpRequest
from django.utils.html import format_html
from django.utils.html import format_html_join
from django.utils.safestring import SafeString
from django.utils.translation import gettext as _

register = template.Library()


@register.simple_tag
def get_shortcuts() -> Dict[str, Dict[str, Tuple[str, str]]]:
    """Return keyboard shortcuts configuration.

    This function returns a dictionary of keyboard shortcuts organized by context
    (global, changelist, changeform, delete_confirmation). Users can override
    these shortcuts by setting ADMIN_KEYBOARD_SHORTCUTS in their Django settings.

    Returns:
        Dict[str, Dict[str, Tuple[str, str]]]: A nested dictionary where:
            - First level keys are context names (e.g., 'global', 'changelist')
            - Second level keys are shortcut identifiers (e.g., 'save', 'delete')
            - Values are tuples of (description, key_combination)

    Example:
        >>> shortcuts = get_shortcuts()
        >>> shortcuts['changeform']['save']
        ('Save', 'Mod+s')
    """
    default_shortcuts = {
        "global": {
            "show_dialog": (_("Show this dialog"), "Shift+?"),
            "go_to_index": (_("Go to the site index"), "g i"),
        },
        "changelist": {
            "focus_prev_row": (_("Focus previous row"), "k"),
            "focus_next_row": (_("Focus next row"), "j"),
            "toggle_row_selection": (_("Toggle row selection"), "x"),
            "focus_actions_dropdown": (_("Focus actions dropdown"), "a"),
            "focus_search": (_("Focus search field"), "/"),
            "toggle_sidebar": (_("Toggle sidebar"), "["),
        },
        "changeform": {
            "save": (_("Save"), "Mod+s"),
            "save_and_add_another": (_("Save and add another"), "Mod+Shift+S"),
            "save_and_continue": (_("Save and continue editing"), "Mod+Alt+s"),
            "delete": (_("Delete"), "Alt+d"),
            "toggle_sidebar": (_("Toggle sidebar"), "["),
        },
        "delete_confirmation": {
            "confirm_delete": (_("Confirm deletion"), "Alt+y"),
            "cancel_delete": (_("Cancel deletion"), "Alt+n"),
            "toggle_sidebar": (_("Toggle sidebar"), "["),
        },
    }

    # Allow users to override shortcuts via Django settings
    custom_shortcuts = getattr(settings, "ADMIN_KEYBOARD_SHORTCUTS", {})
    
    # Deep merge custom shortcuts with defaults
    for context, shortcuts in custom_shortcuts.items():
        if context in default_shortcuts:
            default_shortcuts[context].update(shortcuts)
        else:
            default_shortcuts[context] = shortcuts
    
    return default_shortcuts


@register.simple_tag(takes_context=True)
def shortcut_format_kbd(context: Dict[str, Any], keyshortcut: str) -> SafeString:
    """Transform keyboard shortcut string into styled HTML kbd elements.

    This function converts a keyboard shortcut string into properly formatted
    HTML with <kbd> tags, handling OS-specific modifier keys (Ctrl vs ⌘).

    Args:
        context: Django template context containing the HTTP request
        keyshortcut: A keyboard shortcut string (e.g., "Mod+s", "g i")

    Returns:
        SafeString: HTML-safe string with formatted kbd elements

    Examples:
        On Windows/Linux:
            "Mod+s" → "<kbd>Ctrl</kbd>+<kbd>s</kbd>"
            "g i" → "<kbd>g</kbd> <kbd>i</kbd>"
        
        On macOS:
            "Mod+s" → "<kbd>⌘</kbd>+<kbd>s</kbd>"
            "Alt+d" → "<kbd>⌥</kbd>+<kbd>d</kbd>"
    
    Note:
        Modifier keys are automatically mapped based on User-Agent:
        - Mod: ⌘ on macOS, Ctrl on Windows/Linux
        - Alt: ⌥ on macOS, Alt on Windows/Linux
        - Ctrl: ^ on macOS, Ctrl on Windows/Linux
    """

    def get_modifier_key_labels_from_request(request: HttpRequest) -> Dict[str, str]:
        """Get OS-specific modifier key labels from the HTTP request.
        
        Args:
            request: The current HTTP request containing User-Agent header
            
        Returns:
            Dict[str, str]: Mapping of generic modifier names to OS-specific symbols
            
        Note:
            Detection is based on User-Agent string matching Apple device patterns.
        """
        user_agent = request.headers.get("User-Agent", "")
        is_mac = bool(re.search(r"Mac|iPod|iPhone|iPad", user_agent))

        labels = {
            "Alt": "⌥" if is_mac else "Alt",
            "Mod": "⌘" if is_mac else "Ctrl",
            "Ctrl": "^" if is_mac else "Ctrl",
            "Shift": "Shift",  # Shift is the same on all platforms
        }
        return labels

    def render_combo(combo: str, modifier_labels: Dict[str, str]) -> SafeString:
        """Render a single key combination as HTML.
        
        Args:
            combo: A key combination string (e.g., "Mod+s")
            modifier_labels: Mapping of modifier keys to OS-specific labels
            
        Returns:
            SafeString: HTML string with formatted kbd elements joined by "+"
            
        Example:
            >>> render_combo("Mod+s", {"Mod": "Ctrl"})
            '<kbd>Ctrl</kbd>+<kbd>s</kbd>'
        """
        keys = [modifier_labels.get(key, key) for key in combo.split("+")]
        return format_html_join("+", "<kbd>{}</kbd>", [(key,) for key in keys])

    modifier_labels = get_modifier_key_labels_from_request(context["request"])

    # Split the shortcut sequence by " ", then render each shortcut combo
    return format_html_join(
        " ",
        "{}",
        [(render_combo(combo, modifier_labels),) for combo in keyshortcut.split()],
    )
