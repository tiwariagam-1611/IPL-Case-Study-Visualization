import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")

runs_match = pd.read_csv("output/runs_per_match.csv")
team_runs = pd.read_csv("output/team_runs_per_match.csv")
top_batters = pd.read_csv("output/top_10_batters.csv")
strike = pd.read_csv("output/strike_rate.csv")
economy = pd.read_csv("output/top_10_bowlers_economy.csv")
consistent = pd.read_csv("output/consistent_batters.csv")
highest = pd.read_csv("output/highest_individual_score.csv")
boundary = pd.read_csv("output/boundary_analysis.csv")
boundary_pct = pd.read_csv("output/boundary_percentage.csv")
dot = pd.read_csv("output/dot_ball_analysis.csv")
runs_over = pd.read_csv("output/runs_per_over.csv")
powerplay = pd.read_csv("output/powerplay_performance.csv")
death = pd.read_csv("output/death_overs_performance.csv")
inning = pd.read_csv("output/run_distribution_inning.csv")
toss = pd.read_csv("output/toss_impact.csv")
pom = pd.read_csv("output/player_of_match_contribution.csv")
venue = pd.read_csv("output/venue_analysis.csv")
city = pd.read_csv("output/city_trends.csv")
season = pd.read_csv("output/season_trends.csv")
winning = pd.read_csv("output/winning_team_analysis.csv")

# Task 1
plt.figure(figsize=(12, 6))
sns.histplot(runs_match["total_runs"], bins=20)
plt.title("Distribution of Total Runs per Match")
plt.tight_layout()
plt.savefig("output/viz_runs_distribution.png")
plt.close()

# Task 2
plt.figure(figsize=(12, 6))
sns.barplot(x="total_runs", y="batter", data=top_batters)
plt.title("Top 10 Batters")
plt.tight_layout()
plt.savefig("output/viz_top_batters.png")
plt.close()

# Task 3
top_sr = strike.sort_values("strike_rate", ascending=False).head(10)
plt.figure(figsize=(12, 6))
sns.barplot(x="strike_rate", y="batter", data=top_sr)
plt.title("Top Strike Rates")
plt.tight_layout()
plt.savefig("output/viz_strike_rate.png")
plt.close()

# Task 4
plt.figure(figsize=(12, 6))
sns.barplot(x="economy", y="bowler", data=economy)
plt.title("Top Economy Bowlers")
plt.tight_layout()
plt.subplots_adjust(left=0.3)
plt.savefig("output/viz_economy.png")
plt.close()

# Task 5
plt.figure(figsize=(12, 6))
sns.barplot(x="avg_runs", y="batter", data=consistent.head(10))
plt.title("Most Consistent Batters")
plt.tight_layout()
plt.savefig("output/viz_consistent.png")
plt.close()

# Task 6
plt.figure(figsize=(12, 6))
sns.barplot(x="batter", y="batsman_runs", data=highest)
plt.title("Highest Individual Score")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("output/viz_highest_score.png")
plt.close()

# Task 7
plt.figure(figsize=(12, 6))
sns.barplot(x="boundary_count", y="batter", data=boundary.head(10))
plt.title("Top Boundary Hitters")
plt.tight_layout()
plt.savefig("output/viz_boundaries.png")
plt.close()

# Task 8
top_boundary_pct = boundary_pct.sort_values("boundary_percentage", ascending=False).head(10)
plt.figure(figsize=(12, 6))
sns.barplot(x="boundary_percentage", y="batter", data=top_boundary_pct)
plt.title("Boundary % Leaders")
plt.tight_layout()
plt.savefig("output/viz_boundary_pct.png")
plt.close()

# Task 9
plt.figure(figsize=(12, 6))
sns.barplot(x="dot_balls", y="bowler", data=dot.head(10))
plt.title("Most Dot Balls")
plt.tight_layout()
plt.subplots_adjust(left=0.3)
plt.savefig("output/viz_dot_balls.png")
plt.close()

# Task 10
plt.figure(figsize=(12, 6))
plt.plot(runs_over["over"], runs_over["avg_runs"])
plt.title("Runs per Over Trend")
plt.tight_layout()
plt.savefig("output/viz_runs_over.png")
plt.close()

# Task 11
plt.figure(figsize=(8, 6))
plt.bar(["Powerplay", "Death"], [powerplay["powerplay_runs"].sum(), death["death_runs"].sum()])
plt.title("Powerplay vs Death Runs")
plt.tight_layout()
plt.savefig("output/viz_phase.png")
plt.close()

# Task 12
plt.figure(figsize=(8, 6))
sns.barplot(x="inning", y="total_runs", data=inning)
plt.title("Runs by Innings")
plt.tight_layout()
plt.savefig("output/viz_innings.png")
plt.close()

# Task 13
plt.figure(figsize=(12, 6))
sns.barplot(x="avg_runs", y="toss_winner", data=toss.head(10))
plt.title("Toss Impact")
plt.tight_layout()
plt.subplots_adjust(left=0.3)
plt.savefig("output/viz_toss.png")
plt.close()

# Task 14
pom["is_top_scorer"] = pom["is_top_scorer"].astype(int)
accuracy = pom["is_top_scorer"].mean()

plt.figure(figsize=(6, 5))
plt.bar(["Match Award Accuracy"], [accuracy])
plt.title("Player of Match vs Top Scorer")
plt.tight_layout()
plt.savefig("output/viz_pom.png")
plt.close()

# Task 15
top_venues = venue.sort_values("avg_runs", ascending=False).head(10)
plt.figure(figsize=(12, 6))
sns.barplot(x="avg_runs", y="venue", data=top_venues)
plt.title("Top Venues")
plt.tight_layout()
plt.subplots_adjust(left=0.3)
plt.savefig("output/viz_venue.png")
plt.close()

# Task 16
plt.figure(figsize=(12, 6))
sns.barplot(x="avg_runs", y="city", data=city.head(10))
plt.title("Top Cities")
plt.tight_layout()
plt.subplots_adjust(left=0.3)
plt.savefig("output/viz_city.png")
plt.close()

# Task 17
plt.figure(figsize=(12, 6))
plt.plot(season["season"], season["total_runs"])
plt.title("Season Trends")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("output/viz_season.png")
plt.close()

# Task 18
acc = winning["correct_prediction"].mean()

plt.figure(figsize=(6, 5))
plt.bar(["Prediction Accuracy"], [acc])
plt.title("Winning Prediction Accuracy")
plt.tight_layout()
plt.savefig("output/viz_accuracy.png")
plt.close()

print("All visualizations created")