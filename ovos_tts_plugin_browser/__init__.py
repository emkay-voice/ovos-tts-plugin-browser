"""ovos-tts-plugin-browser: the browser's own voices as an OVOS TTS plugin.

Chosen like any other TTS plugin (`tts.module`, the control panel's voice
settings), it hands speaking to the browser's Web Speech API
(`speechSynthesis`): the voices of the system the browser runs on, in many
languages, with nothing to download. The browser says for each voice whether
it is on the device (`localService`) or on the net (Chrome's Google voices,
Edge's natural voices) – a voice on the device keeps what Emkay says on the
device, a voice on the net does not, and the page shows which.

The browser plays the voice itself; it gives no audio to OVOS. So when this
plugin is chosen the host does not make a WAV: it hands the sentence to the
page (Emkay's py/emkay_mobile/speech.py sees `speaks_in_page` and posts the
text instead of audio), the page speaks it and reports start and end as for
any other sentence, so the face moves and OVOS knows when Emkay speaks.
`get_tts()`, the path that makes a WAV, cannot be used: a host that calls it
anyway (one that isn't a web page) gets an error, and its fallback TTS speaks
– as a device does when its TTS fails.

Config, under `tts.ovos-tts-plugin-browser` (all optional):

    voice   the name of the voice to use (as the browser lists it); default:
            the best one for OVOS' language, a voice on the device first
    rate    0.1 .. 10, default 1
    pitch   0 .. 2, default 1
"""
from ovos_plugin_manager.templates.tts import TTS
from ovos_utils import classproperty

PLUGIN = "ovos-tts-plugin-browser"


class BrowserTTSError(RuntimeError):
    """This TTS speaks in a web page, and there is none here."""


class BrowserTTS(TTS):
    """Speaking in the page (Emkay's web/browser-voice.js)."""

    #: the host hands the sentence to the page instead of asking for a WAV
    speaks_in_page = True

    def __init__(self, config=None):
        super().__init__(config=config or {}, audio_ext="wav")

    def get_tts(self, sentence, wav_file, lang=None, voice=None):
        raise BrowserTTSError("ovos-tts-plugin-browser speaks in the web page, "
                              "it makes no audio file")

    def page_settings(self) -> dict:
        """What the page needs besides the sentence and its language."""
        return {k: self.config[k] for k in ("voice", "rate", "pitch") if k in self.config}

    @classproperty
    def available_languages(cls) -> set:
        # whatever voices the browser has; that cannot be asked from here
        return set()
