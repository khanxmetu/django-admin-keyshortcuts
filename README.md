# django-admin-keyshortcuts

A Django package that adds keyboard shortcuts to the Django Admin interface for improved accessibility and productivity.

[![PyPI version](https://badge.fury.io/py/django-admin-keyshortcuts.svg)](https://badge.fury.io/py/django-admin-keyshortcuts)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## Features

✨ **Enhanced Productivity**: Navigate Django Admin faster with keyboard shortcuts  
♿ **Improved Accessibility**: Better keyboard navigation for all users  
⚙️ **Customizable**: Override default shortcuts or add your own  
🔄 **Toggle On/Off**: Enable or disable shortcuts anytime via help dialog  
🌍 **OS-Aware**: Automatically adapts to macOS, Windows, and Linux  
📱 **Responsive**: Works on desktop and mobile browsers

## Demo

A static preview of Django Admin with Keyboard Shortcuts is available at:  
https://khanxmetu.github.io/django-admin-keyshortcuts-demo/

Try it out and then provide feedback on the forum thread: [Feedback: django admin keyboard shortcuts](https://forum.djangoproject.com/t/feedback-django-admin-keyboard-shortcuts/42783)

## Setup

### Installation

Install from PyPI:  
```bash
pip install django-admin-keyshortcuts
```

### Configuration

Add `django_admin_keyshortcuts` **before** `django.contrib.admin` in your `INSTALLED_APPS`:

```python
INSTALLED_APPS = (
    # ...
    'django_admin_keyshortcuts',  # Must come before django.contrib.admin
    'django.contrib.admin', 
    # ...
)
```

**Important:** The app must be placed before `django.contrib.admin` to properly override admin templates.

### Customizing Shortcuts (Optional)

You can customize keyboard shortcuts by adding `ADMIN_KEYBOARD_SHORTCUTS` to your Django settings:

```python
# settings.py
ADMIN_KEYBOARD_SHORTCUTS = {
    "changeform": {
        "save": ("Quick Save", "Ctrl+Enter"),  # Override default Ctrl+S
        "custom_action": ("My Custom Action", "Ctrl+K"),  # Add new shortcut
    },
    "changelist": {
        "focus_search": ("Search", "Ctrl+F"),  # Override default /
    },
}
```

The setting is a nested dictionary where:
- **First level keys** are context names: `global`, `changelist`, `changeform`, `delete_confirmation`
- **Second level keys** are shortcut identifiers
- **Values** are tuples of `(description, key_combination)`

## Usage

### Available Shortcuts

Access the shortcuts help dialog anytime by pressing `?` (or `Shift+?`).

| Description                    | Windows/Linux      | macOS            | Scope               |
|--------------------------------|--------------------|------------------|---------------------|
| Show shortcuts help dialog     | ?                  | ?                | Global              |
| Go to the site index           | g i                | g i              | Global              |
| Toggle sidebar                 | [                  | [                | Global (where it exists) |
| Select previous row for action | k                  | k                | Change List         |
| Select next row for action     | j                  | j                | Change List         |
| Toggle row selection           | x                  | x                | Change List         |
| Focus actions dropdown         | a                  | a                | Change List         |
| Focus search field             | /                  | /                | Change List         |
| Save and go to change list     | Ctrl+S             | ⌘+S              | Change Form         |
| Save and add another           | Ctrl+Shift+S       | ⌘+Shift+S        | Change Form         |
| Save and continue editing      | Ctrl+Alt+S         | ⌘+⌥+S            | Change Form         |
| Delete                         | Alt+D              | ⌥+D              | Change Form         |
| Confirm deletion               | Alt+Y              | ⌥+Y              | Delete Confirmation |
| Cancel deletion                | Alt+N              | ⌥+N              | Delete Confirmation |

**Note:** The `Mod` key automatically maps to `Ctrl` on Windows/Linux and `⌘` on macOS.

### Enabling/Disabling Shortcuts

Shortcuts are enabled by default. To toggle them:

1. Press `?` to open the shortcuts help dialog
2. Use the "Use keyboard shortcuts" checkbox to enable/disable
3. Your preference is saved in browser localStorage

## Adding Custom Shortcuts

This package uses the [GitHub Hotkey](https://github.com/github/hotkey) library for handling shortcuts. You can add custom shortcuts in two ways:

### Method 1: Via Django Settings (Recommended)

Override or add shortcuts in your `settings.py`:

```python
ADMIN_KEYBOARD_SHORTCUTS = {
    "changeform": {
        "save": ("Quick Save", "Ctrl+Enter"),  # Override default
        "publish": ("Publish", "Ctrl+P"),       # Add new shortcut
    },
}
```

Then add the corresponding `data-hotkey` attribute to your template elements.

### Method 2: Via Template Extension

Extend admin templates and add `data-hotkey` attributes:

1. **Locate the element** you want to trigger with a shortcut
2. **Add the data-hotkey attribute**: `data-hotkey="Mod+s"`
3. **Document the shortcut** in the help dialog

#### View-Specific Shortcuts

Extend `change_list_shortcuts.html`, `change_form_shortcuts.html`, or `delete_confirmation_shortcuts.html`:

```html
{% extends "admin/change_list_shortcuts.html" %}
{% load shortcuts %}

{% block extra_shortcuts %}
{{ block.super }}
  <section>
    <h3>Custom Shortcuts</h3>
    <dl>
      <dt class="shortcut-description">Export to CSV</dt>
      <dd class="shortcut-keys">{% shortcut_format_kbd "Ctrl+E" %}</dd>
    </dl>
  </section>
{% endblock %}
```

#### Global Shortcuts

Extend `shortcuts.html` for shortcuts available on all admin pages:

```html
{% extends "admin/shortcuts.html" %}
{% load shortcuts %}

{% block global_shortcuts %}
  {{ block.super }}
  <section>
    <h3>Custom Global Shortcuts</h3>
    <dl>
      <dt class="shortcut-description">Open Settings</dt>
      <dd class="shortcut-keys">{% shortcut_format_kbd "Mod+," %}</dd>
    </dl>
  </section>
{% endblock %}
```

### Shortcut Key Format

Use the [hotkey string format](https://github.com/github/hotkey?tab=readme-ov-file#hotkey-string-format) for key combinations:

- **Single keys**: `a`, `j`, `k`, `/`, `[`
- **With modifiers**: `Mod+S`, `Alt+D`, `Ctrl+Shift+K`
- **Sequences**: `g i` (press 'g' then 'i')

**Modifier Keys:**
- `Mod`: ⌘ on macOS, Ctrl on Windows/Linux
- `Alt`: ⌥ on macOS, Alt on Windows/Linux
- `Ctrl`: ^ on macOS, Ctrl on Windows/Linux
- `Shift`: Shift on all platforms

> **💡 Tip:** Use the `Mod` key for OS-independent shortcuts. It automatically maps to the correct key per platform.

## Troubleshooting

### Shortcuts Not Working

1. **Check if shortcuts are enabled**: Press `?` and verify the toggle is checked
2. **Verify installation order**: Ensure `django_admin_keyshortcuts` comes before `django.contrib.admin`
3. **Clear browser cache**: Force refresh with Ctrl+F5 (or Cmd+Shift+R on macOS)
4. **Check browser console**: Open DevTools and look for JavaScript errors

### Custom Shortcuts Not Appearing

1. **Verify settings format**: Ensure `ADMIN_KEYBOARD_SHORTCUTS` follows the correct dictionary structure
2. **Check template extension**: Ensure you're extending the correct template
3. **Restart Django**: Changes to settings require a server restart

### Conflicts with Browser Shortcuts

Some shortcuts may conflict with browser defaults (e.g., Ctrl+S for save page):
- The package uses `preventDefault()` to override browser defaults
- Consider using `Mod+` prefix to avoid conflicts
- Use sequences like `g i` for conflict-free shortcuts

## Development

See [CONTRIBUTING.md](CONTRIBUTING.md) for development setup, testing, and contribution guidelines.
## About

The **django-admin-keyshortcuts** package is being developed with the goal of eventually merging its functionality into Django core.

This package has been undergoing refinements with respect to [GSoC 2025: Keyboard Shortcuts Specification](https://docs.google.com/document/d/1sFyl53B4IPWpYX7Q0vJYaNiCaJbe3Ym3_m1Dgk_gmr8/)

### Key Features Added in Recent Updates

- 🎯 **Type Hints**: Complete type annotations for better IDE support
- ⚙️ **Configurable Shortcuts**: Override defaults via Django settings
- 🛡️ **Error Handling**: Robust error handling in JavaScript
- ♿ **Enhanced Accessibility**: Improved ARIA attributes and screen reader support
- 📝 **Comprehensive Tests**: Unit tests for template tags
- 📚 **Better Documentation**: Detailed guides and troubleshooting

### Browser Compatibility

- Chrome/Edge 88+
- Firefox 85+
- Safari 14+
- Opera 74+

### Requirements

- Python 3.9+
- Django 4.2+

## Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for:
- Development setup
- Code style guidelines
- Testing instructions
- Pull request process

### Quick Start for Contributors

```bash
# Clone the repository
git clone https://github.com/khanxmetu/django-admin-keyshortcuts.git
cd django-admin-keyshortcuts

# Install dependencies
pip install -e ".[test]"

# Run tests
python runtests.py
```

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Support

- 🐛 **Bug Reports**: [GitHub Issues](https://github.com/khanxmetu/django-admin-keyshortcuts/issues)
- 💬 **Discussions**: [Django Forum Thread](https://forum.djangoproject.com/t/feedback-django-admin-keyboard-shortcuts/42783)
- 📖 **Documentation**: This README and inline code documentation

## Acknowledgments

- Built using [GitHub Hotkey](https://github.com/github/hotkey) library
- Inspired by keyboard shortcuts in GitHub, Gmail, and other modern web applications
- Part of the Django accessibility improvement initiative

---

**Made with ❤️ for the Django community**
