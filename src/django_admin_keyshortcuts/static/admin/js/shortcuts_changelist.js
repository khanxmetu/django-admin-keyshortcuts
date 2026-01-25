/**
 * Django Admin Changelist Keyboard Shortcuts
 * 
 * Provides keyboard navigation for changelist checkboxes and action selection.
 * Allows users to navigate (j/k), select (x), and focus actions (a) using keyboard.
 * 
 * @module shortcuts_changelist
 */

'use strict';
{
    let checkboxes = null;
    let currentCheckbox = null;

    /**
     * Initialize shortcuts by caching checkbox elements.
     * Includes both the "select all" checkbox and individual row checkboxes.
     */
    function setUpShortcuts() {
        checkboxes = Array.from(
            document.querySelectorAll("#action-toggle, .action-select")
        );
        
        if (checkboxes.length === 0) {
            console.debug('No action checkboxes found on this page');
        }
    }

    /**
     * Focus the previous checkbox in the list.
     * Wraps around to the last checkbox if at the beginning.
     */
    function focusPreviousCheckbox() {
        if (!checkboxes || !checkboxes.length) {
            console.debug('No checkboxes available for navigation');
            return;
        }
        
        if (!currentCheckbox || currentCheckbox === checkboxes[0]) {
            currentCheckbox = checkboxes[checkboxes.length - 1];
        } else {
            const currentIndex = checkboxes.indexOf(currentCheckbox);
            if (currentIndex > 0) {
                currentCheckbox = checkboxes[currentIndex - 1];
            }
        }
        
        if (currentCheckbox) {
            currentCheckbox.focus();
        }
    }

    /**
     * Focus the next checkbox in the list.
     * Wraps around to the first checkbox if at the end.
     */
    function focusNextCheckbox() {
        if (!checkboxes || !checkboxes.length) {
            console.debug('No checkboxes available for navigation');
            return;
        }
        
        if (!currentCheckbox || currentCheckbox === checkboxes[checkboxes.length - 1]) {
            currentCheckbox = checkboxes[0];
        } else {
            const currentIndex = checkboxes.indexOf(currentCheckbox);
            if (currentIndex < checkboxes.length - 1) {
                currentCheckbox = checkboxes[currentIndex + 1];
            }
        }
        
        if (currentCheckbox) {
            currentCheckbox.focus();
        }
    }

    /**
     * Toggle the currently focused checkbox.
     */
    function selectCheckbox() {
        if (!currentCheckbox) {
            console.debug('No checkbox currently focused');
            return;
        }
        
        try {
            currentCheckbox.click();
        } catch (error) {
            console.error('Failed to toggle checkbox:', error);
        }
    }

    /**
     * Focus the actions dropdown select element.
     */
    function selectActionsSelect() {
        const actionsSelect = document.querySelector("select[name=action]");
        
        if (!actionsSelect) {
            console.debug('Actions dropdown not found on this page');
            return;
        }
        
        try {
            actionsSelect.focus();
        } catch (error) {
            console.error('Failed to focus actions dropdown:', error);
        }
    }

    /**
     * Bind shortcut handler functions to hidden button elements.
     * These buttons are triggered by the hotkey library.
     */
    function bindShortcutActionsToButtons() {
        const bindings = [
            { id: "keyshortcut-prev-btn", handler: focusPreviousCheckbox },
            { id: "keyshortcut-next-btn", handler: focusNextCheckbox },
            { id: "keyshortcut-select-btn", handler: selectCheckbox },
            { id: "keyshortcut-select-actions-btn", handler: selectActionsSelect }
        ];
        
        for (const { id, handler } of bindings) {
            const button = document.getElementById(id);
            if (button) {
                button.addEventListener("click", handler);
            } else {
                console.warn(`Shortcut button #${id} not found`);
            }
        }
    }

    /**
     * Initialize changelist shortcuts when DOM is ready.
     */
    function init() {
        setUpShortcuts();
        bindShortcutActionsToButtons();
    }

    // Run initialization when DOM is ready
    if (document.readyState === "loading") {
        document.addEventListener("DOMContentLoaded", init);
    } else {
        init();
    }
}

