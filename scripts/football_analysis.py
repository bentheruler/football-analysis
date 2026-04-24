import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)


def match_result(row):
    """
    Determines the result of a match from the home team's point of view.
    """
    if row["home_score"] > row["away_score"]:
        return "Home Win"
    elif row["home_score"] < row["away_score"]:
        return "Away Win"
    else:
        return "Draw"


def main():
    file_path = DATA_DIR / "results.csv"

    if not file_path.exists():
        raise FileNotFoundError(
            "results.csv was not found. Please put it inside the data folder."
        )

    # Step 1: Load the CSV
    df = pd.read_csv(file_path)

    # Convert date column to datetime for year analysis
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["year"] = df["date"].dt.year

    print("\nFIRST FIVE ROWS")
    print(df.head())

    print("\nBASIC EXPLORATION")

    # 1. How many matches are in the dataset?
    number_of_matches = df.shape[0]
    print("1. Number of matches:", number_of_matches)

    # 2. What is the earliest and latest year?
    earliest_year = df["year"].min()
    latest_year = df["year"].max()
    print("2. Earliest year:", earliest_year)
    print("   Latest year:", latest_year)

    # 3. How many unique countries are there?
    all_countries = pd.concat([df["home_team"], df["away_team"]]).unique()
    unique_countries = len(all_countries)
    print("3. Number of unique countries:", unique_countries)

    # 4. Which team appears most frequently as home team?
    most_frequent_home_team = df["home_team"].value_counts().idxmax()
    home_team_count = df["home_team"].value_counts().max()
    print("4. Most frequent home team:", most_frequent_home_team)
    print("   Number of appearances:", home_team_count)

    print("\nGOALS ANALYSIS")

    # Create total goals
    df["total_goals"] = df["home_score"] + df["away_score"]

    # 5. Average goals per match
    average_goals = df["total_goals"].mean()
    print("5. Average goals per match:", round(average_goals, 2))

    # 6. Highest scoring match
    highest_scoring_match = df.loc[df["total_goals"].idxmax()]
    print("6. Highest scoring match:")
    print(highest_scoring_match[[
        "date", "home_team", "away_team",
        "home_score", "away_score", "total_goals"
    ]])

    # 7. Are more goals scored at home or away?
    total_home_goals = df["home_score"].sum()
    total_away_goals = df["away_score"].sum()
    print("7. Total home goals:", total_home_goals)
    print("   Total away goals:", total_away_goals)

    if total_home_goals > total_away_goals:
        print("   More goals are scored by home teams.")
    elif total_home_goals < total_away_goals:
        print("   More goals are scored by away teams.")
    else:
        print("   Home and away goals are equal.")

    # 8. Most common total goals value
    most_common_total_goals = df["total_goals"].mode()[0]
    print("8. Most common total goals value:", most_common_total_goals)

    print("\nMATCH RESULTS")

    # Create match outcome
    df["result"] = df.apply(match_result, axis=1)

    # 9. Percentage of matches that are home wins
    result_percentages = df["result"].value_counts(normalize=True) * 100
    home_win_percentage = result_percentages.get("Home Win", 0)
    away_win_percentage = result_percentages.get("Away Win", 0)
    draw_percentage = result_percentages.get("Draw", 0)

    print("9. Percentage of home wins:", round(home_win_percentage, 2), "%")
    print("   Percentage of away wins:", round(away_win_percentage, 2), "%")
    print("   Percentage of draws:", round(draw_percentage, 2), "%")

    # 10. Does home advantage exist?
    print("10. Home advantage analysis:")
    if home_win_percentage > away_win_percentage:
        print("    Yes. Home advantage appears to exist because home wins are higher than away wins.")
    else:
        print("    No strong home advantage is shown because home wins are not higher than away wins.")

    # 11. Which country has the most wins historically?
    home_wins = df[df["home_score"] > df["away_score"]]["home_team"]
    away_wins = df[df["away_score"] > df["home_score"]]["away_team"]

    total_wins = pd.concat([home_wins, away_wins]).value_counts()
    country_with_most_wins = total_wins.idxmax()
    highest_wins = total_wins.max()

    print("11. Country with most wins historically:", country_with_most_wins)
    print("    Total wins:", highest_wins)

    # Save summary answers
    summary = pd.DataFrame({
        "Question": [
            "Number of matches",
            "Earliest year",
            "Latest year",
            "Unique countries",
            "Most frequent home team",
            "Average goals per match",
            "Most common total goals",
            "Home win percentage",
            "Away win percentage",
            "Draw percentage",
            "Country with most wins"
        ],
        "Answer": [
            number_of_matches,
            earliest_year,
            latest_year,
            unique_countries,
            most_frequent_home_team,
            round(average_goals, 2),
            most_common_total_goals,
            round(home_win_percentage, 2),
            round(away_win_percentage, 2),
            round(draw_percentage, 2),
            country_with_most_wins
        ]
    })

    summary.to_csv(OUTPUT_DIR / "analysis_summary.csv", index=False)
    total_wins.head(10).to_csv(OUTPUT_DIR / "top_10_teams_by_wins.csv")

    print("\nVISUALIZATIONS")

    # Histogram of goals
    plt.figure(figsize=(8, 5))
    df["total_goals"].hist(bins=15)
    plt.title("Distribution of Goals Per Match")
    plt.xlabel("Total Goals")
    plt.ylabel("Number of Matches")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "goals_histogram.png")
    plt.show()

    # Bar chart of match outcomes
    plt.figure(figsize=(8, 5))
    df["result"].value_counts().plot(kind="bar")
    plt.title("Match Outcomes")
    plt.xlabel("Result")
    plt.ylabel("Number of Matches")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "match_outcomes.png")
    plt.show()

    # Top 10 teams by total wins
    plt.figure(figsize=(10, 5))
    total_wins.head(10).plot(kind="bar")
    plt.title("Top 10 Teams by Total Wins")
    plt.xlabel("Team")
    plt.ylabel("Total Wins")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "top_10_teams_by_wins.png")
    plt.show()


if __name__ == "__main__":
    main()
