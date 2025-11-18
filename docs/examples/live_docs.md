# live.rs - Comprehensive Documentation

## File Metadata

- **File Path**: `examples/live.rs`
- **File Type**: Rust source code
- **Size**: 44 lines
- **Purpose**: Example program

## Original Source

```rust
//! The example from README.md. Having it here ensures it compiles.
use std::error::Error;

use databento::{
    dbn::{Dataset, PitSymbolMap, SType, Schema, TradeMsg},
    live::Subscription,
    LiveClient,
};

#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    tracing_subscriber::FmtSubscriber::builder()
        .with_test_writer()
        .init();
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

## High-Level Overview

This file is a Rust source code containing approximately 92 words of content. It serves as Example program in the databento-rs project.

## Detailed Analysis

- Contains a `main` function (entry point)
- Uses async/await patterns

## Key Components

- **Error**
- **main**

## Related Files

- Related to main library in `src/`
- See repository index for complete file listing

## Usage and Examples

Run this example with:
```sh
cargo run --example live
```
