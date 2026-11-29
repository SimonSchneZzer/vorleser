"""Markierten Text in anderen Apps über die Bedienungshilfen (Accessibility-API) holen – macOS.

Das simulierte ⌘C kam nicht überall an (ChatGPT-App, Simon 29.11.2026: „Kein markierter Text gefunden“, obwohl Text
markiert war). Darum zuerst direkt fragen (`markierung`: AXSelectedText des fokussierten Elements), und wenn eine App
nichts verrät, ihren eigenen Menüpunkt „Kopieren“ (⌘C ohne weitere Tasten) drücken (`kopieren_ueber_menue`) – der geht
an dieselbe Stelle wie ein echtes ⌘C, auch wenn die App künstliche Tastendrücke ignoriert.

Nur ctypes + PyObjC (kommt mit pywebview), keine neue Abhängigkeit. Braucht die Erlaubnis „Bedienungshilfen“; ohne sie
liefern alle Aufrufe einen Fehlercode und hier kommt None zurück. Jede Abfrage hat ein kurzes Zeitlimit, damit eine
hängende App das Kürzel nicht blockiert.
"""
from __future__ import annotations

import ctypes

_AX = "/System/Library/Frameworks/ApplicationServices.framework/ApplicationServices"
_CF = "/System/Library/Frameworks/CoreFoundation.framework/CoreFoundation"
TIMEOUT = 0.6                     # Sekunden je Abfrage an eine App
# AXError, wenn macOS die Bedienung dieser App verweigert: kAXErrorAPIDisabled, kAXErrorCannotComplete
GESPERRT_FEHLER = (-25211, -25204)
_lib = None
_cf = None
letzter_grund = ""                # fürs Log: warum nichts gefunden wurde
gesperrt = False                  # letzte Menü-Abfrage: Menüleiste nicht lesbar → Vorleser darf diese App nicht bedienen


def _libs():
    global _lib, _cf
    if _lib is None:
        lib = ctypes.cdll.LoadLibrary(_AX)
        vp, i32 = ctypes.c_void_p, ctypes.c_int32
        lib.AXUIElementCreateSystemWide.restype = vp
        lib.AXUIElementCreateApplication.restype = vp
        lib.AXUIElementCreateApplication.argtypes = [i32]
        lib.AXUIElementCopyAttributeValue.restype = i32
        lib.AXUIElementCopyAttributeValue.argtypes = [vp, vp, ctypes.POINTER(vp)]
        lib.AXUIElementSetAttributeValue.restype = i32
        lib.AXUIElementSetAttributeValue.argtypes = [vp, vp, vp]
        lib.AXUIElementPerformAction.restype = i32
        lib.AXUIElementPerformAction.argtypes = [vp, vp]
        lib.AXUIElementSetMessagingTimeout.restype = i32
        lib.AXUIElementSetMessagingTimeout.argtypes = [vp, ctypes.c_float]
        cf = ctypes.cdll.LoadLibrary(_CF)
        cf.CFRelease.argtypes = [vp]
        cf.CFRetain.argtypes = [vp]
        cf.CFRetain.restype = vp
        _lib, _cf = lib, cf
    return _lib, _cf


class _El:
    """Ein AXUIElement (eigene Referenz, wird beim Aufräumen freigegeben)."""
    def __init__(self, ptr: int):
        self.ptr = ptr
        _libs()[0].AXUIElementSetMessagingTimeout(ptr, TIMEOUT)

    def __del__(self):
        try:
            _libs()[1].CFRelease(self.ptr)
        except Exception:
            pass


_keys: dict[str, int] = {}


def _cfstr(s: str):
    """CFString für einen Attribut-/Aktionsnamen (einmal erzeugt, bleibt für die Laufzeit – es sind nur wenige)."""
    if s not in _keys:
        cf = _libs()[1]
        cf.CFStringCreateWithCString.restype = ctypes.c_void_p
        cf.CFStringCreateWithCString.argtypes = [ctypes.c_void_p, ctypes.c_char_p, ctypes.c_uint32]
        _keys[s] = cf.CFStringCreateWithCString(None, s.encode(), 0x08000100)   # kCFStringEncodingUTF8
    return None, _keys[s]


def _attr(el: _El, name: str):
    """Wert eines Attributs als Python-/ObjC-Objekt; AXUIElement-Werte als _El. None bei Fehler."""
    import objc
    lib, cf = _libs()
    keep, key = _cfstr(name)
    out = ctypes.c_void_p()
    err = lib.AXUIElementCopyAttributeValue(el.ptr, key, ctypes.byref(out))
    if err != 0 or not out.value:
        return None
    if _ist_element(out.value):
        return _El(out.value)                  # Copy-Referenz geht an _El über
    try:
        return objc.objc_object(c_void_p=out.value)    # NSString/NSNumber/NSArray (PyObjC hält eigene Referenz)
    finally:
        cf.CFRelease(out.value)


