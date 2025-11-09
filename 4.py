import os
import shutil
from datetime import datetime

def make_reserve_arc(source, dest):

    if not os.path.exists(source):
        raise FileNotFoundError(f"Исходный каталог не найден: {source}")

    if not os.path.isdir(source):
        raise ValueError(f"Указанный путь не является каталогом: {source}")

    if not os.path.exists(dest):
        raise FileNotFoundError(f"Целевой каталог не найден: {dest}")

    if not os.path.isdir(dest):
        raise ValueError(f"Указанный путь не является каталогом: {dest}")

    current_time = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    source_name = os.path.basename(os.path.normpath(source))
    archive_name = f"backup_{source_name}_{current_time}"
    archive_path = os.path.join(dest, archive_name)

    try:
        shutil.make_archive(archive_path, 'zip', source)
        print(f"Резервная копия создана: {archive_path}.zip")
        return f"{archive_path}.zip"

    except Exception as e:
        raise RuntimeError(f"Ошибка при создании архива: {e}")

def create_test_directories():
    test_dirs = [
        './project',
        './src',
        './backups',
        './archives'
    ]

    for dir_path in test_dirs:
        os.makedirs(dir_path, exist_ok=True)
        print(f"Создана директория: {dir_path}")

    project_files = [
        'main.py',
        'config.json',
        'README.md'
    ]

    for file in project_files:
        file_path = os.path.join('./project', file)
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(f"# Это тестовый файл {file}\n")
            f.write("Создан для демонстрации работы функции архивации\n")
        print(f"Создан файл: {file_path}")

    src_files = [
        'utils.py',
        'models.py',
        'config.py'
    ]

    for file in src_files:
        file_path = os.path.join('./src', file)
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(f"# Исходный код: {file}\n")
            f.write("def example_function():\n    pass\n")
        print(f"Создан файл: {file_path}")

def main():
    print("Демонстрация функции make_reserve_arc")
    print("=" * 50)

    print("Создание тестовых данных...")
    create_test_directories()
    print()

    test_cases = [
        ("./project", "./backups"),
        ("./src", "./archives")
    ]

    for source, dest in test_cases:
        print(f"Тест: {source} -> {dest}")
        try:
            result = make_reserve_arc(source, dest)
            print(f"Успешно: {result}")
        except Exception as e:
            print(f"Ошибка: {e}")
        print("-" * 40)

if __name__ == "__main__":
    main()