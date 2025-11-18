# test_data.mbp-10.dbn.zst - Binary Test Data Documentation

## File Metadata

- **File Path**: `tests/data/test_data.mbp-10.dbn.zst`
- **File Type**: Binary test data file
- **Format**: Compressed DBN (Zstandard)
- **Size**: 372 bytes (0.36 KB)
- **Purpose**: Test data for unit and integration testing
- **Schema**: MBP-1 (Market by Price, depth 1)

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
Zstandard (zstd) compression is applied for reduced storage size and faster I/O.

## Schema: MBP-1 (Market by Price, depth 1)

Market-by-price at depth 1 (top of book) contains:
- **Bid Price & Size**: Best bid price and aggregate size
- **Ask Price & Size**: Best ask price and aggregate size
- **Timestamp**: Update time
- **Levels**: Single price level per side

## Usage in Tests

This file is used in automated tests to verify:
1. **Decoding accuracy**: Correct parsing of binary format
2. **Schema handling**: Proper interpretation of MBP-1 (Market by Price, depth 1) records
3. **Performance**: Benchmark decoding throughput
4. **Edge cases**: Handling of various market conditions

### Example Test Usage

```rust
#[test]
fn test_decode_test_data_mbp_10() {
    let path = "tests/data/test_data.mbp-10.dbn.zst";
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
sha256sum tests/data/test_data.mbp-10.dbn.zst
```

## File Statistics

- **Location**: `tests/data/test_data.mbp-10.dbn.zst`
- **Size**: 372 bytes
- **Format**: Compressed DBN (Zstandard)
- **Schema**: MBP-1 (Market by Price, depth 1)
- **Compressed**: Yes

## Additional Resources

- **DBN Specification**: https://databento.com/docs/standards-and-conventions/databento-binary-encoding
- **Zstandard**: https://facebook.github.io/zstd/
- **Testing Guide**: See project testing documentation
