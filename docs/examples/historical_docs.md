# historical.rs - Comprehensive Documentation

## File Metadata

- **File Path**: `examples/historical.rs`
- **File Type**: Rust source code
- **Size**: 41 lines
- **Purpose**: Example program

## Original Source

```rust
//! The example from README.md. Having it here ensures it compiles.
use std::error::Error;

use databento::{
    dbn::{decode::DbnMetadata, Dataset, SType, Schema, TradeMsg},
    historical::timeseries::GetRangeParams,
    HistoricalClient,
};
use time::macros::{date, datetime};

#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    tracing_subscriber::FmtSubscriber::builder()
        .with_test_writer()
        .init();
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

## High-Level Overview

This file is a Rust source code containing approximately 94 words of content. It serves as Example program in the databento-rs project.

## Detailed Analysis

- Contains a `main` function (entry point)
- Uses async/await patterns

## Key Components

- **Error**
- **macros**
- **main**

## Related Files

- Related to main library in `src/`
- See repository index for complete file listing

## Usage and Examples

Run this example with:
```sh
cargo run --example historical
```
