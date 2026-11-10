import pandas as pd
import sys
import math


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


def ft_count(values) -> int:
    """
    Counts non NaN values
    """
    count = 0
    for x in values:
        if not pd.isna(x):
            count += 1
    return count


def ft_min(values) -> float:
    """
    Finds the minimum value
    """
    min_value = None
    for x in values:
        if not pd.isna(x):
            value = float(x)
            if min_value is None or value < min_value:
                min_value = value
    return min_value


def ft_max(values) -> float:
    """
    Finds the maximum value
    """
    max_value = None
    for x in values:
        if not pd.isna(x):
            value = float(x)
            if max_value is None or value > max_value:
                max_value = value
    return max_value


def ft_mean(values) -> float:
    """
    Finds the mean value
    """
    total = 0.0
    count = 0
    for x in values:
        if not pd.isna(x):
            total += float(x)
            count += 1
    if count == 0:
        return 0.0
    return total / count


def ft_std(values, mean_value) -> float:
    """
    Finds the standard deviation (using sample standard deviation)
    deviation = sqrt((sum(values[x] - mean_value[x]) ** 2) / n - 1)
    (for population standard deviation, N-1 becomes N)
    """
    valid_values = [float(x) for x in values if not pd.isna(x)]
    n = len(valid_values)
    if n <= 1:
        return 0.0
    variance_sum = 0.0
    for x in valid_values:
        variance_sum += (x - mean_value) ** 2
    return math.sqrt(variance_sum / (n - 1))


def main():
    if len(sys.argv) != 2:
        print("Error: wrong number of arguments", file=sys.stderr)
        sys.exit(1)
    data_set = load(sys.argv[1])
    if data_set is None:
        sys.exit(1)
    for column in data_set.select_dtypes(include='number').columns:
        column_data = data_set[column].values
        print(f"Feature: {column}")
        print(f"Count: {ft_count(column_data)}")
        print(f"Mean: {ft_mean(column_data)}")
        print(f"Min: {ft_min(column_data)}")
        print(f"Max: {ft_max(column_data)}")
        print(f"std: {ft_std(column_data, ft_mean(column_data))}")


if __name__ == "__main__":
    main()