def _ist_element(ptr: int) -> bool:
    cf = _libs()[1]
    cf.CFGetTypeID.argtypes = [ctypes.c_void_p]
    cf.CFGetTypeID.restype = ctypes.c_ulong
    lib = _libs()[0]
    lib.AXUIElementGetTypeID.restype = ctypes.c_ulong
    return cf.CFGetTypeID(ptr) == lib.AXUIElementGetTypeID()


def _kinder(el: _El) -> list[_El]:
    """AXChildren: Liste von AXUIElements – jedes mit eigener Referenz (CFRetain), unabhängig vom Array."""
    import objc
    lib, cf = _libs()
    keep, key = _cfstr("AXChildren")
    out = ctypes.c_void_p()
    if lib.AXUIElementCopyAttributeValue(el.ptr, key, ctypes.byref(out)) != 0 or not out.value:
        return []
    try:
        arr = objc.objc_object(c_void_p=out.value)
        res = []
        for item in arr:
            p = objc.pyobjc_id(item)
            if _ist_element(p):
                res.append(_El(cf.CFRetain(p)))
        return res
    finally:
        cf.CFRelease(out.value)


def _vordere_app() -> _El | None:
    from AppKit import NSWorkspace
    app = NSWorkspace.sharedWorkspace().frontmostApplication()
    if app is None:
        return None
    lib = _libs()[0]
    el = _El(lib.AXUIElementCreateApplication(int(app.processIdentifier())))
    # Bewusst NICHT AXManualAccessibility/AXEnhancedUserInterface setzen: das schaltet in Electron-Apps die volle
    # Bedienungshilfen-Unterstützung ein (Leistung, VS Code wechselt evtl. in den Screenreader-Modus). Solche Apps
    # erreichen ⌘C bzw. der Menüpunkt „Kopieren“.
    return el


def markierung() -> str | None:
    """Markierter Text im fokussierten Element der vorderen App – ohne Zwischenablage. None, wenn die App nichts sagt."""
    global letzter_grund
    try:
        app = _vordere_app()
        if app is None:
            letzter_grund = "keine vordere App"
            return None
        fokus = _attr(app, "AXFocusedUIElement")
        if not isinstance(fokus, _El):
            sw = _El(_libs()[0].AXUIElementCreateSystemWide())
            fokus = _attr(sw, "AXFocusedUIElement")
        if not isinstance(fokus, _El):
            letzter_grund = "kein fokussiertes Element"
            return None
        text = _attr(fokus, "AXSelectedText")
        if text:
            return str(text).strip() or None
        letzter_grund = f"Element {_attr(fokus, 'AXRole')} ohne markierten Text"
    except Exception as e:
        letzter_grund = f"Fehler {e!r}"
    return None


def kopieren_ueber_menue() -> bool:
    """Den Menüpunkt mit ⌘C (ohne weitere Tasten) der vorderen App drücken. True, wenn einer gedrückt wurde."""
    global letzter_grund, gesperrt
    gesperrt, letzter_grund = False, ""
    try:
        app = _vordere_app()
        bar = _attr(app, "AXMenuBar") if app else None
        if not isinstance(bar, _El):
            # Jede normale App hat eine Menüleiste. Nicht lesbar heißt: macOS lässt Vorleser diese App nicht bedienen
            # (neuere macOS: „System & App Protection Override“ › Vorleser › Apps, hier fehlt sie oder „Fragen“)
            letzter_grund, gesperrt = "Menüleiste nicht lesbar (App nicht freigegeben?)", True
            return False
        keep, press = _cfstr("AXPress")
        for oben in _kinder(bar)[1:6]:               # Apple-Menü auslassen; „Bearbeiten“ ist fast immer dabei
            for menue in _kinder(oben):
                for punkt in _kinder(menue):
                    if str(_attr(punkt, "AXMenuItemCmdChar") or "").upper() != "C":
                        continue
                    if int(_attr(punkt, "AXMenuItemCmdModifiers") or 0) != 0 or not _attr(punkt, "AXEnabled"):
                        continue                     # 0 = nur ⌘; ausgegraut = nichts markiert
                    err = _libs()[0].AXUIElementPerformAction(punkt.ptr, press)
                    letzter_grund = f"„Kopieren“ gedrückt (AX {err})"
                    if err in GESPERRT_FEHLER:
                        gesperrt = True
                    return err == 0
        letzter_grund = "kein Menüpunkt „Kopieren“ aktiv"
    except Exception as e:
        letzter_grund = f"Fehler {e!r}"
    return False
