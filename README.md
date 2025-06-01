# Bisect Agent CI Demo Fixture

A minimal repo used to demo [Bisect Agent](https://github.com/itsdagi/git-bisect-agent)'s
GitHub Action integration: a regression is injected on the `add-perf-tweak`
branch's PR against `main`. Opening that PR (or dispatching the workflow
manually) makes the `Tests` workflow fail, which triggers the Bisect Agent
workflow to bisect the range, verify the culprit, and post a PR comment
explaining the root cause -- including a causal chain of failure, a
confidence level, and the full trajectory log.

See [git-bisect-agent](https://github.com/itsdagi/git-bisect-agent)'s
REPRODUCE.md for exact reproduction steps.
