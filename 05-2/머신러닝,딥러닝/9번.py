import pandas as pd

wine = pd.read_csv('https://bit.ly/wine_csv_data')
# print(wine.head())
# print(wine.info())
# print(wine.describe())

data = wine[['alcohol', 'sugar', 'pH']].to_numpy()
target = wine['class'].to_numpy()

from sklearn.model_selection import train_test_split

train_input, test_input, train_target, test_target = train_test_split(
    data, target, test_size=0.2, random_state=42)

from sklearn.preprocessing import StandardScaler

# ss = StandardScaler()
# ss.fit(train_input)

# train_scaled = ss.transform(train_input)
# test_scaled = ss.transform(test_input)

# from sklearn.linear_model import LogisticRegression

# lr = LogisticRegression()
# lr.fit(train_scaled, train_target)


# print(lr.score(train_scaled, train_target))
# print(lr.score(test_scaled, test_target))

from sklearn.tree import DecisionTreeClassifier

# dt = DecisionTreeClassifier(random_state=42)
# dt.fit(train_input, train_target)

# print(dt.score(train_input, train_target))
# print(dt.score(test_input, test_target))

dt = DecisionTreeClassifier(max_depth=5, random_state=42)
dt.fit(train_input, train_target)

print(dt.score(train_input, train_target))
print(dt.score(test_input, test_target))
print(dt.feature_importances_)



