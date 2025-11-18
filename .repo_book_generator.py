#!/usr/bin/env python3
"""
Repository Book Generator - Complete Documentation Generator
Generates comprehensive documentation for entire repository
"""
import os
import json
import hashlib
import mimetypes
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Set

class RepoBookGenerator:
    def __init__(self, repo_root: str, output_dir: str = "./docs"):
        self.repo_root = Path(repo_root)
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)

        self.files_map = {}
        self.folders = set()
        self.text_files = []
        self.binary_files = []
        self.keywords_global = {}

        # Exclusions
        self.excluded_paths = {'.git', 'target', 'docs', '.idea', '__pycache__'}

    def scan_repository(self):
        """Scan all files and classify them"""
        print("Scanning repository...")

        for root, dirs, files in os.walk(self.repo_root):
            # Filter out excluded directories
            dirs[:] = [d for d in dirs if d not in self.excluded_paths]

            rel_root = Path(root).relative_to(self.repo_root)
            if str(rel_root) != '.':
                self.folders.add(str(rel_root))

            for file in files:
                file_path = Path(root) / file
                rel_path = file_path.relative_to(self.repo_root)

                # Classify file
                is_text, mime_type = self.classify_file(file_path)
                size = file_path.stat().st_size

                file_info = {
                    'path': str(rel_path),
                    'full_path': str(file_path),
                    'name': file,
                    'dir': str(rel_root),
                    'size': size,
                    'mime_type': mime_type,
                    'is_text': is_text,
                    'is_binary': not is_text
                }

                self.files_map[str(rel_path)] = file_info

                if is_text:
                    self.text_files.append(file_info)
                else:
                    self.binary_files.append(file_info)

        print(f"Found {len(self.text_files)} text files, {len(self.binary_files)} binary files")
        print(f"Found {len(self.folders)} folders")

    def classify_file(self, file_path: Path) -> tuple[bool, str]:
        """Classify if file is text or binary"""
        suffix = file_path.suffix.lower()

        # Known text extensions
        text_extensions = {
            '.rs', '.toml', '.md', '.txt', '.yaml', '.yml',
            '.json', '.sh', '.py', '.js', '.ts', '.html',
            '.css', '.xml', '.gitignore', '.cfg', '.ini'
        }

        # Known binary extensions
        binary_extensions = {
            '.dbn', '.zst', '.png', '.jpg', '.jpeg', '.gif',
            '.pdf', '.zip', '.tar', '.gz', '.so', '.dylib', '.dll'
        }

        if suffix in text_extensions or file_path.name in {'.gitignore', 'LICENSE', 'Cargo.lock'}:
            return True, 'text/plain'

        if suffix in binary_extensions:
            mime_type = mimetypes.guess_type(str(file_path))[0] or 'application/octet-stream'
            return False, mime_type

        # Try to detect by reading
        try:
            with open(file_path, 'rb') as f:
                chunk = f.read(1024)
                if b'\x00' in chunk:
                    return False, 'application/octet-stream'
                return True, 'text/plain'
        except:
            return False, 'application/octet-stream'

    def save_file_map(self):
        """Save the complete file map"""
        map_file = self.output_dir / 'file_map.json'
        with open(map_file, 'w') as f:
            json.dump({
                'text_files': self.text_files,
                'binary_files': self.binary_files,
                'folders': sorted(list(self.folders)),
                'total_files': len(self.files_map)
            }, f, indent=2)
        print(f"Saved file map to {map_file}")

    def get_stats(self):
        """Get repository statistics"""
        return {
            'total_files': len(self.files_map),
            'text_files': len(self.text_files),
            'binary_files': len(self.binary_files),
            'folders': len(self.folders),
            'text_file_paths': [f['path'] for f in self.text_files],
            'binary_file_paths': [f['path'] for f in self.binary_files]
        }

if __name__ == '__main__':
    generator = RepoBookGenerator('/home/user/databento-rs')
    generator.scan_repository()
    generator.save_file_map()

    stats = generator.get_stats()
    print("\n=== REPOSITORY STATISTICS ===")
    print(f"Total files: {stats['total_files']}")
    print(f"Text files: {stats['text_files']}")
    print(f"Binary files: {stats['binary_files']}")
    print(f"Folders: {stats['folders']}")

    # Save summary
    with open('./docs/scan_summary.json', 'w') as f:
        json.dump(stats, f, indent=2)
