## Football Offsides Modelling Project

This project uses a pre part-processed data-set containing > 50k european domestic matches 2010-2024 sourced from the footy-stats api

This dataset is explored and correlations to home/away offsides measured and extracted with relevant features distributions and relationship to targets analysed. Relevant features stored to data/processed.

Various versions of model training are carried out in individual notebooks.
Because offsides distributions have a variance > mean and as count data, negative predictions are non-sensical, the negative binomial GLM is utilized although gradient boosting also explored.

1. Home - Baseline NB trained with initial features
2. Home - Transformed features tested
3. Home - Equal weighting and feature reduction tested
4. Home - Gradient Boosting Regressor tested
5. Home - Baseline with reduced features - Core FINAL MODEL to be used
6. Home - Polynomials tested
7. Home - Identity link instead of log tested
8. Home - Zero-Inflated Negative Binomial (ZINB) tested
9. Home - correction adjustment identified from minor systematic bias in residual plots
10. Away - Trained on similar lines to best performing home model (5)
11. Away - correction adj identified

FINAL home and away models identified with NB formulas extracted. Stored in models/predict_offsides as useable functions for testing.

tests directory contains notebooks importing final model functions for inputting test feature values

