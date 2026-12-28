# Voice commands

<!-- agent-hint
covers: intents, sample sentences, answers, title and genre matching, languages, limits
source: __init__.py, locale/, test/end2end/
generated: no
verify: python3 docs/check_examples.py
see: settings.md
-->

This page tells you what to say to the skill and what it answers.

## Intents

Each intent is a `.intent` file in `locale/<lang>/vocab/`.
The answers are lines of the `.dialog` files in `locale/en-US/dialog/`.

| Intent | You say | It answers | Dialog file |
| --- | --- | --- | --- |
| `movie_description.intent` | "Tell me about the movie Stripes" | `here is a synopsis of the movie {movie}.` | `movie_description.dialog` |
| `movie_year.intent` | "When was the movie Stripes made" | `the movie {movie} was made on {year}` | `movie_year.dialog` |
| `movie_cast.intent` | "who acts in the movie Stripes" | `Here is the cast of {movie}; {actorlist} and {lastactor}` | `movie_cast.dialog` |
| `movie_genres.intent` | "what genres does the movie Stripes belong to" | `People consider the movie a {genrelist} or {genrelistlast}` | `movie_genre_multiple.dialog` |
| `movie_runtime.intent` | "how long is the movie Titanic" | `The movie {movie} is {runtime} minutes long.` | `movie_runtime.dialog` |
| `movie_recommendations.intent` | "recommend a movie like Inception" | `I recommend the movies {movielist} and {lastmovie}, if you like the movie {movie}` | `movie_recommendations.dialog` |
| `movie_popular.intent` | "show me popular movies" | `{popularlist} and {lastmovie} top the movie charts right now.` | `movie_popular.dialog` |
| `movie_top.intent` | "what are the top rated films" | `{toplist}, and {lastmovie} are the top movies playing now.` | `movie_top.dialog` |
| `movie_genre_search.intent` | "find action movies" | `the movies with the genre {genre} are;` | `genre_movie_search.dialog` |
| `genre_tv_search.intent` | "find comedy tv shows" | `the TV shows with the genre {genre} are;` | `genre_tv_search.dialog` |

- For a description, the skill then speaks the TMDb summary one sentence at a time.
- `{year}` holds the full release date, not only the year. `{when}` is the same date with its own preposition or case, for a sentence that has none: German `wurde {when} veröffentlicht`.
- For a genre search, the skill speaks the list of titles after the answer.
- The popular and top rated intents read those two TMDb lists. They do not check which films are in cinemas.
- The skill has no question about a person. It lists the cast of a film ([#164](https://github.com/OpenVoiceOS/ovos-skill-moviemaster/issues/164)).

## How the skill finds a film

The skill searches TMDb for the words that you say in place of the title.
It takes the first result whose title is similar enough to those words.
The `match_confidence` [setting](settings.md) sets how similar.

The skill asks TMDb for results in the language of your request.
When no title is similar enough, it says that it has no information on the film.

## How the skill finds a genre

The skill compares your genre word with the TMDb genre names for films or for TV shows.
This comparison ignores upper and lower case.
The words in `locale/<lang>/vocab/genre.entity` are example genre words.
The list of titles comes from the TMDb search by genre, with the most popular first.

## Languages

| Language | Code | A sentence for the running time |
| --- | --- | --- |
| Portuguese (Portugal) | pt-PT | "quanto tempo dura o filme Stripes" |
| Portuguese (Brazil) | pt-BR | "Qual é o tempo do filme Stripes" |
| Spanish (Colombia) | es-CO | "Cuánto dura la película Stripes" |
| French | fr-FR | "combien de temps dure le film Stripes" |
| Italian | it-IT | "Quanto dura il film Stripes" |
| German | de-DE | "suche die Laufzeit des Films Stripes" |
| Dutch | nl-NL | "hoe lang is de film Stripes" |
| Danish | da-DK | "Hvor lang tid er filmen Stripes" |
| Kabyle | kab | not supported |
| Hindi | hi-IN | not supported |
| Bengali | bn-IN | not supported |
| Marwari | mwr | not supported |
| Catalan | ca-ES | "Quant dura la pel·lícula Stripes" |
| English | en-US | "How long is the movie Stripes" |
| Spanish (Spain) | es-ES | "Cuánto dura la película Stripes" |
| Basque | eu-ES | "Zenbat irauten du Stripes filmak" |
| Persian | fa-IR | "طول فیلم را به دست بیاورید Stripes" |
| Galician | gl-ES | "Canto dura a película Stripes" |
| Polish | pl-PL | "Pobierz długość filmu Stripes" |
| Russian | ru-RU | "Длина фильма Stripes" |
| Swedish | sv-SE | "Vilken är tiden för videon Stripes" |

The `nl-NL` and `pt-PT` locales have no `.blacklist` files.
In these two languages, a word of a different question can become part of the title ([#171](https://github.com/OpenVoiceOS/ovos-skill-moviemaster/issues/171)).

## Limits

| You meet this | What to do | Issue |
| --- | --- | --- |
| A question with no film title can end in an error. | Say the title in the question. | [#153](https://github.com/OpenVoiceOS/ovos-skill-moviemaster/issues/153) |
| A short title in lower case, such as "up", can match no film. | A lower `match_confidence` accepts more titles, and also more wrong titles. | [#156](https://github.com/OpenVoiceOS/ovos-skill-moviemaster/issues/156) |
| The popular and top rated lists can use the language of an earlier request. | First ask about a film or a genre in your language. The lists then use that language. | [#157](https://github.com/OpenVoiceOS/ovos-skill-moviemaster/issues/157) |
| An unknown running time is spoken as 0 minutes. | No workaround. | [#158](https://github.com/OpenVoiceOS/ovos-skill-moviemaster/issues/158) |
| A list with one entry gives a broken sentence. | Keep `search_depth` at 2 or more. | [#159](https://github.com/OpenVoiceOS/ovos-skill-moviemaster/issues/159) |
| A genre word such as "sci-fi" finds nothing. | Say the TMDb name, such as "science fiction" for films. | [#160](https://github.com/OpenVoiceOS/ovos-skill-moviemaster/issues/160) |

---

[Home](index.md) · [Next →](settings.md)
