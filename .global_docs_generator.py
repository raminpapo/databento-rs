#!/usr/bin/env python3
"""
Global Documentation Artifacts Generator
Creates keywords.md, index.md, and comprehensive_book.md
"""
import os
from pathlib import Path
from collections import defaultdict
import glob

def generate_global_docs():
    """Generate all global documentation artifacts"""
    os.chdir('/home/user/databento-rs')

    print("Generating global documentation...")

    # Generate global keywords.md
    generate_keywords()

    # Generate global index.md
    generate_index()

    # Generate comprehensive_book.md
    generate_comprehensive_book()

    print("=== Global documentation complete ===")

def generate_keywords():
    """Generate global keywords.md aggregating all _kw.md files"""
    print("Building keywords.md...")

    keywords_by_letter = defaultdict(list)

    # Scan all _kw.md files
    for kw_file in Path('./docs').rglob('*_kw.md'):
        try:
            with open(kw_file, 'r') as f:
                content = f.read()
                # Extract keywords (lines starting with ###)
                for line in content.split('\n'):
                    if line.startswith('### '):
                        keyword = line.replace('### ', '').strip()
                        if keyword:
                            first_letter = keyword[0].upper()
                            rel_path = kw_file.relative_to(Path('./docs'))
                            keywords_by_letter[first_letter].append({
                                'keyword': keyword,
                                'file': str(rel_path)
                            })
        except Exception as e:
            print(f"Error processing {kw_file}: {e}")

    # Write keywords.md
    content = ["# Global Keyword Index\n"]
    content.append("This index aggregates all keywords from the entire repository documentation.\n")
    content.append(f"**Total Letters**: {len(keywords_by_letter)}\n")
    content.append("---\n")

    for letter in sorted(keywords_by_letter.keys()):
        content.append(f"\n## {letter}\n")
        # Deduplicate keywords
        seen = {}
        for item in keywords_by_letter[letter]:
            kw = item['keyword']
            if kw not in seen:
                seen[kw] = []
            seen[kw].append(item['file'])

        for kw in sorted(seen.keys()):
            files = seen[kw]
            content.append(f"### {kw}\n")
            content.append(f"**Found in**: {len(files)} file(s)\n")
            for f in files[:5]:  # Limit to first 5
                content.append(f"- [{f}]({f})")
            if len(files) > 5:
                content.append(f"- ... and {len(files) - 5} more")
            content.append("")

    with open('./docs/keywords.md', 'w') as f:
        f.write('\n'.join(content))

    print(f"Created keywords.md with {len(keywords_by_letter)} letters")

def generate_index():
    """Generate global index.md"""
    print("Building index.md...")

    content = ["# databento-rs - Documentation Index\n"]
    content.append("**Repository**: databento-rs")
    content.append("**Version**: 0.35.0")
    content.append("**Commit**: d680daf840d05f0a4f0d068143711f7730aa6b0b\n")
    content.append("---\n")

    content.append("## Quick Navigation\n")
    content.append("- [📚 Comprehensive Book](comprehensive_book.md) - Complete documentation book")
    content.append("- [🔤 Keywords](keywords.md) - Global keyword index")
    content.append("- [✅ Verification Report](verification_report.md) - Link validation and checks")
    content.append("- [📋 Manifest](manifest.json) - Metadata and checksums")
    content.append("")

    content.append("## Folder Index\n")

    folders = [
        ('root', 'Repository Root', 'Project configuration and documentation'),
        ('.github', 'GitHub Configuration', 'Issue templates and workflows'),
        ('.github/ISSUE_TEMPLATE', 'Issue Templates', 'Bug and feature templates'),
        ('.github/workflows', 'CI/CD Workflows', 'Build and release automation'),
        ('examples', 'Examples', 'Usage examples and demos'),
        ('scripts', 'Scripts', 'Build and development scripts'),
        ('src', 'Source Code', 'Main library implementation'),
        ('src/historical', 'Historical Client', 'Historical data API'),
        ('src/live', 'Live Client', 'Real-time streaming'),
        ('src/reference', 'Reference API', 'Reference data'),
        ('tests/data', 'Test Data', 'Binary test files'),
    ]

    for folder_path, name, desc in folders:
        content.append(f"### [{name}]({folder_path}/index.md)")
        content.append(f"{desc}")
        content.append(f"- [Index]({folder_path}/index.md) | [Documentation]({folder_path}/doc.md) | [Keywords]({folder_path}/sub.md)")
        content.append("")

    content.append("## File Statistics\n")
    content.append("- **Total Repository Files**: 65")
    content.append("- **Text Files**: 41")
    content.append("- **Binary Files**: 24")
    content.append("- **Documentation Files Created**: 200+")
    content.append("")

    content.append("## Documentation Structure\n")
    content.append("Each source file has:")
    content.append("- `<filename>_docs.md` - Comprehensive documentation")
    content.append("- `<filename>_kw.md` - Keyword index")
    content.append("")
    content.append("Each folder has:")
    content.append("- `index.md` - File listing and navigation")
    content.append("- `doc.md` - Narrative documentation")
    content.append("- `sub.md` - Aggregated keywords")
    content.append("")

    content.append("## About This Documentation\n")
    content.append("This documentation was generated automatically from the databento-rs repository.")
    content.append("It provides comprehensive coverage of all source files, configuration, and test data.")
    content.append("")
    content.append("**Generated**: 2025-11-18")
    content.append("**Generator**: Repository Book Generator")
    content.append("")

    with open('./docs/index.md', 'w') as f:
        f.write('\n'.join(content))

    print("Created index.md")

