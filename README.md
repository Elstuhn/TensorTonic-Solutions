# TensorTonic Solutions

Welcome to my TensorTonic solutions repository!

Here you'll find my solutions to various machine learning and deep learning problems from [TensorTonic](https://tensortonic.com).

## What is TensorTonic?

TensorTonic is a platform where you can implement core algorithms of Machine Learning from scratch.

This repository contains my personal solutions to these problems, automatically synchronized from the platform.

<!-- tensortonic:start -->
# Elstuhn's TensorTonic Solutions

Verified machine learning implementations completed on [TensorTonic](https://www.tensortonic.com/?utm_source=github&utm_medium=community&utm_campaign=solutions).

<p align="center">
  <img src="https://www.tensortonic.com/api/badge/elstuhn.svg" alt="TensorTonic Verified Solutions" width="100%" />
</p>

| Problem | Description |
|---|---|
| [Apply a Gradient-Descent Step](https://www.tensortonic.com/problems/autograd-l01-gradient-descent-step?utm_source=github&utm_medium=community&utm_campaign=solutions) | Apply one NumPy gradient-descent update and compute the first-order predicted objective change without mutating inputs. |
| [Create a Multiplication Value Node](https://www.tensortonic.com/problems/autograd-l02-value-multiplication-node?utm_source=github&utm_medium=community&utm_campaign=solutions) | Create a scalar multiplication node that stores its forward value, operation type, and ordered parent identifiers. |
| [Evaluate a Scalar Neuron](https://www.tensortonic.com/problems/autograd-l04-neuron-forward?utm_source=github&utm_medium=community&utm_campaign=solutions) | Evaluate a scalar PyTorch tanh neuron from aligned inputs, weights, and bias using promoted floating-point types. |
| [Apply Local Vector-Jacobian Rules](https://www.tensortonic.com/problems/autograd-l05-local-vjp-rules?utm_source=github&utm_medium=community&utm_campaign=solutions) | A reverse-mode autodiff engine moves an upstream scalar gradient through one operation at a time. |
| [Evaluate a Dense Layer](https://www.tensortonic.com/problems/autograd-l07-dense-layer-forward?utm_source=github&utm_medium=community&utm_campaign=solutions) | Evaluate a PyTorch layer of independent scalar neurons sharing one input vector, with optional elementwise tanh. |
| [Choose a Neuron’s Activation](https://www.tensortonic.com/problems/autograd-l07-scalar-neuron-module?utm_source=github&utm_medium=community&utm_campaign=solutions) | Evaluate a supplied scalar PyTorch neuron in linear or tanh mode while preserving the input dtype and device. |
| [Average Pooling 2D](https://www.tensortonic.com/problems/average-pooling-2d?utm_source=github&utm_medium=community&utm_campaign=solutions) | Apply non-overlapping 2D average pooling to rectangular feature maps while discarding incomplete edge windows. |
| [Bag-of-Words Vector](https://www.tensortonic.com/problems/bag-of-words?utm_source=github&utm_medium=community&utm_campaign=solutions) | Build a NumPy bag-of-words count vector from an ordered vocabulary while ignoring out-of-vocabulary tokens. |
| [Bernoulli Probability Mass Function & Moments](https://www.tensortonic.com/problems/bernoulli-pmf?utm_source=github&utm_medium=community&utm_campaign=solutions) | Compute the Bernoulli probability mass function, expected value, and variance for a valid success probability. |
| [Binning](https://www.tensortonic.com/problems/binning?utm_source=github&utm_medium=community&utm_campaign=solutions) | Assign numeric values to ordered bins using supplied boundaries while handling values at interval edges. |
| [Catalog Coverage](https://www.tensortonic.com/problems/catalog-coverage?utm_source=github&utm_medium=community&utm_campaign=solutions) | Measure recommendation catalog coverage as the fraction of available items appearing across user recommendation lists. |
| [Color to Grayscale](https://www.tensortonic.com/problems/color-to-grayscale?utm_source=github&utm_medium=community&utm_campaign=solutions) | Convert an RGB image to grayscale using weighted color channels while preserving its spatial dimensions. |
| [Compute Covariance Matrix](https://www.tensortonic.com/problems/covariance-matrix?utm_source=github&utm_medium=community&utm_campaign=solutions) | Compute a sample covariance matrix from centered observations, preserving feature-to-feature relationships. |
| [Differencing](https://www.tensortonic.com/problems/differencing?utm_source=github&utm_medium=community&utm_campaign=solutions) | Transform a time series into lagged differences while preserving the requested differencing interval. |
| [Implement Dot Product](https://www.tensortonic.com/problems/dot-product?utm_source=github&utm_medium=community&utm_campaign=solutions) | Implement the dot product of equal-length numeric vectors by summing element-wise products without library shortcuts. |
| [Compute Entropy for a Node](https://www.tensortonic.com/problems/entropy-node?utm_source=github&utm_medium=community&utm_campaign=solutions) | Compute decision-tree node entropy from class labels using empirical class probabilities and base-two logarithms. |
| [ETL Schema Validation](https://www.tensortonic.com/problems/etl-schema-validation?utm_source=github&utm_medium=community&utm_campaign=solutions) | Validate ETL records against required field names and data types, reporting rows that violate the schema. |
| [Implement Euclidean Distance](https://www.tensortonic.com/problems/euclidean-distance?utm_source=github&utm_medium=community&utm_campaign=solutions) | Compute Euclidean distance between equal-length NumPy vectors as the square root of summed squared differences. |
| [Expected Value (Discrete Distribution)](https://www.tensortonic.com/problems/expected-value-discrete?utm_source=github&utm_medium=community&utm_campaign=solutions) | Compute the expected value of a discrete distribution from matched outcomes and normalized probabilities. |
| [Exponential Moving Average](https://www.tensortonic.com/problems/exponential-moving-average?utm_source=github&utm_medium=community&utm_campaign=solutions) | Calculate an exponential moving average across a time series using the configured smoothing factor. |
| [Feature Store Lookup](https://www.tensortonic.com/problems/feature-store-lookup?utm_source=github&utm_medium=community&utm_campaign=solutions) | Combine stored offline and request-time features in input order, using defaults for unknown user IDs. |
| [Frequency Encoding](https://www.tensortonic.com/problems/frequency-encoding?utm_source=github&utm_medium=community&utm_campaign=solutions) | Replace categorical values with their observed frequencies while preserving the original sequence order. |
| [Geometric Probability Mass Function & Mean](https://www.tensortonic.com/problems/geometric-pmf-mean?utm_source=github&utm_medium=community&utm_campaign=solutions) | Compute the geometric distribution probability mass and mean from a valid success probability. |
| [Implement Global Average Pooling](https://www.tensortonic.com/problems/global-avg-pooling?utm_source=github&utm_medium=community&utm_campaign=solutions) | Apply global average pooling to spatial feature maps by averaging each channel across its height and width. |
| [Implement Gradient Descent for a 1D Quadratic](https://www.tensortonic.com/problems/gradient-descent-quadratic?utm_source=github&utm_medium=community&utm_campaign=solutions) | Optimize a one-dimensional quadratic with iterative gradient descent and return the parameter trajectory. |
| [Implement Huber Loss](https://www.tensortonic.com/problems/huber-loss?utm_source=github&utm_medium=community&utm_campaign=solutions) | Compute Huber loss with quadratic errors near zero and linear penalties beyond a configurable threshold. |
| [Image Histogram](https://www.tensortonic.com/problems/image-histogram?utm_source=github&utm_medium=community&utm_campaign=solutions) | Count grayscale image pixels into intensity bins and return the histogram in ascending intensity order. |
| [Jaccard Similarity](https://www.tensortonic.com/problems/jaccard-similarity?utm_source=github&utm_medium=community&utm_campaign=solutions) | Compute Jaccard similarity between two collections as intersection size divided by union size. |
| [Implement Leaky ReLU (with α)](https://www.tensortonic.com/problems/leaky-relu?utm_source=github&utm_medium=community&utm_campaign=solutions) | Apply Leaky ReLU element-wise with a configurable negative slope while retaining positive inputs. |
| [Learning Rate Scheduler (Linear Decay)](https://www.tensortonic.com/problems/linear-lr-scheduler?utm_source=github&utm_medium=community&utm_campaign=solutions) | Compute a linearly decaying learning rate across training steps between configured start and end values. |
| [Implement Majority Class Classifier](https://www.tensortonic.com/problems/majority-classifier?utm_source=github&utm_medium=community&utm_campaign=solutions) | Fit a majority-class baseline and predict the most frequent training label for every requested sample. |
| [Make Diagonal Matrix](https://www.tensortonic.com/problems/make-diagonal?utm_source=github&utm_medium=community&utm_campaign=solutions) | Construct a square diagonal matrix from a one-dimensional vector while setting every off-diagonal entry to zero. |
| [Implement Manhattan Distance](https://www.tensortonic.com/problems/manhattan-distance?utm_source=github&utm_medium=community&utm_campaign=solutions) | Compute Manhattan distance between equal-length vectors by summing absolute coordinate differences. |
| [Matrix Factorization SGD Step](https://www.tensortonic.com/problems/matrix-factorization-sgd-step?utm_source=github&utm_medium=community&utm_campaign=solutions) | Perform one matrix-factorization SGD update for a rated user-item pair with latent factors and regularization. |
| [Matrix Trace](https://www.tensortonic.com/problems/matrix-trace?utm_source=github&utm_medium=community&utm_campaign=solutions) | Compute the trace of a square matrix by summing its main diagonal entries without changing the input. |
| [Matrix Transpose](https://www.tensortonic.com/problems/matrix-transpose?utm_source=github&utm_medium=community&utm_campaign=solutions) | Implement matrix transpose in NumPy without built-in transpose helpers, preserving rectangular shapes and the original input. |
| [Mean, Median, Mode](https://www.tensortonic.com/problems/mean-median-mode?utm_source=github&utm_medium=community&utm_campaign=solutions) | Calculate the mean, median, and deterministic mode of a numeric collection, including tied frequencies. |
| [Mean Rating Imputation](https://www.tensortonic.com/problems/mean-rating-imputation?utm_source=github&utm_medium=community&utm_campaign=solutions) | Fill missing user-item ratings with the required row or column mean while preserving observed ratings. |
| [Mean Squared Error (MSE)](https://www.tensortonic.com/problems/mean-squared-error?utm_source=github&utm_medium=community&utm_campaign=solutions) | Compute mean squared error between predictions and targets by averaging their squared element-wise differences. |
| [Implement Micro-F1](https://www.tensortonic.com/problems/metrics-f1-micro?utm_source=github&utm_medium=community&utm_campaign=solutions) | Compute multiclass micro-F1 by aggregating true positives, false positives, and false negatives across labels. |
| [Min-Max Scaling](https://www.tensortonic.com/problems/min-max-scaling?utm_source=github&utm_medium=community&utm_campaign=solutions) | Scale numeric values to a requested range using observed minimum and maximum values with constant-input handling. |
| [Model Versioning](https://www.tensortonic.com/problems/model-versioning-basics?utm_source=github&utm_medium=community&utm_campaign=solutions) | Select a production model by highest accuracy, then lower latency, then the most recent timestamp. |
| [Moving Median](https://www.tensortonic.com/problems/moving-median?utm_source=github&utm_medium=community&utm_campaign=solutions) | Compute a moving median over complete fixed-size sliding windows in an ordered numeric time series. |
| [Ordinal Encoding](https://www.tensortonic.com/problems/ordinal-encoding?utm_source=github&utm_medium=community&utm_campaign=solutions) | Map ordered categorical values to integer ranks using a supplied category ordering and preserve input order. |
| [Pad Sequences](https://www.tensortonic.com/problems/pad-sequences?utm_source=github&utm_medium=community&utm_campaign=solutions) | Pad or truncate variable-length token ID sequences in NumPy with configurable maximum length and padding values. |
| [Percent Change](https://www.tensortonic.com/problems/percent-change?utm_source=github&utm_medium=community&utm_campaign=solutions) | Compute period-over-period percentage changes in a numeric time series with defined initial-value handling. |
| [Percentiles / Quantiles](https://www.tensortonic.com/problems/percentiles?utm_source=github&utm_medium=community&utm_campaign=solutions) | Calculate requested percentiles from numeric data using the interpolation rule specified by the problem. |
| [Polynomial Features](https://www.tensortonic.com/problems/polynomial-features?utm_source=github&utm_medium=community&utm_campaign=solutions) | Expand numeric inputs into polynomial features through a specified degree using deterministic column ordering. |
| [Precision and Recall at K](https://www.tensortonic.com/problems/precision-recall-at-k?utm_source=github&utm_medium=community&utm_campaign=solutions) | Compute precision@K and recall@K for recommendation systems by comparing ranked predictions with relevant items, with tests in the browser. |
| [Implement ReLU Activation](https://www.tensortonic.com/problems/relu-activation?utm_source=github&utm_medium=community&utm_campaign=solutions) | Apply the ReLU activation element-wise by replacing negative values with zero and preserving nonnegative inputs. |
| [Remove Stopwords](https://www.tensortonic.com/problems/remove-stopwords?utm_source=github&utm_medium=community&utm_campaign=solutions) | Remove tokens found in a supplied stopword collection while preserving the order of remaining words. |
| [Sample Variance & Standard Deviation](https://www.tensortonic.com/problems/sample-var-std?utm_source=github&utm_medium=community&utm_campaign=solutions) | Compute sample variance and standard deviation with Bessel's correction from a numeric collection. |
| [Implement Sigmoid in NumPy](https://www.tensortonic.com/problems/sigmoid-numpy?utm_source=github&utm_medium=community&utm_campaign=solutions) | Implement a vectorized sigmoid activation in NumPy for scalars, lists, vectors, and matrices, including large positive and negative inputs. |
| [Simple Moving Average](https://www.tensortonic.com/problems/simple-moving-average?utm_source=github&utm_medium=community&utm_campaign=solutions) | Compute the simple moving average over complete fixed-size windows of a numeric time series. |
| [Implement Tanh Activation](https://www.tensortonic.com/problems/tanh-activation?utm_source=github&utm_medium=community&utm_campaign=solutions) | Implement the hyperbolic tangent activation element-wise with outputs bounded between minus one and one. |
| [Text Chunking](https://www.tensortonic.com/problems/text-chunking?utm_source=github&utm_medium=community&utm_campaign=solutions) | Split text into ordered chunks under the requested size and overlap rules without dropping content. |
| [Top-K Recommendations](https://www.tensortonic.com/problems/top-k-recommendations?utm_source=github&utm_medium=community&utm_campaign=solutions) | Return each user's highest-scoring unseen items with deterministic ranking and a configurable result limit. |
| [Weighted Moving Average](https://www.tensortonic.com/problems/weighted-moving-average?utm_source=github&utm_medium=community&utm_campaign=solutions) | Compute a weighted moving average over complete time-series windows using normalized supplied weights. |
| [Word Count Dictionary](https://www.tensortonic.com/problems/word-count-dict?utm_source=github&utm_medium=community&utm_campaign=solutions) | Count token occurrences in text and return a dictionary mapping each distinct word to its frequency. |

View my verified ML profile: [TensorTonic profile](https://www.tensortonic.com/profile/elstuhn?utm_source=github&utm_medium=community&utm_campaign=solutions)
<!-- tensortonic:end -->
