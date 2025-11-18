# databento-rs Documentation

**Version**: 0.35.0
**Commit**: d680daf840d05f0a4f0d068143711f7730aa6b0b
**Generated**: 2025-11-18

This directory contains comprehensive, auto-generated documentation for the entire databento-rs repository.

## 📚 Quick Start

- **[📖 Main Index](index.md)** - Start here to navigate all documentation
- **[📕 Comprehensive Book](comprehensive_book.md)** - Complete documentation in book format
- **[🔤 Global Keywords](keywords.md)** - Searchable keyword index
- **[✅ Verification Report](verification_report.md)** - Quality checks and link validation
- **[📋 Manifest](manifest.json)** - Metadata, checksums, and statistics

## 📊 Documentation Statistics

- **Repository Files**: 65 total files
  - 41 text files (source code, configs, docs)
  - 24 binary files (test data)
- **Documentation Files**: 143 generated files
- **Words Generated**: ~43,000 words
- **Valid Links**: 754
- **Folders Documented**: 11

## 🗂️ Structure

### Per-File Documentation

Every source file has two documentation files:

- **`<filename>_docs.md`** - Comprehensive documentation including:
  - File metadata
  - Complete source code
  - High-level overview
  - Detailed analysis
  - Key components
  - Usage examples
  - Related files

- **`<filename>_kw.md`** - Keyword index with:
  - Alphabetically organized keywords
  - Descriptions for each keyword
  - Links back to main documentation

### Per-Folder Documentation

Every folder has three documentation files:

- **`index.md`** - Navigation hub with:
  - File listing
  - Subdirectory links
  - Quick navigation

- **`doc.md`** - Narrative documentation with:
  - Folder purpose
  - Key concepts
  - File organization
  - Context and workflows

- **`sub.md`** - Aggregated keywords from all files in the folder

### Global Documentation

- **`index.md`** - Main entry point linking to all folders
- **`keywords.md`** - Deduplicated keyword index across entire repository
- **`comprehensive_book.md`** - Single-document book with all major content
- **`verification_report.md`** - Link validation and quality checks
- **`manifest.json`** - Complete metadata with checksums

## 🗺️ Navigation Guide

### By Topic

1. **Getting Started**
   - [Repository README](root/README_docs.md)
   - [Cargo Configuration](root/Cargo_docs.md)
   - [Examples](examples/index.md)

2. **Source Code**
   - [Library Entry Point](src/lib_docs.md)
   - [Historical Client](src/historical/index.md)
   - [Live Client](src/live/index.md)
   - [Reference API](src/reference/index.md)

3. **Development**
   - [Scripts](scripts/index.md)
   - [CI/CD Workflows](.github/workflows/index.md)
   - [Contributing Guidelines](root/CONTRIBUTING_docs.md)

4. **Testing**
   - [Test Data](tests/data/index.md)

### By Folder

- **[root/](root/index.md)** - Project configuration (README, Cargo.toml, LICENSE, etc.)
- **[src/](src/index.md)** - Main library source code
  - **[src/historical/](src/historical/index.md)** - Historical data client
  - **[src/live/](src/live/index.md)** - Live streaming client
  - **[src/reference/](src/reference/index.md)** - Reference data API
- **[examples/](examples/index.md)** - Example programs
- **[scripts/](scripts/index.md)** - Build and development scripts
- **[tests/data/](tests/data/index.md)** - Binary test data files
- **[.github/](.github/index.md)** - GitHub configuration
  - **[.github/workflows/](.github/workflows/index.md)** - CI/CD workflows
  - **[.github/ISSUE_TEMPLATE/](.github/ISSUE_TEMPLATE/index.md)** - Issue templates

## 🔍 Search Strategies

### Finding Specific Information

1. **By Keyword**: Check [keywords.md](keywords.md) for alphabetical index
2. **By File**: Use [index.md](index.md) to navigate to specific files
3. **By Topic**: Browse folder `doc.md` files for narrative context
4. **Full Text**: Search within `comprehensive_book.md` for combined content

