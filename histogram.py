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

    n_columns = 4
    n_rows = (len(numerical_columns) + n_columns - 1) // n_columns

    figure, axes = plt.subplots(n_rows, n_columns, figsize=(18, n_rows * 4))
    axes = axes.flatten()

    for i, column in enumerate(numerical_columns):
        sns.histplot(
            data=data_set,
            x=column,
            hue='Hogwarts House',
            element='step',
            stat='density',
            common_norm=False,
            ax=axes[i]
            )
        axes[i].set_title(column, fontsize=12, fontweight='bold')
        axes[i].set_xlabel('Grade')
        axes[i].set_ylabel('Density')
    
    sns.move_legend(axes[i], 'upper left', frameon=True, title='')

    for j in range(i + 1, len(axes)):
        figure.delaxes(axes[j])

    plt.tight_layout()
    plt.subplots_adjust(hspace=0.5, wspace=0.5)
    plt.show()


if __name__ == "__main__":
    main()