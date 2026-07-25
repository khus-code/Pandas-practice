# head() and tail()
import pandas as pd
df=pd.read_csv("fifa_world_cup_2026_player_performance.csv")
print("Display 10 rows of first")
print(df.head())
print("Display to 10 rows of last")
print(df.tail())