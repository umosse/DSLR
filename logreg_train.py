import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import sys


def load(path: str) -> pd.DataFrame | None:
    """
    Loads a CSV file into a pandas dataframe and handles errors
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

    numerical_columns = data_set.select_dtypes(include='number').columns

    if 'Index' in numerical_columns:
        numerical_columns = numerical_columns.drop('Index')

    if 'Arithmancy' in numerical_columns:
            numerical_columns = numerical_columns.drop('Arithmancy')

    if 'Defense Against the Dark Arts' in numerical_columns:
            numerical_columns = numerical_columns.drop('Defense Against the Dark Arts')

    if 'Index' in numerical_columns:
            numerical_columns = numerical_columns.drop('Index')



if __name__ == "__main__":
    main()