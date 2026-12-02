# Data Analysis Methodology

## 1. Data source
Describe the participant survey, event edition(s), collection dates, recruitment method, and approved respondent group. State the actual number of valid responses after collection and cleaning.

## 2. Data preparation
1. Keep a protected copy of the original export outside the public repository.
2. Remove direct identifiers before analysis.
3. Check duplicate submissions and invalid or incomplete records using adviser-approved rules.
4. Standardize column names and response labels.
5. Convert 1–5 rating responses to numeric values.
6. Handle missing values transparently and document each decision.
7. Encode categorical variables only when required by the selected analysis.

## 3. Descriptive analysis
Calculate valid response counts, percentages, rating frequencies, means where appropriate, and summaries of reported problems and suggested improvements.

## 4. K-Means clustering
- Use suitable numeric satisfaction-rating variables as candidate features.
- Standardize the selected features before clustering.
- Test a reasonable range of cluster counts (for example, k=2 to k=6), subject to dataset size and data quality.
- Compare candidate solutions using the Silhouette Score and practical interpretability.
- Describe each cluster using its rating profile and size.
- Do not assign labels such as “highly satisfied” until the cluster profiles support those interpretations.

## 5. Evaluation and limitations
Report the number of usable records, missing data, selected features, chosen k, evaluation scores, and limitations. A small preliminary sample (such as 14 responses) is not enough to make strong claims about stable participant segments. Treat early descriptive results as preliminary and obtain adviser approval for the sampling target and analysis plan.
