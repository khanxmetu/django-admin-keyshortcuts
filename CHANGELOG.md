# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- **Type Hints**: Complete type annotations for all Python functions and methods
  - Improved IDE support and code completion
  - Better static type checking with mypy
  - Comprehensive docstrings with parameter and return type documentation
  
- **Configurable Shortcuts**: New Django settings support for customizing keyboard shortcuts
  - Add `ADMIN_KEYBOARD_SHORTCUTS` setting to override or extend default shortcuts
  - Deep merge logic for combining custom shortcuts with defaults
  - Support for adding completely new shortcut contexts
  
- **Enhanced Error Handling**: 
  - JavaScript functions now gracefully handle missing DOM elements
  - Console logging for debugging (debug, warn, error levels)
  - Try-catch blocks around localStorage operations and DOM manipulations
  - Fallback for browsers without dialog.showModal() support
  
- **Improved Accessibility**:
  - ARIA labels and descriptions for all interactive elements
  - `role="switch"` for the shortcuts toggle checkbox
  - `aria-checked` attribute dynamically updated
  - `aria-labelledby` and `aria-describedby` for dialog
  - Improved focus management and keyboard navigation
  - Visual focus indicators for better keyboard navigation
  
- **Comprehensive Test Suite**:
  - New unit tests for template tag functions (`test_templatetags.py`)
  - Tests for `get_shortcuts()` with custom settings
  - Tests for `shortcut_format_kbd()` with different user agents
  - Tests for edge cases and error conditions
  
- **Enhanced Documentation**:
  - Comprehensive `CONTRIBUTING.md` with contribution guidelines
  - Detailed inline code documentation (JSDoc and Python docstrings)
  - Expanded README with troubleshooting section
  - Configuration examples and best practices
  - Browser compatibility information
  
- **Responsive Design**:
  - Mobile-friendly dialog layout with media queries
  - Adaptive grid layout for smaller screens

### Changed
- **JavaScript Improvements**:
  - Refactored shortcuts.js with better code organization
  - Extracted constants (STORAGE_KEY, DEFAULT_ENABLED)
  - Improved function documentation with JSDoc comments
  - Better initialization flow with single `init()` function
  
- **CSS Enhancements**:
  - Added `.visually-hidden` utility class for screen readers
  - Improved hover and focus states for interactive elements
  - Better keyboard focus indicators with outline styles
  - Responsive breakpoint at 768px for mobile devices
  - Enhanced dialog styling with shadows and borders
  
- **Template Updates**:
  - Added ARIA attributes to shortcuts.html
  - Improved semantic HTML structure
  - Better accessibility labels and descriptions

### Fixed
- Index bounds checking in `focusPreviousCheckbox()` and `focusNextCheckbox()`
- Null pointer handling for missing DOM elements
- localStorage error handling for browsers with storage disabled
- Proper ARIA attribute updates on toggle state changes

### Documentation
- Complete rewrite of README with structured sections
- Added troubleshooting guide
- Configuration examples for custom shortcuts
- Browser compatibility table
- Development setup instructions in CONTRIBUTING.md
- Code style guidelines
- Testing instructions
- Pull request template

## [0.2.2] - 2024-09-10

### Changed
- Remove reference to missing shortcuts_delete_confirmation.js
- Add feedback forum link to README

## [0.2.1] - 2024-09-09

### Added
- Toggle sidebar and focus search field shortcuts

## [0.2.0] - 2024-09-05

### Added
- Initial migration to github hotkey library
- Setup eslint for JavaScript linting

## [0.1.0] - 2024-09-01

### Added
- Initial release
- Basic keyboard shortcuts for Django Admin
- Shortcuts help dialog
- Enable/disable toggle

[Unreleased]: https://github.com/khanxmetu/django-admin-keyshortcuts/compare/v0.2.2...HEAD
[0.2.2]: https://github.com/khanxmetu/django-admin-keyshortcuts/compare/v0.2.1...v0.2.2
[0.2.1]: https://github.com/khanxmetu/django-admin-keyshortcuts/compare/v0.2.0...v0.2.1
[0.2.0]: https://github.com/khanxmetu/django-admin-keyshortcuts/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/khanxmetu/django-admin-keyshortcuts/releases/tag/v0.1.0
