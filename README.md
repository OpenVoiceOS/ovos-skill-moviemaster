# Movie Master

<!-- agent-hint
covers: what the skill does, install, the TMDb API key, sample sentences, settings
source: __init__.py, pyproject.toml, locale/en-US/, test/end2end/golden_utterances_en-US.jsonl
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This [OpenVoiceOS](https://github.com/OpenVoiceOS) skill answers questions about films with data from [The Movie Database (TMDb)](https://www.themoviedb.org/).
It gives the plot, release date, cast, genres and running time of a film.
It also lists similar, popular and top rated films, and films or TV shows of one genre.

## Install

```bash
uv pip install --prerelease=allow ovos-skill-moviemaster
```

The stable release on PyPI requires `ovos-workshop` older than 8.0.0 and has no genre search. Thus the command installs a prerelease.

Run the command in the environment that runs OpenVoiceOS, then restart OpenVoiceOS.

The skill needs an internet connection and your own free TMDb API key.
It has no built-in key.

1. Make an account [at TMDb](https://www.themoviedb.org/account/signup).
2. Get an API key from the [API settings of your account](https://www.themoviedb.org/settings/api). TMDb gives a v3 key and a v4 key. Use the v3 key.
3. Put the key in the `apiv3` setting. [Settings](docs/settings.md) tells you where the file is.

Without a key, the skill says that the key is not valid and answers no question.

## What to say

| You say | Result | It answers |
| --- | --- | --- |
| "Tell me about the movie Stripes" | The plot summary | `here is a synopsis of the movie {movie}.` |
| "When was the movie Stripes made" | The release date | `the movie {movie} was made on {year}` |
| "who acts in the movie Stripes" | The cast | `Here is the cast of {movie}; {actorlist} and {lastactor}` |
| "how long is the movie Titanic" | The running time | `The movie {movie} is {runtime} minutes long.` |
| "recommend a movie like Inception" | Similar films | `I recommend the movies {movielist} and {lastmovie}, if you like the movie {movie}` |
| "show me popular movies" | The TMDb popular list | `{popularlist} and {lastmovie} top the movie charts right now.` |
| "find action movies" | Films of one genre | `the movies with the genre {genre} are;` |
| "find comedy tv shows" | TV shows of one genre | `the TV shows with the genre {genre} are;` |

The skill picks one of the lines in the dialog file, so the words of an answer can differ.
It also has sentences in other languages, for example "quanto tempo dura o filme Stripes" (pt-PT), "combien de temps dure le film Stripes" (fr-FR) and "hoe lang is de film Stripes" (nl-NL).
[Voice commands](docs/voice-commands.md) lists every intent, every language and the known limits.

## Settings

| Key | Default | Effect |
| --- | --- | --- |
| `apiv3` | `""` | Your TMDb v3 API key. |
| `search_depth` | `5` | The largest number of names or titles in one list. |
| `match_confidence` | `0.8` | How similar a title or genre must be to your words, from 0 to 1. |

## Documentation

| Page | What you get there |
| --- | --- |
| [Voice commands](docs/voice-commands.md) | Every intent with a sentence and an answer, the languages and the limits |
| [Settings](docs/settings.md) | The settings file, the API key and the effect of each setting |
| [OVOS technical manual](https://openvoiceos.github.io/beta-technical-manual/skill-examples-fun/) | This skill among the other fun skills of OpenVoiceOS |

## Related projects

- [ovos-skill-wikipedia](https://github.com/OpenVoiceOS/ovos-skill-wikipedia): general knowledge lookups.
- [ovos-skill-pokepedia](https://github.com/OpenVoiceOS/ovos-skill-pokepedia): a second information lookup skill.

## Credits

<img src="PrimaryLogo_Green.png" width="50" alt="The Movie Database logo">

The skill uses [tmdbv3api](https://github.com/AnthonyBloomer/tmdbv3api), a Python wrapper for the TMDb API.
It uses the TMDb API.
This skill is not endorsed or certified by TMDb.
Information is available [at TMDb](https://www.themoviedb.org/).

## License

[Apache-2.0](LICENSE)
