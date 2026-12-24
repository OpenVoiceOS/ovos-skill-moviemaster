# Settings

<!-- agent-hint
covers: the settings file, the API key, each setting and its default
source: __init__.py, locale/en-US/dialog/no_valid_api.dialog
generated: no
verify: python3 docs/check_examples.py
see: voice-commands.md
-->

This page tells you how to set the TMDb API key and the two other settings.

## The settings file

The skill ID is `ovos-skill-moviemaster.openvoiceos`.
With the default OpenVoiceOS folders, the settings file is this one:

```text
~/.config/mycroft/skills/ovos-skill-moviemaster.openvoiceos/settings.json
```

The `XDG_CONFIG_HOME` variable and the OpenVoiceOS base folder name can change the path.
[Skill settings](https://openvoiceos.github.io/beta-technical-manual/skill-settings/) in the manual explains both.

Create the file if it does not exist, and put your key in it:

```json
{
  "apiv3": "your-tmdb-v3-key"
}
```

The skill reloads the settings when `ovos-core` reports a change of the file.
If a change has no effect, stop OpenVoiceOS. Make the change in the file again. Then start OpenVoiceOS.
Do not only restart OpenVoiceOS. The skill can write its old settings to the file when it stops.

## Keys

| Key | Default | Effect |
| --- | --- | --- |
| `apiv3` | `""` | Your TMDb v3 API key. |
| `search_depth` | `5` | The largest number of names or titles in one list: cast, genres, similar, popular, top rated and genre search. |
| `match_confidence` | `0.8` | How similar a title or genre must be to your words, from 0 to 1. A higher value accepts fewer results. |

Write `search_depth` and `match_confidence` as numbers, without quotes.
A `search_depth` in quotes fails after a restart ([#161](https://github.com/OpenVoiceOS/ovos-skill-moviemaster/issues/161)).

## The API key

The skill checks the key when it loads and when the settings change.
For the check, it asks TMDb for the popular list.
When the key is missing or the check fails, the skill says this:

> The A P I key that you entered is not valid.  Refer to the read me file for instructions on how to obtain one.

The [README](../README.md#install) tells you how to get a key.

- A missing key gives the same sentence as a wrong key ([#163](https://github.com/OpenVoiceOS/ovos-skill-moviemaster/issues/163)).
- A connection error during the check also disables a valid key. Restart the skill when the connection works ([#155](https://github.com/OpenVoiceOS/ovos-skill-moviemaster/issues/155)).
- Without a key, some questions get a second sentence about missing information ([#154](https://github.com/OpenVoiceOS/ovos-skill-moviemaster/issues/154)).

---

[← Prev](voice-commands.md) · [Home](index.md)
