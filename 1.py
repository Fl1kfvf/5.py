import os


def human_readable_size(size_bytes):
    if size_bytes == 0:
        return "0B"

    units = ['B', 'KB', 'MB', 'GB', 'TB']
    unit_index = 0
    size = float(size_bytes)

    while size >= 1024 and unit_index < len(units) - 1:
        size /= 1024
        unit_index += 1
    size = round(size)

    return f"{size}{units[unit_index]}"


def main():
    try:
        items = os.listdir('.')

        file_data = []
        for item in items:
            if os.path.isfile(item):
                try:
                    size_bytes = os.path.getsize(item)
                    readable_size = human_readable_size(size_bytes)
                    file_data.append((item, readable_size))
                except (OSError, IOError):
                    continue

        file_data.sort(key=lambda x: x[0])

        if file_data:
            result_string = '\n'.join([f"{name} {size}" for name, size in file_data])
            print(result_string)
        else:
            print("")

    except Exception as e:
        print(f"ошибка: {e}")

if __name__ == "__main__":
    main()