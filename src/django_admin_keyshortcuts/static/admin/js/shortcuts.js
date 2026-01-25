/**
 * Django Admin Keyboard Shortcuts
 * 
 * Provides keyboard shortcut functionality for Django Admin interface.
 * Shortcuts can be enabled/disabled via a toggle and are persisted in localStorage.
 * 
 * @module shortcuts
 */

import { install, uninstall } from './vendor/hotkey/hotkey.js';

'use strict';
{
    const STORAGE_KEY = 'django.admin.shortcutsEnabled';
    const DEFAULT_ENABLED = 'true';
    
    let shortcutsEnabled = localStorage.getItem(STORAGE_KEY) || DEFAULT_ENABLED;

    /**
     * Install keyboard shortcuts on all elements with data-hotkey attribute.
     * Safely handles cases where elements may not exist.
     */
    function installShortcuts() {
        const elements = document.querySelectorAll('[data-hotkey]');
        if (elements.length === 0) {
            console.debug('No shortcut elements found to install');
            return;
        }
        
        for (const el of elements) {
            try {
                install(el);
            } catch (error) {
                console.error('Failed to install shortcut on element:', el, error);
            }
        }
    }

    /**
     * Uninstall keyboard shortcuts from all elements with data-hotkey attribute.
     */
    function uninstallShortcuts() {
        const elements = document.querySelectorAll('[data-hotkey]');
        for (const el of elements) {
            try {
                uninstall(el);
            } catch (error) {
                console.error('Failed to uninstall shortcut from element:', el, error);
            }
        }
    }

    /**
     * Initialize keyboard shortcuts and set up the enable/disable toggle.
     * Persists toggle state to localStorage for future sessions.
     */
    function initShortcuts() {
        const toggleShortcuts = document.getElementById('toggle-shortcuts');
        
        if (!toggleShortcuts) {
            console.warn('Shortcuts toggle element not found');
            return;
        }

        // Set initial state based on localStorage
        const isEnabled = shortcutsEnabled === 'true';
        toggleShortcuts.checked = isEnabled;
        toggleShortcuts.setAttribute('aria-checked', isEnabled);
        
        if (isEnabled) {
            installShortcuts();
        }
        
        // Handle toggle changes
        toggleShortcuts.addEventListener('change', function() {
            const newState = shortcutsEnabled !== 'true';
            shortcutsEnabled = newState ? 'true' : 'false';
            toggleShortcuts.setAttribute('aria-checked', newState);
            
            if (newState) {
                installShortcuts();
            } else {
                uninstallShortcuts();
            }
            
            try {
                localStorage.setItem(STORAGE_KEY, shortcutsEnabled);
            } catch (error) {
                console.error('Failed to save shortcuts preference:', error);
            }
        });
    }

    /**
     * Show the keyboard shortcuts help dialog.
     */
    function showShortcutsDialog() {
        const dialog = document.getElementById("shortcuts-dialog");
        
        if (!dialog) {
            console.error('Shortcuts dialog element not found');
            return;
        }
        
        try {
            dialog.showModal();
        } catch (error) {
            console.error('Failed to show shortcuts dialog:', error);
            // Fallback for browsers that don't support dialog.showModal()
            dialog.setAttribute('open', '');
        }
    }

    /**
     * Attach click handler to the shortcuts help button.
     */
    function showDialogOnClick() {
        const dialogButton = document.getElementById("open-shortcuts");
        
        if (!dialogButton) {
            console.debug('Shortcuts dialog button not found');
            return;
        }
        
        dialogButton.addEventListener("click", showShortcutsDialog);
    }

    /**
     * Initialize shortcuts when DOM is ready.
     */
    function init() {
        initShortcuts();
        showDialogOnClick();
    }

    // Run initialization when DOM is ready
    if (document.readyState === "loading") {
        document.addEventListener("DOMContentLoaded", init);
    } else {
        init();
    }
}
