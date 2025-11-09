import argparse

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('args', nargs='*', help='произвольные аргументы')
    parsed_args = parser.parse_args()

    if parsed_args.args:
        for arg in parsed_args.args:
            print(arg)
    else:
        print("no args")

if __name__ == "__main__":
    main()