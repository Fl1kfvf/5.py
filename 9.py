import argparse

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--sort', action='store_true', help='сортировать по ключу')
    parser.add_argument('pairs', nargs='*', help='аргументы в формате ключ=значение')

    args = parser.parse_args()
    key_value_pairs = []
    for pair in args.pairs:
        if '=' in pair:
            key, value = pair.split('=', 1)
            key_value_pairs.append((key, value))

    if args.sort:
        key_value_pairs.sort(key=lambda x: x[0])

    for key, value in key_value_pairs:
        print(f"Key: {key} Value: {value}")

if __name__ == "__main__":
    main()