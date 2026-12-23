#!/usr/bin/env python3
"""Turn each skills/*/evals/evals.json into cases for `claude plugin eval`. Standard library only.

Run from the repo root:
    python scripts/make_eval_cases.py tmp/plugin-evals
    claude plugin eval . --eval-dir tmp/plugin-evals --runs 1 --no-publish

Each case gets a prompt file and one grader per assertion.
"""
import glob
import json
import os
import shutil
import sys

out = sys.argv[1] if len(sys.argv) > 1 else "tmp/plugin-evals"
shutil.rmtree(out, ignore_errors=True)
count = 0
for path in sorted(glob.glob("skills/*/evals/evals.json")):
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    for case in data["evals"]:
        folder = os.path.join(out, "%s-%s" % (data["skill_name"], case["id"]))
        os.makedirs(os.path.join(folder, "graders"))
        with open(os.path.join(folder, "prompt.md"), "w", encoding="utf-8") as fh:
            fh.write("---\nmax_turns: 8\nallowed_tools: [Read, Glob, Grep, Skill, Bash]\n---\n\n" + case["prompt"] + "\n")
        for number, assertion in enumerate(case["assertions"], 1):
            with open(os.path.join(folder, "graders", "a%d.md" % number), "w", encoding="utf-8") as fh:
                fh.write("---\ntype: llm\nweight: 1\n---\n\nPass only if the final response clearly does this: " + assertion + "\n")
        count += 1
print("cases", count)
