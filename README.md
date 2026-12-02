# Pasigarbo sa ADSSU Participant Experience Dashboard

An interactive decision-support dashboard for exploring participant feedback and satisfaction from Pasigarbo sa ADSSU. The planned analytics include descriptive statistics, visualizations, and K-Means clustering.

> **Project status:** Capstone 1 prototype / development. Do not present unimplemented features as completed.
>
> **Data status:** The current preliminary survey contains 14 responses. K-Means results must remain marked as pending until a sufficiently large, cleaned dataset is available and the analysis has been run.

## Objectives
- Summarize participant profiles and event participation.
- Analyze satisfaction ratings across event aspects.
- Identify recurring concerns and improvement areas.
- Apply K-Means clustering to suitable numeric rating variables after data preparation.
- Present findings and decision-support information to authorized event decision-makers.

## Planned technology
- Python
- Pandas and NumPy
- Scikit-learn
- Streamlit
- Plotly
- Git and GitHub

## Repository structure
```text
.
├── app.py
├── requirements.txt
├── .gitignore
├── README.md
├── data/
│   ├── sample/       # Only synthetic or approved, anonymized examples
│   └── processed/    # Local generated data; do not commit private records
├── docs/
│   ├── DATA_DICTIONARY.md
│   ├── METHODOLOGY.md
│   ├── PRIVACY_AND_ETHICS.md
│   └── USER_GUIDE.md
└── src/
    ├── data_cleaning.py
    ├── analysis.py
    └── clustering.py
```

## Setup
1. Install Python 3.10 or later.
2. Clone this repository.
3. Create and activate a virtual environment.
4. Install packages:
   ```bash
   pip install -r requirements.txt
   ```
5. Start the app after `app.py` has been implemented:
   ```bash
   streamlit run app.py
   ```

## Data handling
Do not upload names, email addresses, student numbers, phone numbers, raw Google Forms exports, or other identifying information to a public repository. Use synthetic data for demonstrations or an approved anonymized/aggregated dataset. Keep private source data outside GitHub and document who is authorized to access it.

## Current limitations
- Current preliminary dataset: 14 responses.
- Descriptive results are preliminary and should not be generalized to all participants.
- K-Means clustering is not yet reported as completed.
- Dashboard figures must be refreshed from the final approved dataset before presentation.

## Team
Add the researchers' names, adviser, program, and institution here only if appropriate for the repository's visibility.
