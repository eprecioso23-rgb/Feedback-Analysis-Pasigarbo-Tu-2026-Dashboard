# Data Dictionary

Complete this document using the exact column names in the approved survey export.

| Field / column | Description | Data type | Allowed values / scale | Used in analysis? |
|---|---|---|---|---|
| Response timestamp | Time the form was submitted | Datetime | Date and time | Usually no |
| Participant category | Respondent type | Categorical | Use survey choices | Profile only |
| Event edition | Pasigarbo edition | Categorical | Use survey choices | Filter/grouping |
| Activities attended | Activities selected by respondent | Multi-select/text | Use survey choices | Descriptive analysis |
| Days attended | Number/range of event days attended | Categorical/ordinal | Use survey choices | Profile/filter |
| Satisfaction items | Participant rating for each service/event aspect | Numeric/ordinal | 1–5 | Candidate K-Means inputs |
| Problems encountered | Whether respondent experienced a problem | Categorical | Yes/No | Descriptive analysis |
| Improvement areas | Selected areas for improvement | Multi-select/text | Use survey choices | Descriptive analysis |
| Recommendation | Likelihood/willingness to recommend | Categorical | Exact survey choices | Outcome summary |

## Important
- Replace these general labels with the exact Google Forms column headings.
- Document how multi-select answers are split into individual categories.
- Record missing-value handling and any recoding of response values.
- Do not include names, email addresses, student numbers, or other identifiers in a public copy.
