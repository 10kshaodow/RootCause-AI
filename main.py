from src.log_generator import generate_logs
from src.log_parser import parse_logs


def main():
    generate_logs()

    events = parse_logs("logs/system.log")

    for event in events:
        print(event)


if __name__ == "__main__":
    main()