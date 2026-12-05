# Lab Report — Chapter 12: K-Nearest Neighbors

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your output — the k comparison, the before/after normalization results, and your recommendation.*

```text
[{'features': [6, 4], 'label': 'orange'}, {'features': [7, 3], 'label': 'orange'}, {'features': [6, 3], 'label': 'orange'}]
orange
dog
cat
dog
standard
premium
likes
4.666666666666667
4.666666666666667

```

## Reflection Questions

1. **Explain k-nearest neighbors to someone who has never programmed.**
   - K nearest neighbors guesses what something belongs to by looking at the closest or most similar examples around it, like judging a new spot by the neighbors next door. You measure how close an item is to other examples using its features and pick the top k closest ones. Whichever label shows up most among those k neighbors wins the guess.

2. **Two classmates pick k = 1 and k = 15 on the same data and get different answers. What is each one doing wrong, or right?**
- Picking k = 1 reacts strongly to a single nearby point, which can be noisy or an outlier, even though it catches fine local details. Picking k = 15 smooths out noise by polling a wider group, which can blur boundaries or get pulled by bigger groups if k is too large for the dataset. Neither choice is automatically ruined on its own, because the best k depends on how clean and large the data is.

3. **Chapter 12 says Netflix-style recommendations work this way. Describe how someone's viewing history becomes the "features."**
- A viewer's watch history can be turned into numbers or traits that describe what they watch, such as watch counts, ratings, or how much they watch different genres or shows. Those traits become the features that place each viewer in a feature space so the system can find similar viewers or items. Comparing those feature patterns helps the app suggest shows that similar people enjoyed.
