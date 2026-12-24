# ovos-skill-moviemaster

An OpenVoiceOS skill that answers questions about films and TV shows with data from TMDb.

## Map

| Path | Holds |
| --- | --- |
| `__init__.py` | The `MovieMaster` skill: settings, TMDb calls and the 10 intent handlers |
| `locale/<lang>/vocab/` | `.intent`, `.blacklist` and `genre.entity` files |
| `locale/<lang>/dialog/` | The spoken answers |
| `locale/<lang>/skill.json` | Store metadata |
| `pyproject.toml` | Package name, dependencies, the `ovos.plugin.skill` entry point |
| `version.py` | The version. The release workflow writes it, so do not edit it |
| `test/unittests/` | Tests without a running OpenVoiceOS |
| `test/end2end/` | ovoscope tests and the golden utterances |
| `docs/` | User documentation and `check_examples.py` |

## Test and lint

The commands that CI runs, with the workflow file in `.github/workflows/` that runs each one.

```bash
uv venv
uv pip install --python .venv/bin/python --prerelease=allow -e '.[test]'
.venv/bin/pytest test/unittests             # build-tests.yml; coverage.yml adds --cov
XDG_CONFIG_HOME=$(mktemp -d) .venv/bin/python -m pytest test/end2end/    # ovoscope.yml
ruff check .                                # lint.yml (ruff findings do not fail the job, actionlint findings do)
python3 docs/check_examples.py              # the tables in README.md and docs/ (no workflow runs it)
```

Set `XDG_CONFIG_HOME` to an empty folder for the end2end tests.
`test_effect_assertions.py` writes `match_confidence` 0.0 to the settings file of the skill ([#165](https://github.com/OpenVoiceOS/ovos-skill-moviemaster/issues/165)).

The workflows install the system packages `swig` and `libfann-dev` before the tests.

## Rules that tests and workflows enforce

- `__init__.py` holds no 32-character hex string, and so no built-in API key (`test_api_key.py`).
- Without a key, the helpers and the popular and top handlers make no TMDb call (`test_api_key.py`).
- Each directory in `locale/` has a `lang-REGION` name (`test_locale.py`).
- Each intent handler has an en-US `.intent` file that expands (`test_locale.py`). A new handler goes in the `HANDLER_INTENTS` set of that test.
- Each locale with `.intent` files has a `golden_utterances_<lang>.jsonl` file (`test_golden_utterances_multilang.py`).
- The golden rows route to their intents. `pyproject.toml` sets the minimum routing rate with `ovoscope_min_routing_rate`.
- Negative rows reach no intent of the skill.
- A word of `movie_runtime.blacklist` stops the `movie_runtime` intent (`test_blacklist_suppression.py`).
- A genre with a film noun goes to films, and a bare genre goes to TV shows (`test_genre_phrasing_ownership.py`).
- The `en-US` locale must exist (`skill-check.yml`).
