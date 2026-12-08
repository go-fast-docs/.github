# Security policy

The go-fast libraries and the `gofast` command read documents from anywhere, so a file made to harm the program reading it is what they are built to withstand. Every input is read within `Options.Limits` (go-fast-core's README says how), and nothing in go-fast opens a network connection.

## Reporting a vulnerability

Report it privately, on GitHub: the repository's **Security** tab, then **Report a vulnerability** (for the command, [go-fast-docs/go-fast](https://github.com/go-fast-docs/go-fast/security/advisories/new)). Please do not open a public issue for it.

Say which module and version, what happens, and how to make the file that does it. A short script that writes the file is best; do not send a document with anything private in it.

## What counts

- A file that makes a library or `gofast` panic, hang, or use far more memory or time than its limits allow (`MaxInputBytes`, `MaxDecodedBytes`, `MaxTextBytes`, `MaxParts`, `MaxDepth`).
- A file that makes `gofast` read anything but its inputs, or, with `-dir`, write outside that directory (a member of an archive named `../…`, say).
- A flaw in how releases are built or published: the binaries, the Homebrew cask, the Scoop manifest, the Linux packages, or the PyPI and npm packages.

Text read wrongly or left out, or a limit reached by an ordinary file, is a bug: open an issue.

## Supported versions

Before 1.0, fixes go into a new release of each module concerned, and of `gofast`; earlier versions are not patched.

## What happens next

We aim to answer a report within a week, to work out a fix with you, and to publish an advisory with the release that fixes it, crediting you unless you would rather not.
