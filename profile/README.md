<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/go-fast-docs/.github/main/profile/banner-dark.svg">
  <img alt="go-fast: the truth is out there. go-fast helps you find it." src="https://raw.githubusercontent.com/go-fast-docs/.github/main/profile/banner-light.svg" width="520">
</picture>

Go libraries and a command that read documents of many formats into one model of text and tables, each block traced to its source: a box on a page, a cell range, a byte range. Built for search and retrieval over real document collections, where an answer has to cite its source.

```
brew install AOShei/tap/gofast                                   # the command, on macOS
scoop bucket add aoshei https://github.com/AOShei/scoop-bucket   # the command, on Windows
scoop install aoshei/gofast
pip install go-fast-docs                                         # Python 3.10 or later
npm install go-fast-docs                                         # Node 22 or later
go install github.com/go-fast-docs/go-fast/cmd/gofast@latest     # Go 1.26 or later
```

Binaries for Linux, macOS and Windows, and `.deb` and `.rpm` packages for Linux, are on the [releases page](https://github.com/go-fast-docs/go-fast/releases). Each library is pure Go: the standard library and go-fast modules, nothing else.

| Repository | Reads |
|---|---|
| [go-fast](https://github.com/go-fast-docs/go-fast) | everything below, through one command and one Go package; zip, tar and gzip archives; many files in parallel |
| [go-fast-core](https://github.com/go-fast-docs/go-fast-core) | nothing itself: the document model, its JSON, Markdown and text, and the code the libraries share |
| [go-fast-pdf](https://github.com/go-fast-docs/go-fast-pdf) | PDF; XPS and OpenXPS |
| [go-fast-ooxml](https://github.com/go-fast-docs/go-fast-ooxml) | Word, Excel and PowerPoint 2007 and later; Visio 2013 and later |
| [go-fast-msbin](https://github.com/go-fast-docs/go-fast-msbin) | Word, Excel and PowerPoint 97-2003; Word 6/95 and Excel 5/95 |
| [go-fast-odf](https://github.com/go-fast-docs/go-fast-odf) | OpenDocument text, spreadsheets, presentations and drawings |
| [go-fast-rtf](https://github.com/go-fast-docs/go-fast-rtf) | RTF |
| [go-fast-email](https://github.com/go-fast-docs/go-fast-email) | `.eml`, `.mbox`, Outlook `.msg`, TNEF; calendars and contact lists |
| [go-fast-html](https://github.com/go-fast-docs/go-fast-html) | HTML, Markdown, plain text, EPUB, CSV, Jupyter notebooks, JSON, YAML, subtitles |
| [go-fast-xml](https://github.com/go-fast-docs/go-fast-xml) | XML of any schema, with built-in profiles for legal, publishing, invoicing and other standards |

Apache License 2.0; the [name and logo](https://github.com/go-fast-docs/go-fast/blob/main/TRADEMARKS.md) are not part of it. Made by [Andrew O’Shei](https://andrewoshei.com).
