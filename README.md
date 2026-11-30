# MUR — MacroMag User Repository

[![DOI](https://zenodo.org/badge/1421486557.svg)](https://doi.org/10.5281/zenodo.24201693)

[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/16688/badge)](https://www.bestpractices.dev/projects/16688)
[![Language: Rust & C](https://img.shields.io/badge/Language-Rust%20%26%20C-dea584.svg)](#)
[![Zero Telemetry](https://img.shields.io/badge/Telemetry-Zero-brightgreen.svg)](#)
[![Build MacroMag ISO](https://github.com/MacroMag-os/MacroMag-32/actions/workflows/release.yml/badge.svg)](https://github.com/MacroMag-os/MacroMag-32/actions/workflows/release.yml)
[![GitHub Stars](https://img.shields.io/github/stars/MacroMag-os/MacroMag-32?style=social)](https://github.com/MacroMag-os/MacroMag-32/stargazers)
[![GitHub Forks](https://img.shields.io/github/forks/MacroMag-os/MacroMag-32?style=social)](https://github.com/MacroMag-os/MacroMag-32/network/members)
[![GitHub Issues](https://img.shields.io/github/issues/MacroMag-os/MacroMag-32)](https://github.com/MacroMag-os/MacroMag-32/issues)
[![Last Commit](https://img.shields.io/github/last-commit/MacroMag-os/MacroMag-32)](https://github.com/MacroMag-os/MacroMag-32/commits/main)
[![Open Collective](https://img.shields.io/opencollective/all/macromag?label=Open%20Collective)](https://opencollective.com/macromag)

**MUR (MacroMag User Repository)** is the official, community-driven package ecosystem for **MacroMag OS**. Inspired by the Arch User Repository (AUR), MUR replaces fragile Bash build scripts with clean, declarative package manifests (`mur.pkg`) designed for deterministic, zero-telemetry execution on `x86_64` and `arm64` architectures.

# Architectures

## 🖥 x86-64 (PC) 
## 📱 arm64 (Mobile) 

# MUR Package Repository

Official package index and manifest repository for the `mur` package manager in MacroMag OS.

## Repository Structure

Each package is defined by a `mur.pkg` manifest file located inside the `packages/` directory:

```text
packages/
  <package-name>/
    mur.pkg
```

For packages supporting multiple architectures (`x86_64` and `arm64`), use architecture suffixes or separate directories (for example, `packages/<package-name>/mur.pkg` and `packages/<package-name>-arm64/mur.pkg`, or `mur.x86_64.pkg` and `mur.arm64.pkg` depending on the index generator configuration).

## Manifest Format (`mur.pkg`)

A `mur.pkg` file uses simple `key=value` pairs without quotes.

### Direct Binary Example

Use `url` when the upstream release provides a standalone, statically linked binary (musl or static ELF):

```ini
name=jq
version=1.8.2
arch=x86_64
license=MIT
description=Lightweight and flexible command-line JSON processor
url=https://github.com/jqlang/jq/releases/latest/download/jq-linux-amd64
bin=jq
sha256=optional_sha256_checksum
```

### Archive Example (`.tar.gz`, `.tgz`, `.apk`)

Use `source_archive` when the binary is packaged inside a gzipped tar archive or an Alpine `.apk` package. The `mur` client automatically extracts the archive and installs the binary matching the `bin` field into `/usr/bin/`:

```ini
name=fastfetch
version=2.31.0
arch=x86_64
license=MIT
description=Maintained, feature-rich and performance oriented system information tool
source_archive=https://dl-cdn.alpinelinux.org/alpine/v3.21/community/x86_64/fastfetch-2.31.0-r0.apk
bin=fastfetch
```

## Manifest Fields

- `name`: Package identifier used with `mur install <name>`.
- `version`: Upstream package version string.
- `arch`: Target CPU architecture (`x86_64` or `arm64`).
- `license`: SPDX license identifier (e.g., `MIT`, `GPL-2.0`, `0BSD`, `Apache-2.0`).
- `description`: Short one-line summary shown in `mur list` and `mur info`.
- `url`: Direct download URL for a standalone binary.
- `source_archive`: Download URL for a `.tar.gz`, `.tgz`, or `.apk` archive containing the binary.
- `bin`: Name of the executable file to install into `/usr/bin/`.
- `sha256` *(optional)*: Expected SHA-256 checksum of the downloaded file.

## Binary Compatibility Requirements

MacroMag OS uses the `musl` C standard library and does not include `glibc` by default.

- Submit only statically linked binaries or binaries dynamically linked against `musl` (such as Alpine Linux `.apk` packages or `*-unknown-linux-musl` releases).
- Standard `glibc` binaries (`*-unknown-linux-gnu`) will fail to execute with a shell syntax or missing interpreter error.
- Verify the binary type before submitting using `file <binary>` or `ldd <binary>`.

## How to Submit a New Package

1. Fork the `MacroMag-os/mur` repository.
2. Create a new directory under `packages/<package-name>/`.
3. Add a valid `mur.pkg` manifest file inside that directory.
4. Test the manifest locally or verify that the download URL returns HTTP 200 and points to a valid `musl`/static binary or archive.
5. Commit your changes and open a Pull Request against the `main` branch.

Once merged, the repository workflow regenerates `index.json`. Users can fetch the updated catalog on MacroMag OS by running:

```sh
mur sync
mur install <package-name>
```


### Step 3: Update the Repository Index & Submit
1. Run `rust collect.rs` (or let the GitHub Actions workflow run automatically on push) to regenerate `index.json`.
2. Open a Pull Request to `MacroMag-os/mur`.
3. Once merged, any MacroMag OS user can run `mur sync` followed by `mur install <package-name>`.
