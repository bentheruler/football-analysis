# International Football Results Analysis

## Project Description
This project analyzes the International Football Results dataset from Kaggle. The analysis focuses on basic exploration, goals analysis, match results, home advantage, and visualizations.

## Dataset
Dataset: International Football Results (1872–2024)

Expected CSV file:

```text
data/results.csv
```

## Project Structure

```text
football_analysis_exercise/
│
├── data/
│   └── results.csv
│
├── notebooks/
│   └── Football_Analysis_Exercise.ipynb
│
├── scripts/
│   └── football_analysis.py
│
├── outputs/
│   └── generated charts/results
│
├── README.md
└── requirements.txt
```

## Questions Answered

### Basic Exploration
1. How many matches are in the dataset?
2. What is the earliest and latest year in the data?
3. How many unique countries are there?
4. Which team appears most frequently as home team?

### Goals Analysis
5. What is the average number of goals per match?
6. What is the highest scoring match?
7. Are more goals scored at home or away?
8. What is the most common total goals value?

### Match Results
9. What percentage of matches are home wins?
10. Does home advantage exist?
11. Which country has the most wins historically?

### Visualization
The project produces:
- Histogram of goals per match
- Bar chart of match outcomes
- Bar chart of top 10 teams by total wins

## How to Run

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Add the dataset

Download `results.csv` from Kaggle and place it here:

```text
data/results.csv
```

### 3. Run the script

```bash
python scripts/football_analysis.py
```

### 4. Open the notebook

```bash
jupyter notebook notebooks/Football_Analysis_Exercise.ipynb
```

## Key Notes
- The `date` column is converted to datetime format.
- `total_goals` is created by adding home goals and away goals.
- Match outcome is created as `Home Win`, `Away Win`, or `Draw`.
- Home advantage is checked by comparing home win percentage against away win percentage.
- Total wins are calculated by combining home wins and away wins for every country.

## Suggested GitHub Commit Messages

```bash
git add .
git commit -m "Initial football analysis project structure"
git commit -m "Add football analysis notebook"
git commit -m "Add football analysis script"
git commit -m "Add README documentation"
```

## Author
Bencarson Nyakundi Agani
