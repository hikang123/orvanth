# Contributing to ORVANTH

We welcome questions, documentation fixes, test cases and focused code changes. Please use English for issues, pull requests and review discussions. Short, plain sentences are welcome.

## Start here

Read TECHNICAL_OVERVIEW.md and run the six scenarios. A useful first contribution is a counterexample where the model gives a surprising decision.

## Report a problem or propose an idea

[Open an issue](https://github.com/hikang123/orvanth/issues/new) with a short title. Describe a fictional approval, the proposed action, what the host can observe and your expected decision. Explain the assumption being tested. Separate design goals from implemented behavior. Keep credentials, personal details and customer data out of public reports.

## Submit a pull request

1. Fork the repository, clone your fork and create a branch with `git switch -c improve-example`.
2. Make one focused change. Add a regression case for a behavior change and update any affected examples.
3. Run these checks from the repository root. Mention any you could not run and why.

```sh
python3 scenarios.py
python3 scenarios.py --json
```

4. Review your diff, commit the relevant files and push your branch to your fork.
5. [Open a pull request](https://github.com/hikang123/orvanth/compare) against `main`. Explain the problem, the change and how someone else can verify it. Link any related issue.
