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

    pairs = []
    features = len(numerical_columns)
    for i in range(features):
        for j in range(i + 1, features):
            pairs.append((numerical_columns[i], numerical_columns[j]))

    if not pairs:
        print("Error: not enough features to plot", file=sys.stderr)
        sys.exit(1)

    best_pair = None
    best_score = None
    for feature_x, feature_y in pairs:
        corr = data_set[feature_x].corr(data_set[feature_y])
        if best_score is None or abs(corr) > abs(best_score):
            best_score = corr
            best_pair = feature_x, feature_y

    feature_x, feature_y = best_pair
    print(f"Most similar features: {feature_x} and {feature_y} (correlation: {best_score:.4f})")

    ax = sns.scatterplot(
        data=data_set,
        x=feature_x,
        y=feature_y,
        hue='Hogwarts House',
        alpha=0.6,
        s=15,
        )

    sns.move_legend(ax, 'upper left', frameon=True, title='')

    plt.title(f"{feature_x} vs {feature_y}", fontweight='bold')
    plt.xlabel(feature_x)
    plt.ylabel(feature_y)
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main()