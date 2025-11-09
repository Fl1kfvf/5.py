import os
import sys
from collections import defaultdict

def human_readable_size(size_bytes):
    for unit in ['Б', 'КБ', 'МБ', 'ГБ', 'ТБ']:
        if size_bytes < 1024:
            return f"{round(size_bytes)}{unit}"
        size_bytes /= 1024
    return f"{round(size_bytes)}ТБ"


def find_top_directories_optimized(start_path, top_n=10):
    directory_sizes = defaultdict(int)

    print(f"Сканирование: {os.path.abspath(start_path)}")

    for root, dirs, files in os.walk(start_path):
        try:
            current_dir_size = 0
            for file in files:
                try:
                    file_path = os.path.join(root, file)
                    current_dir_size += os.path.getsize(file_path)
                except (OSError, PermissionError):
                    continue

            path_parts = []
            current = root
            while True:
                path_parts.append(current)
                directory_sizes[current] += current_dir_size
                parent = os.path.dirname(current)
                if parent == current:  # Достигли корня
                    break
                current = parent

        except (PermissionError, OSError):
            continue

    sorted_dirs = sorted(directory_sizes.items(), key=lambda x: x[1], reverse=True)
    result = []
    for path, size in sorted_dirs[:top_n]:
        if path == start_path:
            dir_name = os.path.basename(os.path.abspath(start_path))
        else:
            dir_name = os.path.relpath(path, start_path)

        result.append((dir_name, size))

    return result


def main_simple():
    if len(sys.argv) > 1:
        path = sys.argv[1]
    else:
        path = input("Введите путь (Enter - текущаЯ директория): ").strip()
        if not path:
            path = "."

    if not os.path.exists(path):
        print("Ошибка: путь не существует")
        return

    print("Сканирование")

    dir_sizes = []

    for root, dirs, files in os.walk(path):
        total_size = 0
        for file in files:
            try:
                file_path = os.path.join(root, file)
                total_size += os.path.getsize(file_path)
            except OSError:
                continue

        rel_path = os.path.relpath(root, path)
        if rel_path == ".":
            display_name = os.path.basename(os.path.abspath(path))
        else:
            display_name = rel_path

        dir_sizes.append((display_name, total_size))

    dir_sizes.sort(key=lambda x: x[1], reverse=True)

    print("\nTOP-10 самых больших директорий:")
    print("-" * 50)

    for i, (name, size) in enumerate(dir_sizes[:10], 1):
        size_str = human_readable_size(size)
        print(f"{name} - {size_str}")

if __name__ == "__main__":
    main_simple()