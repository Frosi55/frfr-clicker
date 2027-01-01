NAMES = {
    0x08: "Backspace", 0x09: "Tab", 0x0D: "Enter", 0x10: "Shift", 0x11: "Ctrl", 0x13: "Pause", 0x14: "Caps Lock",
    0x20: "Space", 0x21: "Page Up", 0x22: "Page Down", 0x23: "End", 0x24: "Home",
    0x25: "Left", 0x26: "Up", 0x27: "Right", 0x28: "Down", 0x2C: "Print Screen", 0x2D: "Insert", 0x2E: "Delete",
    0x6A: "Num *", 0x6B: "Num +", 0x6D: "Num -", 0x6E: "Num .", 0x6F: "Num /", 0x90: "Num Lock", 0x91: "Scroll Lock",
    0xA0: "Left Shift", 0xA1: "Right Shift", 0xA2: "Left Ctrl", 0xA3: "Right Ctrl",
    0xBA: ";", 0xBB: "=", 0xBC: ",", 0xBD: "-", 0xBE: ".", 0xBF: "/", 0xC0: "`", 0xDB: "[", 0xDC: "\\", 0xDD: "]", 0xDE: "'",
}

MOUSE_NAMES = {"middle": "Middle Mouse", "x1": "Mouse Back", "x2": "Mouse Forward"}

BLOCKED = {0x01, 0x02, 0x12, 0x1B, 0x5B, 0x5C, 0x5D, 0xA4, 0xA5}

DEFAULT_HOTKEY = "k117"
DEFAULT_TARGET = "k32"


def name(code):
    if not code:
        return ""
    if code.startswith("m"):
        return MOUSE_NAMES.get(code[1:], code)
    vk = int(code[1:])
    if 0x70 <= vk <= 0x87:
        return f"F{vk - 0x6F}"
    if 0x30 <= vk <= 0x39 or 0x41 <= vk <= 0x5A:
        return chr(vk)
    if 0x60 <= vk <= 0x69:
        return f"Num {vk - 0x60}"
    return NAMES.get(vk, f"Key {vk}")


def valid(code, allow_mouse):
    if not isinstance(code, str) or len(code) < 2:
        return False
    if code.startswith("m"):
        return allow_mouse and code[1:] in MOUSE_NAMES
    if code.startswith("k") and code[1:].isdigit():
        vk = int(code[1:])
        return 0 < vk < 256 and vk not in BLOCKED
    return False
