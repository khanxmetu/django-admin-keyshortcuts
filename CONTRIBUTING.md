# Contributing to django-admin-keyshortcuts

Thank you for your interest in contributing to django-admin-keyshortcuts! This document provides guidelines and instructions for contributing to the project.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Setup](#development-setup)
- [Making Changes](#making-changes)
- [Testing](#testing)
- [Code Style](#code-style)
- [Submitting Changes](#submitting-changes)
- [Reporting Bugs](#reporting-bugs)
- [Suggesting Features](#suggesting-features)

## Code of Conduct

This project follows the [Django Code of Conduct](https://www.djangoproject.com/conduct/). By participating, you are expected to uphold this code. Please report unacceptable behavior to the project maintainers.

## Getting Started

### Prerequisites

- Python 3.9 or higher
- Django 4.2 or higher
- Node.js and npm (for JavaScript linting)
- Git

### Fork and Clone

1. Fork the repository on GitHub
2. Clone your fork locally:
   ```bash
   git clone https://github.com/YOUR-USERNAME/django-admin-keyshortcuts.git
   cd django-admin-keyshortcuts
   ```
3. Add the upstream repository:
   ```bash
   git remote add upstream https://github.com/khanxmetu/django-admin-keyshortcuts.git
   ```

## Development Setup

### Using uv (Recommended)

This project uses [uv](https://github.com/astral-sh/uv) for dependency management:

```bash
# Install uv if you haven't already
pip install uv

# Install dependencies
uv pip install -e ".[test]"
```

### Using pip

Alternatively, you can use pip:

```bash
pip install -e ".[test]"
```

### Install Pre-commit Hooks

We use pre-commit hooks to ensure code quality:

```bash
pip install pre-commit
pre-commit install
```

## Making Changes

### Creating a Branch

Create a descriptive branch name for your changes:

```bash
git checkout -b feature/add-new-shortcut
# or
git checkout -b fix/keyboard-navigation-bug
# or
git checkout -b docs/improve-readme
```

### Development Workflow

1. **Make your changes** in the appropriate files
2. **Write tests** for new functionality
3. **Update documentation** as needed
4. **Run tests** to ensure nothing breaks
5. **Commit your changes** with clear messages

### Commit Message Guidelines

Write clear, descriptive commit messages:

```
<type>: <subject>

<body>

<footer>
```

**Types:**
- `feat`: A new feature
- `fix`: A bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, etc.)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

**Example:**
```
feat: add Ctrl+Enter shortcut for quick save

Add a new keyboard shortcut that allows users to quickly save
forms using Ctrl+Enter in addition to the existing Ctrl+S shortcut.

Closes #123
```

## Testing

### Running Tests

Run the full test suite:

```bash
python runtests.py
```

Run specific test modules:

```bash
python runtests.py tests.test_shortcuts
python runtests.py tests.test_templatetags
```

Run tests with verbose output:

```bash
python runtests.py --verbose
```

### Running Selenium Tests

Selenium tests require a web browser driver (e.g., ChromeDriver):

```bash
# Install selenium
pip install selenium

# Run selenium tests specifically
python runtests.py tests.test_shortcuts.SeleniumTests
```

### Writing Tests

- **Unit tests** should test individual functions and methods
- **Integration tests** should test how components work together
- **Selenium tests** should test user interactions and keyboard shortcuts

Example test structure:

```python
class MyFeatureTests(TestCase):
    def setUp(self):
        # Set up test fixtures
        pass

    def test_specific_behavior(self):
        # Test a specific behavior
        result = my_function()
        self.assertEqual(result, expected_value)

    def test_edge_case(self):
        # Test edge cases and error handling
        with self.assertRaises(ValueError):
            my_function(invalid_input)
```

## Code Style

### Python

We follow [PEP 8](https://pep8.org/) and use [Ruff](https://github.com/astral-sh/ruff) for linting:

```bash
# Run ruff
ruff check .

# Auto-fix issues
ruff check --fix .
```

**Key guidelines:**
- Use 4 spaces for indentation
- Maximum line length: 88 characters (Black-style)
- Use type hints for function parameters and return values
- Write comprehensive docstrings for all public functions

### JavaScript

We follow standard JavaScript conventions and use ESLint:

```bash
# Run eslint
npm run lint

# Auto-fix issues
npm run lint:fix
```

**Key guidelines:**
- Use 4 spaces for indentation
- Use `const` and `let` instead of `var`
- Add JSDoc comments for functions
- Handle errors gracefully with try-catch blocks

### CSS

- Use 2 spaces for indentation
- Follow BEM naming conventions where appropriate
- Use CSS custom properties (variables) for theming

## Submitting Changes

### Pull Request Process

1. **Update documentation** for any changed functionality
2. **Ensure all tests pass** locally
3. **Update CHANGELOG** (if one exists) with your changes
4. **Push to your fork** on GitHub
5. **Create a Pull Request** against the `main` branch

### Pull Request Template

When creating a PR, include:

```markdown
## Description
Brief description of the changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Code refactoring
- [ ] Performance improvement

## Testing
- [ ] All existing tests pass
- [ ] New tests added for new functionality
- [ ] Selenium tests pass (if applicable)

## Checklist
- [ ] Code follows project style guidelines
- [ ] Self-review completed
- [ ] Comments added for complex code
- [ ] Documentation updated
- [ ] No new warnings generated

## Related Issues
Closes #<issue-number>
```

### Review Process

- Maintainers will review your PR and may request changes
- Address feedback by pushing new commits to your branch
- Once approved, a maintainer will merge your PR

## Reporting Bugs

### Before Reporting

- Check if the bug has already been reported in [Issues](https://github.com/khanxmetu/django-admin-keyshortcuts/issues)
- Verify the bug exists in the latest version
- Check the [Django Forum thread](https://forum.djangoproject.com/t/feedback-django-admin-keyboard-shortcuts/42783) for discussions

### Bug Report Template

```markdown
**Describe the bug**
A clear description of the bug

**To Reproduce**
Steps to reproduce:
1. Go to '...'
2. Click on '...'
3. Press '...'
4. See error

**Expected behavior**
What you expected to happen

**Screenshots**
If applicable, add screenshots

**Environment:**
- OS: [e.g., macOS, Windows, Linux]
- Browser: [e.g., Chrome, Firefox]
- Django version: [e.g., 4.2.1]
- Package version: [e.g., 0.2.2]

**Additional context**
Any other relevant information
```

## Suggesting Features

We welcome feature suggestions! Please:

1. **Check existing feature requests** to avoid duplicates
2. **Provide clear use cases** for the feature
3. **Consider Django Admin best practices** and accessibility
4. **Be open to discussion** about implementation approaches

### Feature Request Template

```markdown
**Feature Description**
Clear description of the proposed feature

**Use Case**
Why is this feature needed? What problem does it solve?

**Proposed Solution**
How would this feature work?

**Alternatives Considered**
What other approaches have you considered?

**Additional Context**
Mockups, examples, or references
```

## Questions?

- **General questions**: Post on the [Django Forum thread](https://forum.djangoproject.com/t/feedback-django-admin-keyboard-shortcuts/42783)
- **Bug reports**: Open an [issue](https://github.com/khanxmetu/django-admin-keyshortcuts/issues)
- **Feature requests**: Open an [issue](https://github.com/khanxmetu/django-admin-keyshortcuts/issues) with the "enhancement" label

## License

By contributing to this project, you agree that your contributions will be licensed under the project's [MIT License](LICENSE).

## Acknowledgments

Thank you for contributing to making Django Admin more accessible and user-friendly! 🎉
