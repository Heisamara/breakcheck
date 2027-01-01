# Contributing to BreakCheck

1. Check open issues and comment with your plan.
2. Fork the repository, clone your fork and create a branch with `git switch -c add-case`.
3. Copy the baseline entry in cases.json. Change one field and give the case a unique name. Use synthetic data only.
4. Set error to null for an accepted response or the exact decoder error for a rejected response. Run `python3 -m unittest -v`.
5. Open a pull request against main. Link the issue and include the command you ran and the observed result.

For new adapters, describe the runtime and decoder settings, reuse the shared inputs and document differences in behavior. Discuss new dependencies first.

Keep reviews respectful and focused on reproducible behavior. @Heisamara reviews changes, decides what merges and manages releases.
