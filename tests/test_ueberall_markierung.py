"""„Markierten Text vorlesen“ (macOS): Reihenfolge der Wege und Bedienungshilfen-Aufrufe ohne Absturz.

ChatGPT-App (29.11.2026): gibt über die Bedienungshilfen nichts preis, ⌘C kam mit gehaltenem ⇧ (Kürzel ⌥⇧⌘K) als ⇧⌘C
an → „Kein markierter Text gefunden“. Jetzt: Bedienungshilfen → ⌘C (alle Zusatztasten abgewartet) → Menü „Kopieren“.
"""
import sys

import pytest

import paths
import ueberall

mac = pytest.mark.skipif(sys.platform != "darwin", reason="nur macOS")


@pytest.fixture
def wege(monkeypatch):
    import ueberall_ax
    calls = []
    monkeypatch.setattr(paths, "IS_WIN", False)
    monkeypatch.setattr(ueberall, "_vordere_app_name", lambda anzeige=False: "Test" if anzeige else "test.app")

    def setze(direkt=None, cmd_c=None, menue=None, gesperrt=False):
        monkeypatch.setattr(ueberall_ax, "markierung", lambda: calls.append("direkt") or direkt)
        monkeypatch.setattr(ueberall_ax, "gesperrt", gesperrt)
        kopien = {ueberall._cmd_c: cmd_c, ueberall_ax.kopieren_ueber_menue: menue}
        monkeypatch.setattr(ueberall, "_kopie", lambda f: calls.append(f.__name__) or kopien[f])
        return calls
    return setze


def test_direkt_zuerst(wege):
    calls = wege(direkt="Hallo")
    assert ueberall._markierung_holen() == ("Hallo", "Bedienungshilfen", None) and calls == ["direkt"]


def test_menue_kopieren_wenn_cmd_c_nichts_bringt(wege):
    calls = wege(menue="Aus ChatGPT")
    assert ueberall._markierung_holen() == ("Aus ChatGPT", "Menü Kopieren", None)
    assert calls == ["direkt", "_cmd_c", "kopieren_ueber_menue"]


def test_nichts_gefunden_mit_grund_im_log(wege, capsys):
    wege()
    assert ueberall._markierung_holen() == (None, "", None)
    log = capsys.readouterr().out
    assert "keine Markierung gefunden (test.app)" in log and "⌘C: keine Kopie" in log


@mac
def test_cmd_c_wartet_auf_alle_zusatztasten():
    import inspect
    quelle = inspect.getsource(ueberall._cmd_c)
    for maske in ("Control", "Alternate", "Shift", "Command"):
        assert f"kCGEventFlagMask{maske}" in quelle


@mac
def test_bedienungshilfen_stuerzen_nie_ab():
    """Echte Aufrufe: mit oder ohne Erlaubnis kommt Text/None bzw. True/False – nie eine Ausnahme."""
    import ueberall_ax
    assert ueberall_ax.markierung() is None or isinstance(ueberall_ax.markierung(), str)
    assert ueberall_ax._cfstr("AXRole")[1] == ueberall_ax._cfstr("AXRole")[1]        # einmal erzeugt


@mac
def test_kuerzel_bei_macos_anmelden():
    """Kürzel über RegisterEventHotKey (ohne Erlaubnis) – neuere macOS liefern dem Mitlesen keine Tasten mehr."""
    import ueberall_kuerzel_mac as k
    assert k.modifiers({"ctrl": True, "alt": True, "shift": False, "meta": False}) == k.CONTROL | k.OPTION
    ok = k.anmelden(111, k.CONTROL | k.OPTION | k.CMD, lambda: None)   # ⌃⌥⌘F12 – stört nichts
    k.abmelden()
    assert ok in (True, False)                                          # ohne Bildschirmsitzung (CI) evtl. False


def test_gesperrte_app_wird_benannt(wege):
    wege(gesperrt=True)
    assert ueberall._markierung_holen() == (None, "", "Test")


@pytest.fixture
def ablauf(monkeypatch):
    """vorlesen() ohne Fenster/Server: was wird gezeigt?"""
    shown = {}
    monkeypatch.setattr(ueberall, "_markierung_im_fenster", lambda: None)
    monkeypatch.setattr(ueberall, "_api", lambda path, body=None: {"id": "q" * 32})
    monkeypatch.setattr(ueberall, "_mini_zeigen", lambda qid, frage, slow, **k: shown.update(mini=qid, frage=frage))
    monkeypatch.setattr(ueberall, "_mini_hinweis", lambda app: shown.update(hinweis=app))
    monkeypatch.setattr(ueberall, "_main_js", lambda code: shown.update(js=code))
    monkeypatch.setattr(ueberall, "_focus_main", lambda: None)
    monkeypatch.setattr(ueberall, "_zwischenablage", lambda: "Kopierter Text")
    monkeypatch.setattr(paths, "IS_MAC", True)
    return shown


def test_gerade_kopiert_ohne_rueckfrage(ablauf, monkeypatch):
    monkeypatch.setattr(ueberall, "ist_erlaubt", lambda: False)        # auch ganz ohne Erlaubnis
    monkeypatch.setattr(ueberall, "_ablage", {**ueberall._ablage, "seit": __import__("time").time()})
    ueberall.vorlesen()
    assert ablauf.get("frage") is False and "js" not in ablauf


def test_alte_ablage_ohne_erlaubnis_zeigt_dialog(ablauf, monkeypatch):
    monkeypatch.setattr(ueberall, "ist_erlaubt", lambda: False)
    monkeypatch.setattr(ueberall, "_ablage", {**ueberall._ablage, "seit": 0.0})
    ueberall.vorlesen()
    assert "ueberallErlaubnis" in ablauf["js"] and "mini" not in ablauf


def test_gesperrte_app_zeigt_hinweis_statt_alter_ablage(ablauf, monkeypatch):
    monkeypatch.setattr(ueberall, "ist_erlaubt", lambda: True)
    monkeypatch.setattr(ueberall, "_ablage", {**ueberall._ablage, "seit": 0.0})
    monkeypatch.setattr(ueberall, "_markierung_holen", lambda: (None, "", "ChatGPT"))
    ueberall.vorlesen()
    assert ablauf == {"hinweis": "ChatGPT"}


def test_nichts_markiert_fragt_wie_bisher(ablauf, monkeypatch):
    monkeypatch.setattr(ueberall, "ist_erlaubt", lambda: True)
    monkeypatch.setattr(ueberall, "_ablage", {**ueberall._ablage, "seit": 0.0})
    monkeypatch.setattr(ueberall, "_markierung_holen", lambda: (None, "", None))
    ueberall.vorlesen()
    assert ablauf.get("frage") is True
