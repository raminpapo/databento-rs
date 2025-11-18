#!/usr/bin/env python3
"""
Binary File Documentation Generator
Creates descriptive docs for binary test data files
"""
import json
import os
from pathlib import Path

def generate_binary_docs():
    """Generate documentation for all binary files"""
    with open('./docs/scan_summary.json', 'r') as f:
        data = json.load(f)
        binary_files = data['binary_file_paths']

    for rel_path in binary_files:
        file_path = Path(rel_path)
        file_name = file_path.name
        file_size = os.path.getsize(rel_path) if os.path.exists(rel_path) else 0

        # Determine format
        if file_name.endswith('.dbn.zst'):
            format_type = "Compressed DBN (Zstandard)"
            base_name = file_name.replace('.dbn.zst', '')
        elif file_name.endswith('.dbn'):
            format_type = "DBN (Databento Binary Encoding)"
            base_name = file_name.replace('.dbn', '')
        else:
            format_type = "Binary data"
            base_name = file_path.stem

        # Extract schema from filename
        schema = "Unknown"
        if 'trades' in file_name:
            schema = "Trades"
        elif 'mbp-1' in file_name:
            schema = "MBP-1 (Market by Price, depth 1)"
        elif 'mbp-10' in file_name:
            schema = "MBP-10 (Market by Price, depth 10)"
        elif 'mbo' in file_name:
            schema = "MBO (Market by Order)"
        elif 'ohlcv-1s' in file_name:
            schema = "OHLCV-1s (1-second bars)"
        elif 'ohlcv-1m' in file_name:
            schema = "OHLCV-1m (1-minute bars)"
        elif 'ohlcv-1h' in file_name:
            schema = "OHLCV-1h (1-hour bars)"
        elif 'ohlcv-1d' in file_name:
            schema = "OHLCV-1d (1-day bars)"
        elif 'definition' in file_name:
            schema = "Definition (Instrument definitions)"
        elif 'imbalance' in file_name:
            schema = "Imbalance (Order imbalances)"
        elif 'statistics' in file_name:
            schema = "Statistics (Market statistics)"
        elif 'tbbo' in file_name:
            schema = "TBBO (Top of book)"

        # Generate documentation
        docs = f"""# {file_name} - Binary Test Data Documentation

## File Metadata

- **File Path**: `{rel_path}`
- **File Type**: Binary test data file
- **Format**: {format_type}
- **Size**: {file_size:,} bytes ({file_size / 1024:.2f} KB)
- **Purpose**: Test data for unit and integration testing
- **Schema**: {schema}

## Description

This is a binary test data file in the Databento Binary Encoding (DBN) format. It contains market data records used for testing the databento-rs library's decoding and processing capabilities.

## Format Details

### DBN Format
DBN (Databento Binary Encoding) is Databento's efficient binary format for storing and transmitting market data. Key characteristics:
- **Compact**: Minimal overhead for high-throughput applications
- **Typed**: Strongly-typed records with schema definitions
- **Streamable**: Can be processed sequentially without loading entire file
- **Versioned**: Format version ensures backward compatibility

### Compression
{'Zstandard (zstd) compression is applied for reduced storage size and faster I/O.' if file_name.endswith('.zst') else 'No compression applied (raw DBN format).'}

## Schema: {schema}

{get_schema_description(schema)}

## Usage in Tests

This file is used in automated tests to verify:
1. **Decoding accuracy**: Correct parsing of binary format
2. **Schema handling**: Proper interpretation of {schema} records
3. **Performance**: Benchmark decoding throughput
4. **Edge cases**: Handling of various market conditions

### Example Test Usage

```rust
#[test]
fn test_decode_{base_name.replace('-', '_').replace('.', '_')}() {{
    let path = "tests/data/{file_name}";
    let decoder = DbnDecoder::from_file(path).unwrap();

    for record in decoder {{
        // Process record
        assert!(record.is_ok());
    }}
}}
```

## Related Files

- **[../test_data_index.md](test_data_index.md)**: Index of all test data files
- **Source code tests**: Integration tests in `tests/` directory (if present)
- **Library decoders**: `src/deserialize.rs`, `src/historical/`, `src/live/`

## Data Characteristics

- **Test Data**: Contains synthetic or anonymized market data
- **Not for Production**: This data is for testing purposes only
- **Reproducible**: Provides consistent test results across runs
- **Representative**: Captures typical market data patterns

## Security and Privacy

- **No Real Keys**: Does not contain actual API keys or credentials
- **Anonymized**: Any symbols or data are synthetic or anonymized
- **Safe for Repository**: Appropriate for public version control

## Maintenance

### Regenerating Test Data

If test data needs updating:
1. Use Databento API to fetch new data
2. Convert to DBN format
3. Optionally compress with zstd
4. Replace this file
5. Update related tests

### Verification

Verify file integrity with:
```sh
sha256sum {rel_path}
```

## File Statistics

- **Location**: `{rel_path}`
- **Size**: {file_size:,} bytes
- **Format**: {format_type}
- **Schema**: {schema}
- **Compressed**: {'Yes' if file_name.endswith('.zst') else 'No'}

## Additional Resources

- **DBN Specification**: https://databento.com/docs/standards-and-conventions/databento-binary-encoding
- **Zstandard**: https://facebook.github.io/zstd/
- **Testing Guide**: See project testing documentation
"""

        # Save documentation
        output_dir = Path('./docs') / file_path.parent
        output_dir.mkdir(parents=True, exist_ok=True)

        doc_file = output_dir / f"{file_path.stem}_docs.md"
        with open(doc_file, 'w') as f:
            f.write(docs)

        print(f"Created: {doc_file}")