### Example Searches

- **"How do I use the historical client?"** → [src/historical/doc.md](src/historical/doc.md)
- **"What's in the lib.rs file?"** → [src/lib_docs.md](src/lib_docs.md)
- **"How are errors handled?"** → [src/error_docs.md](src/error_docs.md) or search keywords.md for "Error"
- **"What examples are available?"** → [examples/index.md](examples/index.md)

## 🔧 How This Was Generated

This documentation was created using the **Repository Book Generator**, an automated tool that:

1. **Scanned** all files and classified them (text vs binary)
2. **Generated** comprehensive documentation for each text file
3. **Extracted** keywords and created searchable indexes
4. **Created** folder-level context and navigation
5. **Built** global indexes and the comprehensive book
6. **Verified** all internal links and computed checksums

### Regeneration

To regenerate or update this documentation:

```bash
# Run the book generator (requires Python 3)
python3 .repo_book_generator.py

# Or run individual generators
python3 .doc_generator.py           # Per-file docs
python3 .binary_doc_generator.py    # Binary file docs
python3 .folder_doc_generator.py    # Folder docs
python3 .global_docs_generator.py   # Global indexes
python3 .verification_generator.py  # Verification & manifest
```

### Resumability

The generation process is designed to be resumable:
- File maps and progress logs are saved in JSON format
- Individual generators can be re-run independently
- Checksums in manifest.json allow verification of changes

## ✅ Quality Assurance

### Verification Checks

All documentation has been verified for:
- ✅ **Link validity**: Internal links point to existing files
- ✅ **Completeness**: All source files documented
- ✅ **Integrity**: SHA256 checksums computed for all files
- ✅ **Structure**: Consistent formatting and organization

See [verification_report.md](verification_report.md) for detailed results.

### Known Limitations

- External links (http/https) are not validated
- Anchor links within documents are not fully validated
- Binary files have descriptive docs but content is not analyzed
- Some automatically generated docs are more concise than manual ones

## 📝 Documentation Conventions

### File Naming

- `<filename>_docs.md` - Main documentation
- `<filename>_kw.md` - Keyword index
- `index.md` - Folder file listing
- `doc.md` - Folder narrative documentation
- `sub.md` - Folder keyword aggregation

### Link Format

All internal links use relative paths:
```markdown
[Link Text](relative/path/to/file.md)
[Anchor Link](file.md#section-name)
```

### Code Blocks

Source code is presented in fenced code blocks with language hints:
````markdown
```rust
// Rust code example
fn main() { }
```
````

## 🚀 Use Cases

### For Developers

- **Onboarding**: Read comprehensive_book.md for complete overview
- **API Reference**: Navigate src/ folders for detailed API docs
- **Examples**: Check examples/ for usage patterns
- **Testing**: Review tests/data/ for test data structure

### For Contributors

- **Architecture**: Read src/doc.md files for module organization
- **Conventions**: Check scripts/ and .github/ for development workflow
- **Guidelines**: See root/CONTRIBUTING_docs.md

### For Maintainers

- **Verification**: Review verification_report.md for broken links
- **Checksums**: Use manifest.json to detect changes
- **Coverage**: Ensure all new files are documented

## 📞 Support

For questions about the databento-rs library itself:
- **Documentation**: https://databento.com/docs/
- **API Reference**: https://docs.rs/databento
- **GitHub**: https://github.com/databento/databento-rs

For questions about this documentation:
- Check the [verification report](verification_report.md)
- Review the [manifest](manifest.json)
- Regenerate with the tools above

## 📄 License

This documentation mirrors the databento-rs repository, which is licensed under the Apache 2.0 License.
See [root/LICENSE_docs.md](root/LICENSE_docs.md) for details.

---

**Generated by**: Repository Book Generator v1.0.0
**Last Updated**: 2025-11-18
**Documentation Files**: 143
**Total Words**: ~43,000

*For the latest version, regenerate the documentation from the source repository.*
