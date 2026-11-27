# 
# COMPASS — Intelligent Learning Recommendation Engine

Day 11 of the 60-Day End-of-Year Project Marathon.

COMPASS is a content-based recommendation application that
personalises learning-resource discovery using a user's interests,
skill level and learning goals.

## Features

- Curated learning-resource catalogue.
- Personalised recommendation feed.
- User interest and skill-level preferences.
- TF-IDF text vectorisation.
- NumPy-based cosine similarity.
- Similar-resource discovery.
- Recommendation score comparison.
- Catalogue search and filtering.
- Category and level analysis.
- CSV catalogue export.

## Technology Stack

- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- Regular expressions
- TF-IDF
- Cosine similarity

## Installation — Windows / PowerShell

Create a virtual environment:

    py -3.10 -m venv .venv

Activate it:

    .\.venv\Scripts\Activate.ps1

If PowerShell blocks activation:

    Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
    .\.venv\Scripts\Activate.ps1

Upgrade pip:

    python -m pip install --upgrade pip --timeout 600 --retries 10

Install dependencies:

    python -m pip install -r requirements.txt --no-cache-dir --timeout 600 --retries 10

Run the application:

    streamlit run app.py

## Getting Started

1. Launch COMPASS.
2. Select your interests in the sidebar.
3. Choose your current skill level.
4. Enter your learning goal.
5. Explore the personalised Discover feed.
6. Open Similar Resources to compare related topics.
7. Browse the full Catalogue.
8. Export the catalogue if needed.

## Recommendation Method

The application creates text documents from resource titles,
categories, skill levels, skills and descriptions.

It then:

1. Tokenises the documents.
2. Calculates term frequency.
3. Calculates inverse document frequency.
4. Creates normalised TF-IDF vectors.
5. Converts the user's preferences into a query vector.
6. Calculates cosine similarity.
7. Applies small skill-level and rating adjustments.
8. Ranks the recommendations.

## Ranking Formula

Score = 0.82 × Similarity
      + 0.13 × Level Match
      + 0.05 × Rating Signal

These weights are demonstration settings.

## Dependencies

The project does not require:

- SciPy
- scikit-learn
- TensorFlow
- PyTorch

TF-IDF and cosine similarity are implemented with NumPy.

## Limitations

- The catalogue is a curated synthetic demonstration.
- Ratings are illustrative.
- The engine does not use collaborative filtering.
- It does not learn from clicks or user behaviour.
- Recommendation quality depends on the catalogue text
  and the user's entered preferences.
