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


def ft_percentile(values, perc) -> float:
    """
    Finds the "perc" percentile (here 0.25, 0.50 and 0.75) using linear interpolation
    """
    valid_values = [float(x) for x in values if not pd.isna(x)]
    if not valid_values:
        return 0.0
    sorted_values = sorted(valid_values)
    n = len(sorted_values)
    idx = perc * (n - 1)
    lower = math.floor(idx)
    upper = math.ceil(idx)
    if lower == upper:
        return sorted_values[int(idx)]
    weight = idx - lower
    return sorted_values[lower] * (1 - weight) + sorted_values[upper] * weight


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

    stats = {}

    for column in numerical_columns:
        column_data = data_set[column].values
        count_values = ft_count(column_data)
        if count_values == 0:
            continue
        mean_value = ft_mean(column_data)

        stats[column] = {
            "Count": count_values,
            "Mean": mean_value,
            "Std": ft_std(column_data, mean_value),
            "Min": ft_min(column_data),
            "25%": ft_percentile(column_data, 0.25),
            "50%": ft_percentile(column_data, 0.50),
            "75%": ft_percentile(column_data, 0.75),
            "Max": ft_max(column_data)
        }

    row_titles = ["Count", "Mean", "Std", "Min", "25%", "50%", "75%", "Max"]
    column_names = list(stats.keys())

    column_width = 15
    name_width = 8

    header = f"{'':<{name_width}}"
    for name in column_names:
        header += f"{name[:column_width - 1]:>{column_width}}"
    print(header)

    for title in row_titles:
        line = f"{title:<{name_width}}"
        for name in column_names:
            value = stats[name][title]
            line += f"{value:>15.6f}"
        print(line)


if __name__ == "__main__":
    main()
