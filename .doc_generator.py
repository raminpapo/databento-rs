#!/usr/bin/env python3
"""
Automated Documentation Generator
Generates comprehensive _docs.md and _kw.md for all source files
"""
import os
import json
import re
from pathlib import Path
from typing import List, Dict, Set, Tuple

class DocGenerator:
    def __init__(self, repo_root: str, docs_dir: str):
        self.repo_root = Path(repo_root)
        self.docs_dir = Path(docs_dir)

        # Load file map
        with open(self.docs_dir / 'scan_summary.json', 'r') as f:
            data = json.load(f)
            self.text_files = data['text_file_paths']
            self.binary_files = data['binary_file_paths']

    def extract_keywords_rust(self, content: str) -> Set[str]:
        """Extract keywords from Rust source code"""
        keywords = set()

        # Function names
        keywords.update(re.findall(r'\bfn\s+(\w+)', content))

        # Struct names
        keywords.update(re.findall(r'\b(?:pub\s+)?struct\s+(\w+)', content))

        # Enum names
        keywords.update(re.findall(r'\b(?:pub\s+)?enum\s+(\w+)', content))

        # Trait names
        keywords.update(re.findall(r'\b(?:pub\s+)?trait\s+(\w+)', content))

        # Type aliases
        keywords.update(re.findall(r'\btype\s+(\w+)\s*=', content))

        # Const/static
        keywords.update(re.findall(r'\b(?:const|static)\s+(\w+)', content))

        # Mod declarations
        keywords.update(re.findall(r'\bmod\s+(\w+)', content))

        # Use statements (last component)
        use_matches = re.findall(r'\buse\s+[\w:]+::(\w+)', content)
        keywords.update(use_matches)

        # impl blocks
        keywords.update(re.findall(r'\bimpl\s+(?:<[^>]+>\s+)?(\w+)', content))

        return keywords

    def extract_keywords_generic(self, content: str, file_ext: str) -> Set[str]:
        """Extract keywords from non-Rust files"""
        keywords = set()

        # For shell scripts
        if file_ext in ['.sh']:
            # Function definitions
            keywords.update(re.findall(r'^(\w+)\s*\(\s*\)', content, re.MULTILINE))
            # Variable assignments
            keywords.update(re.findall(r'^(\w+)=', content, re.MULTILINE))

        # For YAML/TOML
        elif file_ext in ['.yaml', '.yml', '.toml']:
            # Top-level keys
            keywords.update(re.findall(r'^(\w+):', content, re.MULTILINE))
            keywords.update(re.findall(r'^\[(\w+)\]', content, re.MULTILINE))

        # For Markdown
        elif file_ext in ['.md']:
            # Headers
            headers = re.findall(r'^#{1,6}\s+(.+)$', content, re.MULTILINE)
            keywords.update([h.strip() for h in headers])

        return keywords

    def count_words(self, text: str) -> int:
        """Estimate word count"""
        return len(text.split())

    def generate_docs_for_file(self, rel_path: str) -> Tuple[str, str, int]:
        """Generate _docs.md content for a file"""
        file_path = self.repo_root / rel_path
        file_name = file_path.name
        file_ext = file_path.suffix

        # Read content
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
        except Exception as e:
            return f"# {file_name} - Documentation\n\nError reading file: {e}", "", 0

        lines = content.split('\n')
        line_count = len(lines)

        # Start building documentation
        docs = []
        docs.append(f"# {file_name} - Comprehensive Documentation\n")
        docs.append("## File Metadata\n")
        docs.append(f"- **File Path**: `{rel_path}`")
        docs.append(f"- **File Type**: {self._describe_file_type(file_ext)}")
        docs.append(f"- **Size**: {line_count} lines")
        docs.append(f"- **Purpose**: {self._infer_purpose(rel_path, file_name)}\n")

        docs.append("## Original Source\n")
        docs.append(f"```{self._get_language(file_ext)}")
        docs.append(content)
        docs.append("```\n")

        docs.append("## High-Level Overview\n")
        docs.append(self._generate_overview(rel_path, file_name, content, file_ext))
        docs.append("")

        docs.append("## Detailed Analysis\n")
        docs.append(self._generate_analysis(content, file_ext, file_name))
        docs.append("")

        # Extract keywords
        if file_ext == '.rs':
            keywords = self.extract_keywords_rust(content)
        else:
            keywords = self.extract_keywords_generic(content, file_ext)

        docs.append("## Key Components\n")
        for kw in sorted(keywords)[:30]:  # Top 30
            docs.append(f"- **{kw}**")
        docs.append("")

        docs.append("## Related Files\n")
        docs.append(self._find_related_files(rel_path))
        docs.append("")

        docs.append("## Usage and Examples\n")
        docs.append(self._generate_usage(rel_path, content, file_ext))
        docs.append("")

        doc_content = '\n'.join(docs)
        word_count = self.count_words(doc_content)

        return doc_content, keywords, word_count

    def generate_keywords_for_file(self, rel_path: str, keywords: Set[str]) -> str:
        """Generate _kw.md content"""
        file_name = Path(rel_path).name

        kw_doc = []
        kw_doc.append(f"# {file_name} - Keyword Index\n")

        # Group by first letter
        by_letter = {}
        for kw in keywords:
            first = kw[0].upper() if kw else 'Other'
            if first not in by_letter:
                by_letter[first] = []
            by_letter[first].append(kw)

        for letter in sorted(by_letter.keys()):
            kw_doc.append(f"## {letter}\n")
            for kw in sorted(by_letter[letter]):
                kw_doc.append(f"### {kw}")
                kw_doc.append(f"**Description**: {self._describe_keyword(kw, rel_path)}")
                doc_file = Path(rel_path).stem + "_docs.md"
                kw_doc.append(f"**Link**: [{kw}]({doc_file}#{kw.lower()})\n")

        return '\n'.join(kw_doc)

    def _describe_file_type(self, ext: str) -> str:
        types = {
            '.rs': 'Rust source code',
            '.toml': 'TOML configuration',
            '.md': 'Markdown documentation',
            '.sh': 'Shell script',
            '.yaml': 'YAML configuration',
            '.yml': 'YAML configuration',
            '.py': 'Python script',
        }
        return types.get(ext, 'Text file')

    def _get_language(self, ext: str) -> str:
        langs = {
            '.rs': 'rust',
            '.toml': 'toml',
            '.md': 'markdown',
            '.sh': 'bash',
            '.yaml': 'yaml',
            '.yml': 'yaml',
            '.py': 'python',
        }
        return langs.get(ext, '')

    def _infer_purpose(self, path: str, name: str) -> str:
        if 'test' in path:
            return 'Test data or test code'
        elif 'example' in path:
            return 'Example program'
        elif 'src/' in path:
            return 'Library source code'
        elif 'script' in path:
            return 'Build/development script'
        elif name == 'README.md':
            return 'Project documentation'
        elif name == 'Cargo.toml':
            return 'Package manifest'
        elif name == 'LICENSE':
            return 'License text'
        else:
            return 'Project file'

    def _generate_overview(self, path: str, name: str, content: str, ext: str) -> str:
        word_count = len(content.split())
        return f"This file is a {self._describe_file_type(ext)} containing approximately {word_count} words of content. " + \
               f"It serves as {self._infer_purpose(path, name)} in the databento-rs project."

    def _generate_analysis(self, content: str, ext: str, name: str) -> str:
        if ext == '.rs':
            analysis = []
            if 'fn main' in content:
                analysis.append("- Contains a `main` function (entry point)")
            if 'pub struct' in content:
                analysis.append("- Defines public structures")
            if 'pub enum' in content:
                analysis.append("- Defines public enumerations")
            if 'pub trait' in content:
                analysis.append("- Defines public traits")
            if 'impl' in content:
                analysis.append("- Contains trait or type implementations")
            if 'async' in content:
                analysis.append("- Uses async/await patterns")
            if '#[test]' in content:
                analysis.append("- Includes unit tests")
            return '\n'.join(analysis) if analysis else "Standard Rust source file."
        return f"This {ext} file contains structured data or configuration."

    def _find_related_files(self, path: str) -> str:
        parts = Path(path).parts
        related = []

        if 'src' in parts:
            related.append("- Other files in `src/` directory")
        if 'examples' in parts:
            related.append("- Related to main library in `src/`")

        related.append(f"- See repository index for complete file listing")
        return '\n'.join(related)

    def _generate_usage(self, path: str, content: str, ext: str) -> str:
        if ext == '.rs' and 'fn main' in content:
            example_name = Path(path).stem
            return f"Run this example with:\n```sh\ncargo run --example {example_name}\n```"
        elif ext == '.sh':
            script_name = Path(path).name
            return f"Execute this script with:\n```sh\n./{path}\n```"
        return "See related files and documentation for usage patterns."

    def _describe_keyword(self, kw: str, path: str) -> str:
        # Generic descriptions
        if kw.endswith('Client'):
            return "Client type for API interaction"
        elif kw.endswith('Error'):
            return "Error type"
        elif kw.endswith('Params'):
            return "Parameter configuration structure"
        elif kw.startswith('get_'):
            return "Getter method"
        elif kw.startswith('set_'):
            return "Setter method"
        elif kw.startswith('is_'):
            return "Boolean predicate method"
        elif kw.startswith('to_'):
            return "Conversion method"
        else:
            return f"Component defined in this file"

    def process_all_files(self):
        """Process all text files and generate documentation"""
        stats = {
            'files_processed': 0,
            'docs_created': 0,
            'total_words': 0,
            'errors': []
        }

        for rel_path in self.text_files:
            if rel_path == '.repo_book_generator.py' or rel_path == '.doc_generator.py':
                continue  # Skip generator scripts

            print(f"Processing: {rel_path}")

            try:
                # Generate documentation
                doc_content, keywords, word_count = self.generate_docs_for_file(rel_path)
                kw_content = self.generate_keywords_for_file(rel_path, keywords)

                # Determine output path
                path_obj = Path(rel_path)
                if str(path_obj.parent) == '.':
                    output_dir = self.docs_dir / 'root'
                else:
                    output_dir = self.docs_dir / path_obj.parent

                output_dir.mkdir(parents=True, exist_ok=True)

                # Write files
                doc_file = output_dir / f"{path_obj.stem}_docs.md"
                kw_file = output_dir / f"{path_obj.stem}_kw.md"

                with open(doc_file, 'w') as f:
                    f.write(doc_content)

                with open(kw_file, 'w') as f:
                    f.write(kw_content)

                stats['files_processed'] += 1
                stats['docs_created'] += 2
                stats['total_words'] += word_count

            except Exception as e:
                print(f"Error processing {rel_path}: {e}")
                stats['errors'].append({'file': rel_path, 'error': str(e)})

        return stats

if __name__ == '__main__':
    generator = DocGenerator('/home/user/databento-rs', './docs')
    stats = generator.process_all_files()

    print("\n=== DOCUMENTATION GENERATION COMPLETE ===")
    print(f"Files processed: {stats['files_processed']}")
    print(f"Docs created: {stats['docs_created']}")
    print(f"Total words: {stats['total_words']:,}")
    print(f"Errors: {len(stats['errors'])}")

    if stats['errors']:
        print("\nErrors:")
        for err in stats['errors']:
            print(f"  {err['file']}: {err['error']}")

    with open('./docs/generation_stats.json', 'w') as f:
        json.dump(stats, f, indent=2)
