/* global QUnit */
import {
    eventToHotkeyString,
    normalizeHotkey,
    normalizeSequence,
} from "../vendor/hotkey/hotkey.js";

QUnit.module("Hotkey: Physical key mapping");

QUnit.test("codeToCanonicalKey outputs stable physical keys", function(assert) {
    function simulate(code, shift=false) {
        return eventToHotkeyString({
            ctrlKey: false,
            altKey: false,
            metaKey: false,
            shiftKey: shift,
            code: code
        });
    }

    assert.equal(simulate("KeyA"), "a", "KeyA → a");
    assert.equal(simulate("KeyA", true), "A", "Shift+KeyA → A");

    assert.equal(simulate("Slash"), "/", "Slash → /");
    assert.equal(simulate("Slash", true), "?", "Shift+Slash → ?");
    
    assert.equal(simulate("Digit1"), "1", "Digit1 → 1");
    assert.equal(simulate("Digit1", true), "!", "Shift+Digit1 → !");
});

QUnit.module("Hotkey: Modifier behaviour");

QUnit.test("modifier combination ordering is stable", function(assert) {
    const ev = {
        ctrlKey: true,
        altKey: true,
        metaKey: false,
        shiftKey: true,
        code: "KeyS"
    };

    const out = eventToHotkeyString(ev);
    assert.equal(out, "Control+Alt+Shift+s", "Modifiers sorted in Django's expected order");
});

QUnit.module("Hotkey: Layout-neutral behavior");

QUnit.test("non-US layouts still map to correct canonical keys", function(assert) {

    // simulating a German keyboard: Shift+7 → "?"
    const ev_de = {
        ctrlKey: false,
        altKey: false,
        metaKey: false,
        shiftKey: true,
        code: "Slash",      // physical key is Slash on US keyboards
        key: "?"            // what event.key would normally show (ignored)
    };

    const out = eventToHotkeyString(ev_de);
    assert.equal(out, "?", "Canonical key mapping works independent of layout");
});

QUnit.module("Hotkey: normalizeHotkey / normalizeSequence");

QUnit.test("normalizeHotkey sorts modifiers and handles Mod on macOS", function(assert) {
    const sample = "Mod+Shift+a";
    const out_mac = normalizeHotkey(sample, "MacIntel");
    const out_win = normalizeHotkey(sample, "Windows");

    assert.equal(out_mac, "Meta+Shift+a", "Mac normalizes Mod→Meta");
    assert.equal(out_win, "Control+Shift+a", "Windows normalizes Mod→Control");
});

QUnit.test("normalizeSequence handles spaces between chords", function(assert) {
    const seq = "Control+a Control+b";
    const out = normalizeSequence(seq);
    assert.equal(out, "Control+a Control+b", "Sequence normalized correctly");
});

