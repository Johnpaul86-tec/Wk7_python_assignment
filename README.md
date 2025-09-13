# Iris Data Analysis and Visualization

This project demonstrates basic data analysis and visualization using the classic Iris dataset. The code is written in Python and uses popular data science libraries such as pandas, matplotlib, seaborn, and scikit-learn.

## Features

- Loads and explores the Iris dataset
- Computes descriptive statistics and group-wise means
- Visualizes the data with line charts, bar charts, histograms, and scatter plots

## Requirements

- Python 3.x
- pandas
- matplotlib
- seaborn
- scikit-learn

## How to Run

1. Install the required packages if you haven't already:
   ```bash
   pip install pandas matplotlib seaborn scikit-learn
   ```
2. Run the script:
   ```bash
   python wk7_data_analysis.py
   ```

## What the Script Does

1. **Loads the Iris dataset** using scikit-learn and converts it to a pandas DataFrame.
2. **Explores the data** by printing the first few rows, data types, and checking for missing values.
3. **Performs basic analysis** such as descriptive statistics and group-wise means by species.
4. **Visualizes the data** with:
   - A line chart simulating petal length over time
   - A bar chart of average petal length per species
   - A histogram of sepal width
   - A scatter plot of sepal length vs. petal length colored by species

## Notes

- The script is self-contained and does not require any external data files.
- All visualizations will be displayed in pop-up windows.