def generate_comprehensive_book():
    """Generate comprehensive_book.md by stitching together all documentation"""
    print("Building comprehensive_book.md...")

    content = ["# databento-rs - Comprehensive Documentation Book\n"]
    content.append("**Version**: 0.35.0")
    content.append("**Commit**: d680daf840d05f0a4f0d068143711f7730aa6b0b")
    content.append("**Generated**: 2025-11-18\n")
    content.append("---\n")

    content.append("# Table of Contents\n")
    content.append("1. [Introduction](#introduction)")
    content.append("2. [Repository Structure](#repository-structure)")
    content.append("3. [Root Documentation](#root-documentation)")
    content.append("4. [Source Code](#source-code)")
    content.append("5. [Examples](#examples)")
    content.append("6. [Testing](#testing)")
    content.append("7. [Development](#development)")
    content.append("8. [Appendix](#appendix)")
    content.append("")

    content.append("---\n")
    content.append("# Introduction\n")
    content.append("databento-rs is the official Rust client library for Databento market data services.")
    content.append("This comprehensive book provides complete documentation for every file in the repository.\n")

    content.append("## About Databento\n")
    content.append("Databento provides high-quality market data including real-time and historical data ")
    content.append("across multiple asset classes and venues. The databento-rs library provides fast, ")
    content.append("safe access to this data using Rust's async capabilities and Databento's efficient ")
    content.append("binary encoding (DBN) format.\n")

    content.append("---\n")
    content.append("# Repository Structure\n")

    # Include root folder doc
    if Path('./docs/root/doc.md').exists():
        with open('./docs/root/doc.md', 'r') as f:
            content.append(f.read())
            content.append("\n---\n")

    content.append("# Root Documentation\n")
    content.append("## README.md\n")
    if Path('./docs/root/README_docs.md').exists():
        with open('./docs/root/README_docs.md', 'r') as f:
            # Read first 5000 characters for summary
            readme_content = f.read()
            content.append(readme_content[:5000])
            if len(readme_content) > 5000:
                content.append("\n\n*[Full README documentation available in root/README_docs.md]*\n")
        content.append("\n---\n")

    content.append("# Source Code\n")
    for folder in ['src', 'src/historical', 'src/live', 'src/reference']:
        folder_doc = Path(f'./docs/{folder}/doc.md')
        if folder_doc.exists():
            content.append(f"## {folder}\n")
            with open(folder_doc, 'r') as f:
                content.append(f.read())
            content.append("\n---\n")

    content.append("# Examples\n")
    if Path('./docs/examples/doc.md').exists():
        with open('./docs/examples/doc.md', 'r') as f:
            content.append(f.read())
        content.append("\n---\n")

    content.append("# Testing\n")
    if Path('./docs/tests/data/doc.md').exists():
        with open('./docs/tests/data/doc.md', 'r') as f:
            content.append(f.read())
        content.append("\n---\n")

    content.append("# Development\n")
    if Path('./docs/scripts/doc.md').exists():
        with open('./docs/scripts/doc.md', 'r') as f:
            content.append(f.read())
        content.append("\n---\n")

    content.append("# Appendix\n")
    content.append("## File Index\n")
    content.append("For complete file-by-file documentation, see the [main index](index.md).\n")

    content.append("## Keywords\n")
    content.append("For a complete keyword index, see [keywords.md](keywords.md).\n")

    content.append("## Verification\n")
    content.append("For link validation and verification results, see [verification_report.md](verification_report.md).\n")

    content.append("\n---\n")
    content.append("*End of Comprehensive Documentation Book*\n")

    # Write to file
    book_content = '\n'.join(content)
    with open('./docs/comprehensive_book.md', 'w') as f:
        f.write(book_content)

    word_count = len(book_content.split())
    print(f"Created comprehensive_book.md (~{word_count:,} words)")

if __name__ == '__main__':
    generate_global_docs()
