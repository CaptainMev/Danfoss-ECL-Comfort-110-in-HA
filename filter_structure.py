import os
import re
import sys

def build_tree(paths, project_root):
    """Builds a nested dictionary representing the folder structure."""
    tree = {}
    for path in paths:
        rel_path = os.path.relpath(path, project_root)
        parts = rel_path.split(os.sep)
        current = tree
        for i, part in enumerate(parts):
            is_file = i == len(parts) - 1
            if is_file:
                current[part] = None
            else:
                if part not in current:
                    current[part] = {}
                current = current[part]
    return tree

def print_tree(tree, indent="", file=None):
    """Recursively prints the folder structure."""
    for i, key in enumerate(sorted(tree.keys())):
        is_last = (i == len(tree) - 1)
        connector = "`-- " if is_last else "|-- "
        file.write(f"{indent}{connector}{key}\n")
        if tree[key] is not None:
            new_indent = indent + ("    " if is_last else "|   ")
            print_tree(tree[key], new_indent, file)

def filter_structure(output_file: str):
    project_root = r"G:\OneDrive\Programmering\Project\ecl110"
    output_file = os.path.join(project_root, "structure_filtered.txt")

    exclude_dirs = {'.venv', '__pycache__', 'build', 'dist', '.git'}
    exclude_files = [
        r'\.gitignore$', r'\.toc$', r'\.pyz$', r'\.dot$', r'warn-', r'xref-', r'\.pyc$'
    ]
    exclude_keywords = [r'pip install', r'setup\.py']
    allowed_extensions = ('.py', 'yaml', '.json', '.png', '.ico', '.xlsx', '.html', '.bat', '.spec')

    filtered_paths = []

    for root, dirs, files in os.walk(project_root):
        # Ta bort exkluderade mappar från traversal
        dirs[:] = [d for d in dirs if d.lower() not in exclude_dirs]

        for file in files:
            full_path = os.path.join(root, file)
            file_name = file.lower()

            if not file_name.endswith(allowed_extensions):
                continue
            if any(re.search(pat, file_name, re.IGNORECASE) for pat in exclude_files):
                continue
            if any(re.search(kw, full_path, re.IGNORECASE) for kw in exclude_keywords):
                continue

            filtered_paths.append(full_path)

    # Bygg trädet
    tree = build_tree(filtered_paths, project_root)

    # Skriv till output
    with open(output_file, 'w', encoding='utf-8') as outfile:
        outfile.write(f"Folder PATH listing for volume {os.path.basename(project_root)}\n")
        outfile.write(f"{os.path.basename(project_root)}\n")
        print_tree(tree, "", outfile)

    print(f"✅ Struktur skriven till {output_file}")

if __name__ == "__main__":
    # CLI-stöd: valfritt argument för output path
    if len(sys.argv) == 2:
        output_file = sys.argv[1]
    else:
        # Standardfil om inget anges
        output_file = os.path.join(
            r"G:\OneDrive\Programmering\Project\ecl110",
            "structure_filtered.txt"
        )

    filter_structure(output_file)

