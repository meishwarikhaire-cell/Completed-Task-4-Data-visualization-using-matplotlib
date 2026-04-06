import pandas as pd
import matplotlib.pyplot as plt

# CSV load 
df = pd.read_csv("data/cleaned_trends.csv")

print("Data loaded for visualization!")
# Category count
category_counts = df["category"].value_counts()

# Bar chart
category_counts.plot(kind="bar")

plt.title("Stories per Category")
plt.xlabel("Category")
plt.ylabel("Number of Stories")

plt.show()
top_authors = df["author"].value_counts().head(5)

top_authors.plot(kind="bar")

plt.title("Top 5 Authors")
plt.xlabel("Author")
plt.ylabel("Number of Posts")

plt.show()
df["score"].plot(kind="hist")

plt.title("Score Distribution")
plt.xlabel("Score")

plt.show()