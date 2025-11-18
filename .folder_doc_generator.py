#!/usr/bin/env python3
"""
Folder Documentation Generator
Creates index.md, doc.md, and sub.md for all folders
"""
import json
import os
from pathlib import Path
from collections import defaultdict

def generate_folder_docs():
    """Generate documentation for all folders"""
    os.chdir('/home/user/databento-rs')

    # Get folder structure
    folders = {
        'root': {
            'path': '.',
            'name': 'Root',
            'description': 'Repository root containing project configuration and documentation'
        },
        '.github': {
            'path': '.github',
            'name': 'GitHub Configuration',
            'description': 'GitHub-specific files including issue templates and CI/CD workflows'
        },
        '.github/ISSUE_TEMPLATE': {
            'path': '.github/ISSUE_TEMPLATE',
            'name': 'Issue Templates',
            'description': 'Templates for bug reports and feature requests'
        },
        '.github/workflows': {
            'path': '.github/workflows',
            'name': 'GitHub Actions Workflows',
            'description': 'CI/CD pipeline definitions for builds, tests, and releases'
        },
        'examples': {
            'path': 'examples',
            'name': 'Examples',
            'description': 'Example programs demonstrating library usage'
        },
        'scripts': {
            'path': 'scripts',
            'name': 'Build Scripts',
            'description': 'Development and build automation scripts'
        },
        'src': {
            'path': 'src',
            'name': 'Source Code',
            'description': 'Main library source code'
        },
        'src/reference': {
            'path': 'src/reference',
            'name': 'Reference Data API',
            'description': 'Reference data client for securities, corporate actions, and adjustments'
        },
        'src/live': {
            'path': 'src/live',
            'name': 'Live Data Client',
            'description': 'Real-time and intraday market data streaming client'
        },
        'src/historical': {
            'path': 'src/historical',
            'name': 'Historical Data Client',
            'description': 'Historical market data query and retrieval client'
        },
        'tests/data': {
            'path': 'tests/data',
            'name': 'Test Data',
            'description': 'Binary test data files in DBN format for testing'
        }
    }

    for folder_key, folder_info in folders.items():
        folder_path = folder_info['path']
        folder_name = folder_info['name']
        folder_desc = folder_info['description']

        # Determine docs output path
        if folder_path == '.':
            docs_folder = Path('./docs/root')
        else:
            docs_folder = Path('./docs') / folder_path

        docs_folder.mkdir(parents=True, exist_ok=True)

        # List files in this folder
        repo_folder = Path(folder_path)
        if repo_folder.exists():
            files = [f for f in repo_folder.iterdir() if f.is_file()]
            subdirs = [d for d in repo_folder.iterdir() if d.is_dir() and d.name not in {'.git', 'target', 'docs', '__pycache__'}]
        else:
            files = []
            subdirs = []

        # Generate index.md
        index_content = generate_index(folder_name, folder_desc, files, subdirs, folder_path)
        with open(docs_folder / 'index.md', 'w') as f:
            f.write(index_content)
        print(f"Created: {docs_folder}/index.md")

        # Generate doc.md
        doc_content = generate_doc(folder_name, folder_desc, files, folder_path)
        with open(docs_folder / 'doc.md', 'w') as f:
            f.write(doc_content)
        print(f"Created: {docs_folder}/doc.md")

        # Generate sub.md (keyword aggregation)
        sub_content = generate_sub(folder_name, files, docs_folder)
        with open(docs_folder / 'sub.md', 'w') as f:
            f.write(sub_content)
        print(f"Created: {docs_folder}/sub.md")

