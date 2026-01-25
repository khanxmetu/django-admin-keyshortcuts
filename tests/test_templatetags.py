"""
Unit tests for template tags in django_admin_keyshortcuts.

Tests the get_shortcuts and shortcut_format_kbd template tags,
including custom settings support and OS-specific rendering.
"""

from unittest.mock import Mock

from django.conf import settings
from django.test import TestCase
from django.test import override_settings

from django_admin_keyshortcuts.templatetags.shortcuts import get_shortcuts
from django_admin_keyshortcuts.templatetags.shortcuts import shortcut_format_kbd


class GetShortcutsTests(TestCase):
    """Tests for the get_shortcuts template tag."""

    def test_get_shortcuts_returns_default_shortcuts(self):
        """Test that default shortcuts are returned when no custom settings exist."""
        shortcuts = get_shortcuts()

        # Verify structure
        self.assertIn("global", shortcuts)
        self.assertIn("changelist", shortcuts)
        self.assertIn("changeform", shortcuts)
        self.assertIn("delete_confirmation", shortcuts)

        # Verify some specific shortcuts
        self.assertEqual(shortcuts["global"]["show_dialog"][1], "Shift+?")
        self.assertEqual(shortcuts["changeform"]["save"][1], "Mod+s")
        self.assertEqual(shortcuts["changelist"]["focus_next_row"][1], "j")

    def test_get_shortcuts_structure(self):
        """Test that shortcuts have the expected tuple structure."""
        shortcuts = get_shortcuts()

        for context_shortcuts in shortcuts.values():
            for description, key_combo in context_shortcuts.values():
                # Each shortcut should be a tuple of (description, key_combination)
                self.assertIsInstance(description, str)
                self.assertIsInstance(key_combo, str)
                self.assertTrue(len(description) > 0)
                self.assertTrue(len(key_combo) > 0)

    @override_settings(
        ADMIN_KEYBOARD_SHORTCUTS={
            "changeform": {
                "save": ("Save My Way", "Ctrl+Enter"),
            }
        }
    )
    def test_get_shortcuts_with_custom_settings(self):
        """Test that custom shortcuts override defaults."""
        shortcuts = get_shortcuts()

        # Custom shortcut should override default
        self.assertEqual(shortcuts["changeform"]["save"][0], "Save My Way")
        self.assertEqual(shortcuts["changeform"]["save"][1], "Ctrl+Enter")

        # Other shortcuts should remain unchanged
        self.assertEqual(shortcuts["changeform"]["delete"][1], "Alt+d")
        self.assertEqual(shortcuts["global"]["show_dialog"][1], "Shift+?")

    @override_settings(
        ADMIN_KEYBOARD_SHORTCUTS={
            "custom_context": {
                "custom_action": ("Custom Action", "Ctrl+K"),
            }
        }
    )
    def test_get_shortcuts_with_new_context(self):
        """Test that completely new shortcut contexts can be added."""
        shortcuts = get_shortcuts()

        # New context should be added
        self.assertIn("custom_context", shortcuts)
        self.assertEqual(shortcuts["custom_context"]["custom_action"][0], "Custom Action")
        self.assertEqual(shortcuts["custom_context"]["custom_action"][1], "Ctrl+K")

    @override_settings(ADMIN_KEYBOARD_SHORTCUTS={})
    def test_get_shortcuts_with_empty_custom_settings(self):
        """Test that empty custom settings don't break defaults."""
        shortcuts = get_shortcuts()

        # Should still have all default shortcuts
        self.assertIn("global", shortcuts)
        self.assertIn("changelist", shortcuts)
        self.assertIn("changeform", shortcuts)


