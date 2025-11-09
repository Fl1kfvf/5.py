import argparse

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('num1', nargs='?', type=int, help='первое число')
    parser.add_argument('num2', nargs='?', type=int, help='второе число')

    try:
        args = parser.parse_args()

        if args.num1 is None and args.num2 is None:
            print("NO PARAMS")
        elif args.num1 is not None and args.num2 is None:
            print("TOO FEW PARAMS")
        else:
            result = args.num1 + args.num2
            print(result)

    except argparse.ArgumentError:
        print("TOO MANY PARAMS")
    except Exception as e:
        print(type(e).__name__)

if __name__ == "__main__":
    main()