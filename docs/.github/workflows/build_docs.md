# build.yaml - Comprehensive Documentation

## File Metadata

- **File Path**: `.github/workflows/build.yaml`
- **File Type**: YAML configuration
- **Size**: 42 lines
- **Purpose**: Project file

## Original Source

```yaml
name: build
on:
  pull_request:
  push:

jobs:
  build:
    strategy:
      fail-fast: false
      matrix:
        os: [macos-latest, ubuntu-latest, windows-latest]
    name: build (${{ matrix.os }})
    runs-on: ${{ matrix.os }}

    steps:
      - name: Checkout repository
        uses: actions/checkout@v4
      - name: Set up Rust
        run: rustup toolchain add --profile minimal stable --component clippy,rustfmt
      # Cargo setup
      - name: Set up Cargo cache
        uses: actions/cache@v4
        with:
          path: |
            ~/.cargo/registry
            ~/.cargo/git
            target
          key: ${{ runner.os }}-cargo-${{ hashFiles('Cargo.lock') }}

      - name: Format
        run: scripts/format.sh
        shell: bash
      - name: Build
        run: scripts/build.sh
        shell: bash
      - name: Lint
        run: scripts/lint.sh
        shell: bash
      - name: Test
        run: scripts/test.sh
        shell: bash

```

## High-Level Overview

This file is a YAML configuration containing approximately 96 words of content. It serves as Project file in the databento-rs project.

## Detailed Analysis

This .yaml file contains structured data or configuration.

## Key Components

- **jobs**
- **name**
- **on**

## Related Files

- See repository index for complete file listing

## Usage and Examples

See related files and documentation for usage patterns.
