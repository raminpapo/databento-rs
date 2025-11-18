# lint.sh - Comprehensive Documentation

## File Metadata

- **File Path**: `scripts/lint.sh`
- **File Type**: Shell script
- **Size**: 9 lines
- **Purpose**: Build/development script

## Original Source

```bash
#! /usr/bin/env bash
set -e

cargo --version
cargo clippy --all-features -- --deny warnings
# `cargo doc` does not have a `--deny warnings` flag like clippy, workaround from:
# https://github.com/rust-lang/cargo/issues/8424#issuecomment-1070988443
RUSTDOCFLAGS='--deny warnings' cargo doc --all-features

```

## High-Level Overview

This file is a Shell script containing approximately 34 words of content. It serves as Build/development script in the databento-rs project.

## Detailed Analysis

This .sh file contains structured data or configuration.

## Key Components

- **RUSTDOCFLAGS**

## Related Files

- See repository index for complete file listing

## Usage and Examples

Execute this script with:
```sh
./scripts/lint.sh
```
