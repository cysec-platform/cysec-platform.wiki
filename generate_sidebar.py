#!/usr/bin/env python3
"""
GitHub Wiki Sidebar Generator

This script generates a _Sidebar.md file for GitHub wikis by scanning
all markdown files in the repository and creating a hierarchical navigation.

Supports .wikiignore file to exclude specific files and directories.
"""

import os
from pathlib import Path
from typing import List, Set


def load_wikiignore(root_path: Path) -> Set[str]:
    """
    Load patterns from .wikiignore file.

    Args:
        root_path: Root path of the wiki repository

    Returns:
        Set of patterns to ignore
    """
    ignore_patterns = set()
    wikiignore_file = root_path / ".wikiignore"

    if wikiignore_file.exists():
        with open(wikiignore_file, 'r', encoding='utf-8') as f:
            for line in f:
                # Strip whitespace and skip empty lines and comments
                line = line.strip()
                if line and not line.startswith('#'):
                    ignore_patterns.add(line)

    return ignore_patterns


def should_ignore(item_path: Path, root_path: Path, ignore_patterns: Set[str]) -> bool:
    """
    Check if a file or directory should be ignored based on .wikiignore patterns.

    Args:
        item_path: Path to check
        root_path: Root path of the wiki repository
        ignore_patterns: Set of patterns to ignore

    Returns:
        True if item should be ignored, False otherwise
    """
    if not ignore_patterns:
        return False

    # Get relative path from root
    try:
        relative_path = item_path.relative_to(root_path)
    except ValueError:
        return False

    relative_str = str(relative_path)
    item_name = item_path.name

    for pattern in ignore_patterns:
        # Check exact match with filename
        if item_name == pattern:
            return True

        # Check exact match with relative path
        if relative_str == pattern:
            return True

        # Check if pattern matches path with forward slashes (cross-platform)
        if relative_str.replace(os.sep, '/') == pattern:
            return True

        # Check if item is inside an ignored directory
        if f"{pattern}{os.sep}" in f"{relative_str}{os.sep}" or f"{pattern}/" in relative_str.replace(os.sep, '/'):
            return True

    return False


def get_display_name(filename: str) -> str:
    """
    Convert filename to display name.
    Removes .md extension and converts hyphens/underscores to spaces.
    Capitalizes each word.
    """
    name = Path(filename).stem
    # Replace hyphens and underscores with spaces
    name = name.replace('-', ' ').replace('_', ' ')
    # Capitalize each word
    return name.title()


def get_wiki_link(filepath: Path, root_path: Path) -> str:
    """
    Generate GitHub wiki link from file path.
    GitHub wiki links are flat - just the filename without extension.
    """
    # Just use the filename without extension, ignoring directory structure
    link = filepath.stem
    return link


def scan_directory(path: Path, root_path: Path, ignore_patterns: Set[str], indent_level: int = 0) -> List[str]:
    """
    Recursively scan directory and generate markdown lines for sidebar.

    Args:
        path: Current directory path to scan
        root_path: Root path of the wiki repository
        ignore_patterns: Set of patterns to ignore from .wikiignore
        indent_level: Current indentation level for nested items

    Returns:
        List of markdown formatted lines
    """
    lines = []
    indent = "  " * indent_level

    # Get all items in directory
    try:
        items = sorted(path.iterdir(), key=lambda x: (not x.is_dir(), x.name.lower()))
    except PermissionError:
        return lines

    for item in items:
        # Skip hidden files and _Sidebar.md itself
        if item.name.startswith('.') or item.name.startswith('_'):
            continue

        # Check if item should be ignored
        if should_ignore(item, root_path, ignore_patterns):
            continue

        if item.is_dir():
            # Directory: add as header and recurse
            display_name = get_display_name(item.name)
            lines.append(f"{indent}* **{display_name}**")
            lines.extend(scan_directory(item, root_path, ignore_patterns, indent_level + 1))
        elif item.suffix == '.md':
            # Markdown file: add as link
            display_name = get_display_name(item.name)
            wiki_link = get_wiki_link(item, root_path)
            lines.append(f"{indent}* [{display_name}]({wiki_link})")

    return lines


def generate_sidebar(root_path: Path = None) -> str:
    """
    Generate complete sidebar content.

    Args:
        root_path: Root path of wiki repository (defaults to current directory)

    Returns:
        Complete markdown content for sidebar
    """
    if root_path is None:
        root_path = Path.cwd()

    # Load ignore patterns
    ignore_patterns = load_wikiignore(root_path)

    # Check if Home.md exists (common starting point)
    home_file = root_path / "Home.md"
    lines = []

    if home_file.exists() and not should_ignore(home_file, root_path, ignore_patterns):
        lines.append("* [Home](Home)")
        lines.append("")

    # Scan all directories and files
    lines.extend(scan_directory(root_path, root_path, ignore_patterns))

    return "\n".join(lines)


def main():
    """Main execution function."""
    root_path = Path.cwd()

    print(f"Scanning wiki repository at: {root_path}")

    # Check for .wikiignore
    wikiignore_file = root_path / ".wikiignore"
    if wikiignore_file.exists():
        ignore_patterns = load_wikiignore(root_path)
        print(f"✓ Loaded .wikiignore with {len(ignore_patterns)} pattern(s)")

    # Generate sidebar content
    sidebar_content = generate_sidebar(root_path)

    # Write to _Sidebar.md
    sidebar_file = root_path / "_Sidebar.md"
    with open(sidebar_file, 'w', encoding='utf-8') as f:
        f.write(sidebar_content)

    print(f"✓ Generated {sidebar_file}")
    print(f"✓ Found {len(sidebar_content.splitlines())} entries")
    print("\nPreview:")
    print("─" * 50)
    print(sidebar_content)


if __name__ == "__main__":
    main()