class ShortcutFormatKbdTests(TestCase):
    """Tests for the shortcut_format_kbd template tag."""

    def _create_mock_context(self, user_agent=""):
        """Create a mock template context with request."""
        mock_request = Mock()
        mock_request.headers = {"User-Agent": user_agent}
        return {"request": mock_request}

    def test_format_simple_key(self):
        """Test formatting a simple key like 'a' or '/'."""
        context = self._create_mock_context()
        
        result = shortcut_format_kbd(context, "a")
        self.assertEqual(result, "<kbd>a</kbd>")
        
        result = shortcut_format_kbd(context, "/")
        self.assertEqual(result, "<kbd>/</kbd>")

    def test_format_modifier_key_combination_windows(self):
        """Test formatting modifier + key combinations on Windows."""
        context = self._create_mock_context(
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/91.0"
        )
        
        result = shortcut_format_kbd(context, "Mod+s")
        self.assertEqual(result, "<kbd>Ctrl</kbd>+<kbd>s</kbd>")
        
        result = shortcut_format_kbd(context, "Alt+d")
        self.assertEqual(result, "<kbd>Alt</kbd>+<kbd>d</kbd>")
        
        result = shortcut_format_kbd(context, "Ctrl+Shift+K")
        self.assertEqual(result, "<kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>K</kbd>")

    def test_format_modifier_key_combination_mac(self):
        """Test formatting modifier + key combinations on macOS."""
        context = self._create_mock_context(
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) Safari/537.36"
        )
        
        result = shortcut_format_kbd(context, "Mod+s")
        self.assertEqual(result, "<kbd>⌘</kbd>+<kbd>s</kbd>")
        
        result = shortcut_format_kbd(context, "Alt+d")
        self.assertEqual(result, "<kbd>⌥</kbd>+<kbd>d</kbd>")
        
        result = shortcut_format_kbd(context, "Ctrl+k")
        self.assertEqual(result, "<kbd>^</kbd>+<kbd>k</kbd>")

    def test_format_sequence_keys(self):
        """Test formatting key sequences like 'g i'."""
        context = self._create_mock_context()
        
        result = shortcut_format_kbd(context, "g i")
        self.assertEqual(result, "<kbd>g</kbd> <kbd>i</kbd>")

    def test_format_complex_shortcuts(self):
        """Test formatting complex shortcuts with multiple modifiers."""
        context = self._create_mock_context()
        
        result = shortcut_format_kbd(context, "Mod+Alt+s")
        self.assertEqual(result, "<kbd>Ctrl</kbd>+<kbd>Alt</kbd>+<kbd>s</kbd>")
        
        result = shortcut_format_kbd(context, "Mod+Shift+S")
        self.assertEqual(result, "<kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>S</kbd>")

    def test_format_special_characters(self):
        """Test formatting shortcuts with special characters."""
        context = self._create_mock_context()
        
        result = shortcut_format_kbd(context, "Shift+?")
        self.assertEqual(result, "<kbd>Shift</kbd>+<kbd>?</kbd>")
        
        result = shortcut_format_kbd(context, "[")
        self.assertEqual(result, "<kbd>[</kbd>")

    def test_format_preserves_html_safety(self):
        """Test that the output is HTML-safe."""
        context = self._create_mock_context()
        
        result = shortcut_format_kbd(context, "Mod+s")
        # Result should be a SafeString
        from django.utils.safestring import SafeString
        self.assertIsInstance(result, SafeString)

    def test_format_with_ios_user_agent(self):
        """Test that iOS devices use Mac-style modifiers."""
        context = self._create_mock_context(
            "Mozilla/5.0 (iPhone; CPU iPhone OS 14_0 like Mac OS X)"
        )
        
        result = shortcut_format_kbd(context, "Mod+s")
        self.assertEqual(result, "<kbd>⌘</kbd>+<kbd>s</kbd>")

    def test_format_with_ipad_user_agent(self):
        """Test that iPad devices use Mac-style modifiers."""
        context = self._create_mock_context(
            "Mozilla/5.0 (iPad; CPU OS 14_0 like Mac OS X)"
        )
        
        result = shortcut_format_kbd(context, "Alt+d")
        self.assertEqual(result, "<kbd>⌥</kbd>+<kbd>d</kbd>")

    def test_format_without_user_agent(self):
        """Test that formatting works even without a User-Agent."""
        mock_request = Mock()
        mock_request.headers = {}
        context = {"request": mock_request}
        
        # Should default to Windows/Linux style
        result = shortcut_format_kbd(context, "Mod+s")
        self.assertEqual(result, "<kbd>Ctrl</kbd>+<kbd>s</kbd>")

    def test_shift_key_same_on_all_platforms(self):
        """Test that Shift key is displayed the same on all platforms."""
        windows_context = self._create_mock_context("Windows")
        mac_context = self._create_mock_context("Macintosh")
        
        windows_result = shortcut_format_kbd(windows_context, "Shift+K")
        mac_result = shortcut_format_kbd(mac_context, "Shift+K")
        
        self.assertIn("<kbd>Shift</kbd>", windows_result)
        self.assertIn("<kbd>Shift</kbd>", mac_result)
