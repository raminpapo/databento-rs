# get_version.sh - Comprehensive Documentation

## File Metadata

- **File Path**: `scripts/get_version.sh`
- **File Type**: Shell script
- **Size**: 6 lines
- **Purpose**: Build/development script

## Original Source

```bash
#! /usr/bin/env bash

SCRIPTS_DIR="$(cd "$(dirname "$0")" || exit; pwd -P)"
PROJECT_ROOT_DIR="$(dirname "${SCRIPTS_DIR}")"
grep -E '^version =' "${PROJECT_ROOT_DIR}/Cargo.toml" | cut -d'"' -f 2

```

## High-Level Overview

This file is a Shell script containing approximately 22 words of content. It serves as Build/development script in the databento-rs project.

## Detailed Analysis

This .sh file contains structured data or configuration.

## Key Components

- **PROJECT_ROOT_DIR**
- **SCRIPTS_DIR**

## Related Files

- See repository index for complete file listing

## Usage and Examples

Execute this script with:
```sh
./scripts/get_version.sh
```