def generate_index(name: str, desc: str, files: list, subdirs: list, folder_path: str) -> str:
    """Generate index.md for a folder"""
    content = [f"# {name} - Index\n"]
    content.append(f"## Description\n\n{desc}\n")

    if subdirs:
        content.append("## Subdirectories\n")
        for subdir in sorted(subdirs, key=lambda x: x.name):
            subdir_name = subdir.name
            content.append(f"- **[{subdir_name}/](../{folder_path}/{subdir_name}/index.md)** - {get_subdir_desc(subdir_name)}")
        content.append("")

    if files:
        content.append("## Files\n")
        for file in sorted(files, key=lambda x: x.name):
            if file.name.startswith('.'):
                continue
            file_name = file.name
            file_stem = file.stem
            # Determine doc link
            if file_name.endswith(('.md', '.rs', '.toml', '.sh', '.yaml', '.yml', '.py')):
                doc_link = f"{file_stem}_docs.md"
                content.append(f"- **[{file_name}]({doc_link})** - {get_file_desc(file_name)}")
        content.append("")

    content.append("## Navigation\n")
    if folder_path != '.':
        content.append("- [← Back to Repository Index](../../index.md)")
    content.append("- [📖 Documentation Guide](doc.md)")
    content.append("- [🔤 Keywords](sub.md)")
    content.append("")

    return '\n'.join(content)

def generate_doc(name: str, desc: str, files: list, folder_path: str) -> str:
    """Generate doc.md with narrative context"""
    content = [f"# {name} - Documentation\n"]
    content.append(f"## Overview\n\n{desc}\n")

    content.append("## Purpose\n")
    content.append(get_folder_purpose(folder_path))
    content.append("")

    content.append("## Key Concepts\n")
    content.append(get_folder_concepts(folder_path))
    content.append("")

    if files:
        content.append("## File Organization\n")
        for file in sorted(files, key=lambda x: x.name):
            if file.name.startswith('.') or file.name.endswith('.pyc'):
                continue
            content.append(f"### {file.name}")
            content.append(get_file_detailed_desc(file.name, folder_path))
            content.append("")

    content.append("## Related Documentation\n")
    content.append("- [Index](index.md) - File listing")
    content.append("- [Keywords](sub.md) - Keyword index")
    content.append("- [Repository Index](../../index.md) - Full repository")
    content.append("")

    return '\n'.join(content)

def generate_sub(name: str, files: list, docs_folder: Path) -> str:
    """Generate sub.md with aggregated keywords"""
    content = [f"# {name} - Keyword Index\n"]
    content.append("## Aggregated Keywords\n")
    content.append("This index aggregates keywords from all files in this folder.\n")

    # Collect all keywords from _kw.md files
    all_keywords = defaultdict(list)

    for kw_file in docs_folder.glob('*_kw.md'):
        file_base = kw_file.stem.replace('_kw', '')
        try:
            with open(kw_file, 'r') as f:
                lines = f.readlines()
                current_keyword = None
                for line in lines:
                    if line.startswith('### '):
                        current_keyword = line.replace('### ', '').strip()
                        if current_keyword:
                            all_keywords[current_keyword[0].upper()].append({
                                'keyword': current_keyword,
                                'file': file_base
                            })
        except:
            pass

    # Write aggregated keywords
    for letter in sorted(all_keywords.keys()):
        content.append(f"\n## {letter}\n")
        seen = set()
        for item in all_keywords[letter]:
            kw = item['keyword']
            if kw not in seen:
                content.append(f"- **{kw}** (from {item['file']})")
                seen.add(kw)

    if not all_keywords:
        content.append("\n*No keywords extracted from this folder.*\n")

    return '\n'.join(content)

def get_subdir_desc(name: str) -> str:
    """Get description for subdirectory"""
    descs = {
        'ISSUE_TEMPLATE': 'GitHub issue templates',
        'workflows': 'GitHub Actions CI/CD workflows',
        'reference': 'Reference data API implementation',
        'live': 'Live data streaming client',
        'historical': 'Historical data client',
        'data': 'Test data files',
    }
    return descs.get(name, 'Subdirectory')

def get_file_desc(name: str) -> str:
    """Get brief description for file"""
    descs = {
        'README.md': 'Project overview and getting started guide',
        'Cargo.toml': 'Rust package manifest',
        'LICENSE': 'Apache 2.0 license text',
        'CHANGELOG.md': 'Version history and changes',
        'CONTRIBUTING.md': 'Contribution guidelines',
        'CODE_OF_CONDUCT.md': 'Community code of conduct',
        '.gitignore': 'Git ignore patterns',
        'lib.rs': 'Main library entry point',
        'error.rs': 'Error types and handling',
        'deserialize.rs': 'DBN deserialization logic',
        'build.yaml': 'Build and test CI workflow',
        'release.yaml': 'Release automation workflow',
    }
    if name.endswith('.rs'):
        return 'Rust source code'
    elif name.endswith('.sh'):
        return 'Shell script'
    elif name.endswith('.md'):
        return 'Documentation'
    return descs.get(name, 'Project file')

