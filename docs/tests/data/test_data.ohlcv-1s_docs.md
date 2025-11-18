# test_data.ohlcv-1s.dbn - Binary Test Data Documentation

## File Metadata

- **File Path**: `tests/data/test_data.ohlcv-1s.dbn`
- **File Type**: Binary test data file
- **Format**: DBN (Databento Binary Encoding)
- **Size**: 318 bytes (0.31 KB)
- **Purpose**: Test data for unit and integration testing
- **Schema**: OHLCV-1s (1-second bars)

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
No compression applied (raw DBN format).

## Schema: OHLCV-1s (1-second bars)

One-second OHLCV bars contain:
- **Open**: First trade price in interval
- **High**: Highest trade price
- **Low**: Lowest trade price
- **Close**: Last trade price
- **Volume**: Total volume traded

## Usage in Tests

This file is used in automated tests to verify:
1. **Decoding accuracy**: Correct parsing of binary format
2. **Schema handling**: Proper interpretation of OHLCV-1s (1-second bars) records
3. **Performance**: Benchmark decoding throughput
4. **Edge cases**: Handling of various market conditions

### Example Test Usage

```rust
#[test]
fn test_decode_test_data_ohlcv_1s() {
    let path = "tests/data/test_data.ohlcv-1s.dbn";
    let decoder = DbnDecoder::from_file(path).unwrap();

    for record in decoder {
        // Process record
        assert!(record.is_ok());
    }
}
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
sha256sum tests/data/test_data.ohlcv-1s.dbn
```

## File Statistics

- **Location**: `tests/data/test_data.ohlcv-1s.dbn`
- **Size**: 318 bytes
- **Format**: DBN (Databento Binary Encoding)
- **Schema**: OHLCV-1s (1-second bars)
- **Compressed**: No

## Additional Resources

- **DBN Specification**: https://databento.com/docs/standards-and-conventions/databento-binary-encoding
- **Zstandard**: https://facebook.github.io/zstd/
- **Testing Guide**: See project testing documentation
