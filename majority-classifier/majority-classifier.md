# Implement Majority Class Classifier

A majority classifier predicts the most frequent training label for every new sample. It gives you a baseline for judging whether a model gains anything from the features.

## What the baseline measures

Suppose 90 of 100 training messages are ordinary mail and 10 are spam. A classifier that always predicts ordinary mail gets 90% accuracy on that set while missing every spam message. High accuracy alone can hide poor performance on a rare class.

The name “majority” can be misleading. If three labels occur four, three and three times, the label with four votes wins even though it accounts for less than half the data.

## When two labels tie

For training labels $[2,1,1,2,3]$, labels 1 and 2 each appear twice. This exercise breaks the tie by **first appearance among the tied labels**. Label 2 appears first, so it wins even though 1 is numerically smaller.

If the labels instead appear as $[3,1,2,2,1]$, the counts are unchanged. Label 3 appears first overall but has only one vote. Among the two winners, label 1 appears first.

## Predicting new samples

With the original ordering and three test samples, the predictions are $[2,2,2]$. Changing a test sample's features cannot change that prediction. The test set determines how many predictions are needed, while the training labels determine their value.