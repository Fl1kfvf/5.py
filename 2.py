import os
from zipfile import ZipFile


def human_readable_size(size_bytes):
    for unit in ['Б', 'КБ', 'МБ', 'ГБ', 'ТБ']:
        if size_bytes < 1024:
            return f"{round(size_bytes)}{unit}"
        size_bytes /= 1024
    return f"{round(size_bytes)}ТБ"


def print_zip_structure(zip_path):
    with ZipFile(zip_path, 'r') as zip_file:
        items = sorted(zip_file.infolist(), key=lambda x: x.filename)

        for item in items:
            if item.filename.endswith('/'):
                depth = item.filename.count('/') - 1
                indent = '  ' * depth
                dir_name = item.filename.rstrip('/').split('/')[-1]
                if dir_name:
                    print(f"{indent}{dir_name}")
            else:
                parts = item.filename.split('/')
                depth = len(parts) - 1
                indent = '  ' * depth
                file_name = parts[-1]
                size_str = human_readable_size(item.file_size)
                print(f"{indent}{file_name} {size_str}")


def main():
    import sys

    if len(sys.argv) > 1:
        zip_path = sys.argv[1]
    else:
        zip_path = input("Введите путь к ZIP файлу: ")

    if not os.path.exists(zip_path):
        print(f"ошибка: файл '{zip_path}' не найден")
        return

    try:
        print_zip_structure(zip_path)
    except Exception as e:
        print(f"ошибка при чтении архива: {e}")

if __name__ == "__main__":
    main()