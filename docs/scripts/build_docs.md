# build.sh - Comprehensive Documentation

## File Metadata

- **File Path**: `scripts/build.sh`
- **File Type**: Shell script
- **Size**: 13 lines
- **Purpose**: Build/development script

## Original Source

```bash
#! /usr/bin/env bash
set -e

cargo --version
echo build all
cargo build --all-features
echo build historical
cargo build --no-default-features --features historical
echo build live
cargo build --no-default-features --features live
echo build examples
cargo build --examples

```

## High-Level Overview

This file is a Shell script containing approximately 35 words of content. It serves as Build/development script in the databento-rs project.

## Detailed Analysis

This .sh file contains structured data or configuration.

## Key Components


## Related Files

- See repository index for complete file listing

## Usage and Examples

Execute this script with:
```sh
./scripts/build.sh
```
