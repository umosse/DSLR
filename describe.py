import pandas as pd
import sys


def load(path: str) -> pd.DataFrame | None:
    """
    """

    try:
        data_set = pd.read_csv(path)

    #Check for known file reading errors
    except (FileNotFoundError, pd.errors.ParserError, pd.errors.EmptyDataError) as err:
        print("Error loading file at", path, err, file=sys.stderr)
        return None

    #Check for other unexpected errors
    except Exception as err:
        print("An unexpected error occurred", err, file=sys.stderr)
        return None

    return data_set


def main():
    if len(sys.argv) != 2:
        print("Error: wrong number of arguments", file=sys.stderr)
        sys.exit(1)
    data_set = load(sys.argv[1])
    if data_set is None:
        sys.exit(1)


if __name__ == "__main__":
    main()
