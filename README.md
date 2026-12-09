# <img src='https://raw.githubusercontent.com/emkay-voice/ovos-tts-plugin-browser/main/icon.png' card_color='#000000' width='50' height='50' style='vertical-align:bottom'/> ovos-tts-plugin-browser

An [OpenVoiceOS](https://openvoiceos.org) text-to-speech plugin that uses the
**browser's own voices** (the Web Speech API, `speechSynthesis`): the voices
of the system the browser runs on.

It was made for [Emkay](https://github.com/emkay-voice/emkay), OpenVoiceOS in
the browser (Pyodide), and only makes sense where OVOS runs in a web page.

- **Many languages, nothing to download** – handy on a small or older device
  that can't run a voice model like Piper well, and it doesn't load the
  OpenVoiceOS servers.
- **Honest about where it speaks**: the browser says for each voice whether it
  is on the device (`localService`) or on the net. Safari's voices, and most
  voices on a phone, are on the device – nothing leaves it. Chrome's *Google*
  voices and Edge's *natural* voices are on the net: what Emkay says goes to
  Google or Microsoft. Emkay picks a voice on the device first, and shows it
  when the voice in use is on the net.

## How it works

The browser plays the voice itself and gives no audio. So when this plugin is
chosen (`tts.module: ovos-tts-plugin-browser`), the host makes no WAV: it
hands the sentence to the page (`speaks_in_page`), the page speaks it and
reports when it starts and ends, as for any other sentence – so the face
moves (the mouth follows the text, less exactly than with Piper's phonemes)
and OVOS knows when the device speaks.

`get_tts()`, the path that makes a WAV, can't be used: a host that calls it
anyway gets an error, and its fallback TTS speaks, as on a device whose TTS
fails.

Emkay's page side is in
[`web/browser-voice.js`](https://github.com/emkay-voice/emkay/blob/main/web/browser-voice.js),
and the sentence is handed over in
[`py/emkay_mobile/speech.py`](https://github.com/emkay-voice/emkay/blob/main/py/emkay_mobile/speech.py).

Known browser quirks it works around: the voice list arriving late
(`voiceschanged`), Chrome stopping an utterance after about 15 seconds (it is
spoken sentence by sentence), and browsers with no voices (Firefox on some
Linux systems, Edge on Android) – then the plugin isn't offered.

## Config

```json
"tts": {
  "module": "ovos-tts-plugin-browser",
  "fallback_module": "ovos-tts-plugin-piper-browser",
  "ovos-tts-plugin-browser": {"voice": "Sara", "rate": 1, "pitch": 1}
}
```

All of `voice`, `rate` and `pitch` are optional. Without `voice`, the best
voice for OVOS' language (`lang`) is used, one on the device first.

## License

Apache-2.0. Made by [emkay-voice](https://github.com/emkay-voice), maintained by Andreas Lorensen.