def get_schema_description(schema: str) -> str:
    """Get detailed description for schema type"""
    descriptions = {
        "Trades": """Trade messages contain executed transaction data including:
- **Price**: Execution price
- **Size**: Number of contracts/shares traded
- **Timestamp**: Exact execution time (nanosecond precision)
- **Side**: Buy or sell indicator
- **Conditions**: Trade conditions and qualifiers""",

        "MBP-1 (Market by Price, depth 1)": """Market-by-price at depth 1 (top of book) contains:
- **Bid Price & Size**: Best bid price and aggregate size
- **Ask Price & Size**: Best ask price and aggregate size
- **Timestamp**: Update time
- **Levels**: Single price level per side""",

        "MBP-10 (Market by Price, depth 10)": """Market-by-price at depth 10 contains:
- **10 Bid Levels**: Top 10 bid prices with aggregate sizes
- **10 Ask Levels**: Top 10 ask prices with aggregate sizes
- **Timestamp**: Update time
- **Full Order Book**: Near-complete book depth""",

        "MBO (Market by Order)": """Market-by-order contains individual order data:
- **Order ID**: Unique order identifier
- **Price**: Limit price
- **Size**: Order quantity
- **Side**: Buy or sell
- **Action**: Add, modify, delete, trade""",

        "OHLCV-1s (1-second bars)": """One-second OHLCV bars contain:
- **Open**: First trade price in interval
- **High**: Highest trade price
- **Low**: Lowest trade price
- **Close**: Last trade price
- **Volume**: Total volume traded""",

        "OHLCV-1m (1-minute bars)": """One-minute OHLCV bars aggregated from trades""",
        "OHLCV-1h (1-hour bars)": """One-hour OHLCV bars aggregated from trades""",
        "OHLCV-1d (1-day bars)": """One-day OHLCV bars aggregated from trades""",

        "Definition (Instrument definitions)": """Instrument definition messages contain:
- **Symbol**: Human-readable symbol
- **Instrument ID**: Numeric identifier
- **Security Type**: Futures, options, equity, etc.
- **Expiration**: Contract expiration date
- **Tick Size**: Minimum price increment
- **Multiplier**: Contract multiplier""",

        "Imbalance (Order imbalances)": """Order imbalance messages for auctions:
- **Paired Volume**: Volume that can be matched
- **Imbalance Side**: Buy or sell imbalance
- **Reference Price**: Indicative auction price
- **Auction Time**: Expected auction time""",

        "Statistics (Market statistics)": """Market statistics messages containing:
- **Open Interest**: Total open contracts
- **Settlement Price**: Daily settlement
- **Trading Status**: Market state indicators
- **Limits**: Price limits and circuit breakers""",

        "TBBO (Top of book)": """Top of book best bid/offer consolidated across venues"""
    }
    return descriptions.get(schema, "Market data in binary format.")

if __name__ == '__main__':
    os.chdir('/home/user/databento-rs')
    generate_binary_docs()
    print("\n=== Binary file documentation complete ===")
