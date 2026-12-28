from pathlib import Path

import pytest

from ovos_skill_moviemaster import spoken_release

LOCALE = Path(__file__).parents[2] / "locale"

# 31 March 1999 was a Wednesday. The names of the weekday and the month are those of CLDR 47, and the numbers those of
# its RBNF rules.
DATES = {
    "ca-ES": "dimecres, trenta-u de març de mil nou-cents noranta-nou",
    "da-DK": "onsdag den enogtredivte marts nitten hundrede og nioghalvfems",
    "de-DE": "Mittwoch, einunddreißigster März neunzehnhundertneunundneunzig",
    "en-US": "Wednesday, March thirty-first nineteen ninety-nine",
    "es-CO": "miércoles, treinta y uno de marzo de mil novecientos noventa y nueve",
    "es-ES": "miércoles, treinta y uno de marzo de mil novecientos noventa y nueve",
    "eu-ES": "mila bederatziehun eta laurogeita hemeretziko martxoaren hogeita hamaika asteazkena",
    "fa-IR": "چهارشنبه سی و یکم مارس هزار و نهصد و نود و نه",
    "fr-FR": "mercredi trente et un mars mille neuf cent quatre-vingt-dix-neuf",
    "gl-ES": "mércores, trinta e un de marzo de mil novecentos noventa e nove",
    "it-IT": "mercoledì, trentuno marzo millenovecentonovantanove",
    "nl-NL": "woensdag, eenendertig maart negentien negenennegentig",
    "pl-PL": "środa, trzydziestego pierwszego marca tysiąc dziewięćset dziewięćdziesiątego dziewiątego roku",
    "pt-BR": "quarta-feira, trinta e um de março de mil novecentos e noventa e nove",
    "pt-PT": "quarta-feira, trinta e um de março de mil novecentos e noventa e nove",
    "ru-RU": "среда, тридцать первое марта тысяча девятьсот девяносто девятого года",
    "sv-SE": "onsdag trettioförsta mars nittonhundranittionio",
}


@pytest.mark.parametrize("lang, words", DATES.items())
def test_the_release_date_is_spoken_in_words(lang, words):
    assert spoken_release("1999-03-31", lang)["year"] == words


# These sentences have no preposition before the date: "was released on Wednesday".
@pytest.mark.parametrize("lang, words", [
    ("pl-PL", "w środę trzydziestego pierwszego marca tysiąc dziewięćset dziewięćdziesiątego dziewiątego roku"),
    ("ru-RU", "в среду, тридцать первого марта тысяча девятьсот девяносто девятого года"),
    ("sv-SE", "onsdagen den trettioförsta mars nittonhundranittionio"),
])
def test_the_date_has_its_own_preposition(lang, words):
    assert spoken_release("1999-03-31", lang)["when"] == words
    assert "{when}" in (LOCALE / lang / "dialog" / "movie_year.dialog").read_text(encoding="utf-8")


@pytest.mark.parametrize("lang", DATES)
def test_each_slot_of_the_dialog_has_a_text(lang):
    dialog = (LOCALE / lang / "dialog" / "movie_year.dialog").read_text(encoding="utf-8")
    assert all("{" + slot + "}" not in dialog for slot in {"year", "when"} - spoken_release("1999-03-31", lang).keys())
