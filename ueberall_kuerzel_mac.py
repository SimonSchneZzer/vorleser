"""Globales Tastenkürzel (macOS) über RegisterEventHotKey (Carbon) – braucht keine Erlaubnis.

Bis 3.3.2 hat ein NSEvent-Monitor alle Tastendrücke mitgelesen und das Kürzel herausgesucht. Das braucht die Erlaubnis
„Bedienungshilfen“, und neuere macOS-Versionen (Einstellung „System & App Protection Override“) liefern trotz Erlaubnis
keine Tastendrücke anderer Apps mehr – das Kürzel tat gar nichts (Simon, 29.11.2026). Ein angemeldetes Kürzel meldet
macOS dagegen selbst, ohne Erlaubnis, in jeder App und auch, wenn Vorleser vorne ist.

Nur ctypes (Carbon kommt mit macOS). Muss auf dem Haupt-Thread laufen (Ereignisse kommen über NSApplication).
Ist die Kombination schon belegt (oder lehnt macOS sie ab, z. B. nur ⌥/⌥⇧ ohne ⌃/⌘), liefert `anmelden` False.
"""
from __future__ import annotations

import ctypes

_CARBON = "/System/Library/Frameworks/Carbon.framework/Carbon"
# Carbon-Zusatztasten
CMD, SHIFT, OPTION, CONTROL = 0x100, 0x200, 0x800, 0x1000
_K_EVENT_CLASS_KEYBOARD = int.from_bytes(b"keyb", "big")
_K_EVENT_HOTKEY_PRESSED = 5
_SIGNATURE = int.from_bytes(b"VORL", "big")


class _HotKeyID(ctypes.Structure):
    _fields_ = [("signature", ctypes.c_uint32), ("id", ctypes.c_uint32)]


class _EventTypeSpec(ctypes.Structure):
    _fields_ = [("eventClass", ctypes.c_uint32), ("eventKind", ctypes.c_uint32)]


_HANDLER = ctypes.CFUNCTYPE(ctypes.c_int32, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p)
_state = {"lib": None, "handler": None, "ref": None, "callback": None}


def _lib():
    if _state["lib"] is None:
        lib = ctypes.cdll.LoadLibrary(_CARBON)
        lib.GetApplicationEventTarget.restype = ctypes.c_void_p
        lib.InstallEventHandler.restype = ctypes.c_int32
        lib.InstallEventHandler.argtypes = [ctypes.c_void_p, _HANDLER, ctypes.c_uint32,
                                            ctypes.POINTER(_EventTypeSpec), ctypes.c_void_p, ctypes.c_void_p]
        lib.RegisterEventHotKey.restype = ctypes.c_int32
        lib.RegisterEventHotKey.argtypes = [ctypes.c_uint32, ctypes.c_uint32, _HotKeyID, ctypes.c_void_p,
                                            ctypes.c_uint32, ctypes.POINTER(ctypes.c_void_p)]
        lib.UnregisterEventHotKey.restype = ctypes.c_int32
        lib.UnregisterEventHotKey.argtypes = [ctypes.c_void_p]
        _state["lib"] = lib
    return _state["lib"]


def _gedrueckt(_call, _event, _data) -> int:
    cb = _state["callback"]
    if cb is not None:
        try:
            cb()
        except Exception as e:                       # nie eine Ausnahme in den Carbon-Aufruf zurückwerfen
            print(f"[überall] Kürzel: {e!r}", flush=True)
    return 0


def modifiers(hk: dict) -> int:
    return ((CONTROL if hk.get("ctrl") else 0) | (OPTION if hk.get("alt") else 0)
            | (SHIFT if hk.get("shift") else 0) | (CMD if hk.get("meta") else 0))


def anmelden(keycode: int, mods: int, callback) -> bool:
    """Kürzel (neu) anmelden; ein vorher angemeldetes wird ersetzt. True, wenn macOS es angenommen hat."""
    lib = _lib()
    abmelden()
    _state["callback"] = callback
    if _state["handler"] is None:                    # Handler einmal pro Lauf; die Referenz muss am Leben bleiben
        handler = _HANDLER(_gedrueckt)
        spec = _EventTypeSpec(_K_EVENT_CLASS_KEYBOARD, _K_EVENT_HOTKEY_PRESSED)
        err = lib.InstallEventHandler(lib.GetApplicationEventTarget(), handler, 1, ctypes.byref(spec), None, None)
        if err != 0:
            print(f"[überall] Kürzel-Handler: Fehler {err}", flush=True)
            return False
        _state["handler"] = handler
    ref = ctypes.c_void_p()
    err = lib.RegisterEventHotKey(keycode, mods, _HotKeyID(_SIGNATURE, 1), lib.GetApplicationEventTarget(), 0,
                                  ctypes.byref(ref))
    if err != 0 or not ref.value:
        print(f"[überall] Kürzel abgelehnt (Fehler {err}) – belegt oder von macOS nicht erlaubt", flush=True)
        return False
    _state["ref"] = ref
    return True


def abmelden() -> None:
    ref = _state["ref"]
    if ref is not None:
        _lib().UnregisterEventHotKey(ref)
        _state["ref"] = None
