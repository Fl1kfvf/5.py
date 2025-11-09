import sys

def parse_arguments():
    arguments = sys.argv[1:]
    need_sort = False
    if '--sort' in arguments:
        need_sort = True
        arguments.remove('--sort')
    result = []
    for arg in arguments:
        parts = arg.split('=', 1)  # Разделяем по первому знаку '='
        if len(parts) == 2:
            key, value = parts
            result.append((key, value))

    if need_sort:
        result.sort(key=lambda item: item[0])

    return result

def main():
    pairs = parse_arguments()

    for key, value in pairs:
        print(f"Key: {key} Value: {value}")

if __name__ == "__main__":
    main()