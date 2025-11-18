# databento-rs - Comprehensive Documentation Book

**Version**: 0.35.0
**Commit**: d680daf840d05f0a4f0d068143711f7730aa6b0b
**Generated**: 2025-11-18

---

# Table of Contents

1. [Introduction](#introduction)
2. [Repository Structure](#repository-structure)
3. [Root Documentation](#root-documentation)
4. [Source Code](#source-code)
5. [Examples](#examples)
6. [Testing](#testing)
7. [Development](#development)
8. [Appendix](#appendix)

---

# Introduction

databento-rs is the official Rust client library for Databento market data services.
This comprehensive book provides complete documentation for every file in the repository.

## About Databento

Databento provides high-quality market data including real-time and historical data 
across multiple asset classes and venues. The databento-rs library provides fast, 
safe access to this data using Rust's async capabilities and Databento's efficient 
binary encoding (DBN) format.

---

# Repository Structure

# Root - Documentation

## Overview

Repository root containing project configuration and documentation

## Purpose

The root directory contains project-wide configuration files, documentation, and metadata. This includes the package manifest (Cargo.toml), README, license, and contribution guidelines.

## Key Concepts

- **Package Management**: Cargo-based Rust project
- **Documentation**: README-driven development
- **Licensing**: Apache 2.0 open source

## File Organization

### CHANGELOG.md
File: CHANGELOG.md

### CODE_OF_CONDUCT.md
File: CODE_OF_CONDUCT.md

### CONTRIBUTING.md
File: CONTRIBUTING.md

### Cargo.toml
Rust package manifest defining dependencies, features, and metadata.

### LICENSE
File: LICENSE

### README.md
Main project README with installation instructions, usage examples, and links to documentation.

## Related Documentation

- [Index](index.md) - File listing
- [Keywords](sub.md) - Keyword index
- [Repository Index](../../index.md) - Full repository


---

# Root Documentation

## README.md

# README.md - Comprehensive Documentation

## File Metadata

- **File Path**: `README.md`
- **File Type**: Markdown documentation
- **Size**: 135 lines
- **Purpose**: Project documentation

## Original Source

```markdown
# databento-rs

[![build](https://github.com/databento/databento-rs/actions/workflows/build.yaml/badge.svg)](https://github.com/databento/dbn/actions/workflows/build.yaml)
[![Documentation](https://img.shields.io/docsrs/databento)](https://docs.rs/databento/latest/databento/)
[![license](https://img.shields.io/github/license/databento/databento-rs?color=blue)](./LICENSE)
[![Current Crates.io Version](https://img.shields.io/crates/v/databento.svg)](https://crates.io/crates/databento)
[![Slack](https://img.shields.io/badge/join_Slack-community-darkblue.svg?logo=slack)](https://to.dbn.to/slack)

The official Rust client library for [Databento](https://databento.com).
The clients support fast and safe streaming of both real-time and historical market data
through similar interfaces.
The library is built on top of the tokio asynchronous runtime and
[Databento's efficient binary encoding](https://databento.com/docs/standards-and-conventions/databento-binary-encoding).

You can find getting started tutorials, full API method documentation, examples with output on the
[Databento docs site](https://databento.com/docs/?historical=rust&live=rust).

## Installation

To add the crate to an existing project, run the following command:
```sh
cargo add databento
```

### Feature flags

- `historical`: enables the historical client for data older than 24 hours
- `live`: enables the live client for real-time and intraday historical data

By default both features are enabled and the historical client uses OpenSSL for TLS.
To use `rustls`, disable default features for both the databento crate and [reqwest](https://github.com/seanmonstar/reqwest).
```toml
databento = { features = ["historical"], default-features = false }
reqwest = { features = ["rustls-tls"], default-features = false }
```

## Usage

### Historical

Here is a simple program that fetches 10 minutes worth of historical trades for E-mini S&P 500 futures from CME Globex:
```rust no_run
use std::error::Error;

use databento::{
    dbn::{decode::DbnMetadata, Dataset, SType, Schema, TradeMsg},
    historical::timeseries::GetRangeParams,
    HistoricalClient,
};
use time::macros::{date, datetime};

#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let mut client = HistoricalClient::builder().key_from_env()?.build()?;
    let mut decoder = client
        .timeseries()
        .get_range(
            &GetRangeParams::builder()
                .dataset(Dataset::GlbxMdp3)
                .date_time_range((
                    datetime!(2022-06-10 14:30 UTC),
                    datetime!(2022-06-10 14:40 UTC),
                ))
                .symbols("ES.FUT")
                .stype_in(SType::Parent)
                .schema(Schema::Trades)
                .build(),
        )
        .await?;
    let symbol_map = decoder
        .metadata()
        .symbol_map_for_date(date!(2022 - 06 - 10))?;
    while let Some(trade) = decoder.decode_record::<TradeMsg>().await? {
        let symbol = &symbol_map[trade];
        println!("Received trade for {symbol}: {trade:?}");
    }
    Ok(())
}
```

To run this program, set the `DATABENTO_API_KEY` environment variable with an API key and run `cargo bin --example historical`.

### Live

Real-time and intraday replay is provided through the Live clients.
Here is a simple program that fetches the next E-mini S&P 500 futures trade:

```rust no_run
use std::error::Error;

use databento::{
    dbn::{Dataset, PitSymbolMap, SType, Schema, TradeMsg},
    live::Subscription,
    LiveClient,
};

#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let mut client = LiveClient::builder()
        .key_from_env()?
        .dataset(Dataset::GlbxMdp3)
        .build()
        .await?;
    client
        .subscribe(
            Subscription::builder()
                .symbols("ES.FUT")
                .schema(Schema::Trades)
                .stype_in(SType::Parent)
                .build(),
        )
        .await
        .unwrap();
    client.start().await?;

    let mut symbol_map = PitSymbolMap::new();
    // Get the next trade
    while let Some(rec) = client.next_record().await? {
        if let Some(trade) = rec.get::<TradeMsg>() {
            let symbol = &symbol_map[trade];
            println!("Received trade for {symbol}: {trade:?}");
            break;
        }
        symbol_map.on_record(rec)?;
    }
    Ok(())
}
```

To run this program, set the `DATABENTO_API_KEY` environment variable with an API key and run `cargo run --example live`

## License

Distributed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0.html).

```

## High-Level Overview

This file is a Markdown documentation containing approximately 423 words of content. It serves as Project documentati


*[Full README documentation available in root/README_docs.md]*


---

# Source Code

## src

# Source Code - Documentation

## Overview

Main library source code

## Purpose

Contains all Rust source code for the databento library, organized into modules for error handling, historical data, live data, and reference data APIs.

## Key Concepts

- **Modular Design**: Separate modules for historical, live, and reference data
- **Feature Flags**: Optional historical and live features
- **Error Handling**: Centralized error types

## File Organization

### deserialize.rs
Rust source code for deserialize module.

### error.rs
Error type definitions and Result type alias.

### historical.rs
Rust source code for historical module.

### lib.rs
Main library entry point, re-exports clients and core types.

### live.rs
Rust source code for live module.

### reference.rs
Rust source code for reference module.

## Related Documentation

- [Index](index.md) - File listing
- [Keywords](sub.md) - Keyword index
- [Repository Index](../../index.md) - Full repository


---

## src/historical

# Historical Data Client - Documentation

## Overview

Historical market data query and retrieval client

## Purpose

Implements the historical data client for querying market data older than 24 hours. Includes timeseries queries, metadata retrieval, symbology mapping, and batch operations.

## Key Concepts

- **Timeseries Queries**: Date/time range queries
- **Metadata**: Symbol mappings and dataset information
- **Batch Operations**: Bulk data retrieval
- **Symbology**: Symbol resolution and mapping

## File Organization

### batch.rs
Rust source code for batch module.

### client.rs
Rust source code for client module.

### metadata.rs
Rust source code for metadata module.

### symbology.rs
Rust source code for symbology module.

### timeseries.rs
Rust source code for timeseries module.

## Related Documentation

- [Index](index.md) - File listing
- [Keywords](sub.md) - Keyword index
- [Repository Index](../../index.md) - Full repository


---

## src/live

# Live Data Client - Documentation

## Overview

Real-time and intraday market data streaming client

## Purpose

Implements the live data streaming client for real-time and intraday data. Handles WebSocket-like protocol, subscriptions, and message decoding.

## Key Concepts

- **Streaming Protocol**: Custom binary protocol over TCP
- **Subscriptions**: Dynamic subscription management
- **Authentication**: Challenge-response authentication

## File Organization

### client.rs
Rust source code for client module.

### protocol.rs
Rust source code for protocol module.

## Related Documentation

- [Index](index.md) - File listing
- [Keywords](sub.md) - Keyword index
- [Repository Index](../../index.md) - Full repository


---

## src/reference

# Reference Data API - Documentation

## Overview

Reference data client for securities, corporate actions, and adjustments

## Purpose

Implements the reference data client for instrument securities, corporate actions, and price adjustments.

## Key Concepts

- **Securities**: Instrument definitions
- **Corporate Actions**: Dividend, splits, etc.
- **Adjustments**: Price and volume adjustments

## File Organization

### adjustment.rs
Rust source code for adjustment module.

### corporate.rs
Rust source code for corporate module.

### enums.rs
Rust source code for enums module.

### security.rs
Rust source code for security module.

## Related Documentation

- [Index](index.md) - File listing
- [Keywords](sub.md) - Keyword index
- [Repository Index](../../index.md) - Full repository


---

# Examples

# Examples - Documentation

## Overview

Example programs demonstrating library usage

## Purpose

Example programs demonstrating how to use the databento library for common use cases like historical queries and live streaming.

## Key Concepts

- **Runnable Examples**: Standalone programs
- **Best Practices**: Idiomatic usage patterns
- **Common Use Cases**: Historical queries, live streaming

## File Organization

### historical.rs
Rust source code for historical module.

### live.rs
Rust source code for live module.

### live_smoke_test.rs
Rust source code for live_smoke_test module.

### reference.rs
Rust source code for reference module.

### split_symbols.rs
Rust source code for split_symbols module.

## Related Documentation

- [Index](index.md) - File listing
- [Keywords](sub.md) - Keyword index
- [Repository Index](../../index.md) - Full repository


---

# Testing

# Test Data - Documentation

## Overview

Binary test data files in DBN format for testing

## Purpose

Binary test data files in DBN format used for unit and integration testing.

## Key Concepts

- **Binary Format**: DBN encoded test data
- **Schema Coverage**: Multiple schema types
- **Compression**: Zstandard compressed variants

## File Organization

### test_data.definition.dbn
File: test_data.definition.dbn

### test_data.definition.dbn.zst
File: test_data.definition.dbn.zst

### test_data.imbalance.dbn
File: test_data.imbalance.dbn

### test_data.imbalance.dbn.zst
File: test_data.imbalance.dbn.zst

### test_data.mbo.dbn
File: test_data.mbo.dbn

### test_data.mbo.dbn.zst
File: test_data.mbo.dbn.zst

### test_data.mbp-1.dbn
File: test_data.mbp-1.dbn

### test_data.mbp-1.dbn.zst
File: test_data.mbp-1.dbn.zst

### test_data.mbp-10.dbn
File: test_data.mbp-10.dbn

### test_data.mbp-10.dbn.zst
File: test_data.mbp-10.dbn.zst

### test_data.ohlcv-1d.dbn
File: test_data.ohlcv-1d.dbn

### test_data.ohlcv-1d.dbn.zst
File: test_data.ohlcv-1d.dbn.zst

### test_data.ohlcv-1h.dbn
File: test_data.ohlcv-1h.dbn

### test_data.ohlcv-1h.dbn.zst
File: test_data.ohlcv-1h.dbn.zst

### test_data.ohlcv-1m.dbn
File: test_data.ohlcv-1m.dbn

### test_data.ohlcv-1m.dbn.zst
File: test_data.ohlcv-1m.dbn.zst

### test_data.ohlcv-1s.dbn
File: test_data.ohlcv-1s.dbn

### test_data.ohlcv-1s.dbn.zst
File: test_data.ohlcv-1s.dbn.zst

### test_data.statistics.dbn
File: test_data.statistics.dbn

### test_data.statistics.dbn.zst
File: test_data.statistics.dbn.zst

### test_data.tbbo.dbn
File: test_data.tbbo.dbn

### test_data.tbbo.dbn.zst
File: test_data.tbbo.dbn.zst

### test_data.trades.dbn
File: test_data.trades.dbn

### test_data.trades.dbn.zst
File: test_data.trades.dbn.zst

## Related Documentation

- [Index](index.md) - File listing
- [Keywords](sub.md) - Keyword index
- [Repository Index](../../index.md) - Full repository


---

# Development

# Build Scripts - Documentation

## Overview

Development and build automation scripts

## Purpose

Development automation scripts for building, testing, linting, and version management.

## Key Concepts

- **Build Automation**: Consistent build process
- **Code Quality**: Linting and formatting
- **Testing**: Automated test execution

## File Organization

### build.sh
Shell script for build.

### format.sh
Shell script for format.

### get_version.sh
Shell script for get_version.

### lint.sh
Shell script for lint.

### test.sh
Shell script for test.

## Related Documentation

- [Index](index.md) - File listing
- [Keywords](sub.md) - Keyword index
- [Repository Index](../../index.md) - Full repository


---

# Appendix

## File Index

For complete file-by-file documentation, see the [main index](index.md).

## Keywords

For a complete keyword index, see [keywords.md](keywords.md).

## Verification

For link validation and verification results, see [verification_report.md](verification_report.md).


---

*End of Comprehensive Documentation Book*
