#!/usr/bin/env python3
"""Compare the tables in README.md and docs/ with the source files. Exit 1 on a difference."""
import ast
import json
import re
import sys
import tomllib
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEADERS = "pt-PT pt-BR es-CO fr-FR it-IT de-DE nl-NL da-DK kab hi-IN bn-IN mwr".split()
errors, checked = [], []


def check(ok, message):
    checked.append(message)
    if not ok:
        errors.append(message)


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def tables(path):
    """Each table of a page as (header, rows)."""
    found, block = [], []
    for line in read(path).splitlines() + [""]:
        if line.startswith("|"):
            block.append([cell.strip() for cell in line.strip("|").split("|")])
        elif block:
            found.append((block[0], block[2:]))
            block = []
    return found


def table(path, first, second):
    return next(rows for head, rows in tables(path) if head[:2] == [first, second])


def expansions(line):
    """Every resolution of the (a|b) groups of a dialog line."""
    parts = re.split(r"\(([^()]*)\)", line)
    options = [part.split("|") if i % 2 else [part] for i, part in enumerate(parts)]
    return {"".join(choice) for choice in product(*options)}


def golden(lang):
    path = ROOT / f"test/end2end/golden_utterances_{lang}.jsonl"
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


tree = ast.parse(read("__init__.py"))
methods = {node.name: node for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)}


def literals(name, seen=None):
    """String constants in a method and in the methods of the skill that it calls."""
    seen = set() if seen is None else seen
    seen.add(name)
    found = set()
    for node in ast.walk(methods[name]):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            found.add(node.value)
        if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                and node.func.attr in methods and node.func.attr not in seen
                and isinstance(node.func.value, ast.Name) and node.func.value.id == "self"):
            found |= literals(node.func.attr, seen)
    return found


handlers = {deco.args[0].value: name for name, node in methods.items() for deco in node.decorator_list
            if isinstance(deco, ast.Call) and getattr(deco.func, "id", "") == "intent_handler"}

defaults = {}
for node in ast.walk(methods["initialize"]):
    if isinstance(node, ast.Dict):
        for key, value in zip(node.keys, node.values):
            default = value.args[1].value
            defaults[f"`{key.value}`"] = f'`{json.dumps(default)}`'

for page in ("README.md", "docs/settings.md"):
    documented = {row[0]: row[1] for row in table(page, "Key", "Default")}
    check(documented == defaults, f"{page}: settings {documented} == {defaults}")

intent_rows = table("docs/voice-commands.md", "Intent", "You say")
documented = {row[0].strip("`") for row in intent_rows}
check(documented == set(handlers), f"voice-commands: intents {sorted(documented ^ set(handlers))} differ")

sentences = {row["utterance"]: row["intent_label"] for row in golden("en-US")}
answers = {}
for intent, said, answer, dialog in intent_rows:
    intent, said, answer, dialog = intent.strip("`"), said.strip('"'), answer.strip("`"), dialog.strip("`")
    check(sentences.get(said) == intent, f"golden en-US: '{said}' is {intent}")
    lines = read(f"locale/en-US/dialog/{dialog}").splitlines()
    check(any(answer in expansions(line.strip()) for line in lines), f"{dialog}: has '{answer}'")
    stem = dialog.removesuffix(".dialog")
    check(intent in handlers and stem in literals(handlers[intent]), f"{intent}: speaks {stem}")
    answers[said] = answer

for said, _, answer in table("README.md", "You say", "Result"):
    said, answer = said.strip('"'), answer.strip("`")
    check(answers.get(said) == answer, f"README: '{said}' answers '{answer}' as in voice-commands")

locales = {path.name for path in (ROOT / "locale").iterdir() if path.is_dir()}
rows = table("docs/voice-commands.md", "Language", "Code")
codes = [row[1] for row in rows]
check(codes == LEADERS + sorted(locales - set(LEADERS)), f"voice-commands: language order {codes}")
for _, code, said in rows:
    if code not in locales:
        check(said == "not supported", f"{code}: not supported")
        continue
    runtime = [row["utterance"] for row in golden(code) if row["intent_label"] == "movie_runtime.intent"]
    check(said.strip('"') in runtime, f"golden {code}: {said} is movie_runtime")

for said, code in re.findall(r'"([^"]+)" \((\w\w-\w\w)\)', read("README.md")):
    check(any(row["utterance"] == said for row in golden(code)), f"README: golden {code} has '{said}'")

headline = f"{len(handlers)} intents in {len(locales)} languages"
check(headline in read("docs/index.md"), f"index: {headline}")

skill_id = next(iter(tomllib.loads(read("pyproject.toml"))["project"]["entry-points"]["ovos.plugin.skill"]))
check(f"The skill ID is `{skill_id}`" in read("docs/settings.md"), f"settings: skill ID {skill_id}")
check(f"/skills/{skill_id}/settings.json" in read("docs/settings.md"), f"settings: path holds {skill_id}")

no_key = read("locale/en-US/dialog/no_valid_api.dialog").strip()
check(f"> {no_key}" in read("docs/settings.md"), "settings: quotes no_valid_api.dialog")

for line in checked:
    print(("FAIL " if line in errors else "ok   ") + line)
print(f"compared: {len(checked)}, differences: {len(errors)}")
sys.exit(1 if errors else 0)