def get_file_detailed_desc(name: str, folder: str) -> str:
    """Get detailed description for file"""
    if folder == '.' and name == 'README.md':
        return "Main project README with installation instructions, usage examples, and links to documentation."
    elif folder == '.' and name == 'Cargo.toml':
        return "Rust package manifest defining dependencies, features, and metadata."
    elif folder == 'src' and name == 'lib.rs':
        return "Main library entry point, re-exports clients and core types."
    elif folder == 'src' and name == 'error.rs':
        return "Error type definitions and Result type alias."
    elif name.endswith('.rs'):
        return f"Rust source code for {name.replace('.rs', '')} module."
    elif name.endswith('.sh'):
        return f"Shell script for {name.replace('.sh', '')}."
    return f"File: {name}"

def get_folder_purpose(path: str) -> str:
    """Get purpose description for folder"""
    purposes = {
        '.': "The root directory contains project-wide configuration files, documentation, and metadata. This includes the package manifest (Cargo.toml), README, license, and contribution guidelines.",
        'src': "Contains all Rust source code for the databento library, organized into modules for error handling, historical data, live data, and reference data APIs.",
        'src/historical': "Implements the historical data client for querying market data older than 24 hours. Includes timeseries queries, metadata retrieval, symbology mapping, and batch operations.",
        'src/live': "Implements the live data streaming client for real-time and intraday data. Handles WebSocket-like protocol, subscriptions, and message decoding.",
        'src/reference': "Implements the reference data client for instrument securities, corporate actions, and price adjustments.",
        'examples': "Example programs demonstrating how to use the databento library for common use cases like historical queries and live streaming.",
        'scripts': "Development automation scripts for building, testing, linting, and version management.",
        '.github': "GitHub-specific configuration including issue templates and CI/CD workflows.",
        '.github/workflows': "GitHub Actions workflow definitions for automated builds, tests, and releases.",
        '.github/ISSUE_TEMPLATE': "Templates for structured bug reports and feature requests.",
        'tests/data': "Binary test data files in DBN format used for unit and integration testing.",
    }
    return purposes.get(path, "Directory for organizing related files.")

def get_folder_concepts(path: str) -> str:
    """Get key concepts for folder"""
    concepts = {
        '.': "- **Package Management**: Cargo-based Rust project\n- **Documentation**: README-driven development\n- **Licensing**: Apache 2.0 open source",
        'src': "- **Modular Design**: Separate modules for historical, live, and reference data\n- **Feature Flags**: Optional historical and live features\n- **Error Handling**: Centralized error types",
        'src/historical': "- **Timeseries Queries**: Date/time range queries\n- **Metadata**: Symbol mappings and dataset information\n- **Batch Operations**: Bulk data retrieval\n- **Symbology**: Symbol resolution and mapping",
        'src/live': "- **Streaming Protocol**: Custom binary protocol over TCP\n- **Subscriptions**: Dynamic subscription management\n- **Authentication**: Challenge-response authentication",
        'src/reference': "- **Securities**: Instrument definitions\n- **Corporate Actions**: Dividend, splits, etc.\n- **Adjustments**: Price and volume adjustments",
        'examples': "- **Runnable Examples**: Standalone programs\n- **Best Practices**: Idiomatic usage patterns\n- **Common Use Cases**: Historical queries, live streaming",
        'scripts': "- **Build Automation**: Consistent build process\n- **Code Quality**: Linting and formatting\n- **Testing**: Automated test execution",
        'tests/data': "- **Binary Format**: DBN encoded test data\n- **Schema Coverage**: Multiple schema types\n- **Compression**: Zstandard compressed variants",
    }
    return concepts.get(path, "Standard directory organization.")

if __name__ == '__main__':
    generate_folder_docs()
    print("\n=== Folder documentation complete ===")
