# Contributing to go-fast

## Issues

A bug report helps most when it says:

- the version (`gofast -version`, or the module's version in `go.mod`),
- the format of the file and how it was read (the command and its flags, or the options),
- what came out, and what you expected.

Attach the file only if it is yours to share and holds nothing private; a small file made to show the problem is better still. A security problem goes through the [security policy](SECURITY.md), not an issue.

## Pull requests

Pull requests are welcome. For anything more than a small fix, open an issue first, so that we can agree on the approach.

The conventions every library follows are in [go-fast-core's README](https://github.com/go-fast-docs/go-fast-core#readme), which is the authority. In short:

- **Pure Go:** the standard library and go-fast modules, nothing else.
- **Report what the file says.** Every block is traced to its source; a warning states a fact about the extraction (damage, a limit, something not supported), never a judgement.
- **Tests:** `go test ./...` passes, with a test for the change; `gofmt`, `go vet` and `staticcheck` are clean.
- **CHANGELOG.md:** a line for anything that changes for someone using the library or the command.

## Licence and sign-off

By contributing, you agree that your contributions are licensed under the Apache License 2.0.

All commits must be signed off under the [Developer Certificate of Origin](https://developercertificate.org/), using `git commit -s`. If your contribution includes third-party code or data, state its source and licence in the pull request.
