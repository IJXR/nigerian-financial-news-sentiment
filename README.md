# Nigerian Financial News Sentiment Analyzer

A transparent, rule-based baseline that scores short financial headlines using a small Nigerian-market vocabulary. It is designed to be inspected and extended, not to represent validated market sentiment.

## Run
Python 3.10+; no third-party dependencies.

```bash
python sentiment.py "CBN rate hike pressures bank shares"
python sentiment.py --csv sample_data/headlines.csv
```

The CSV example is invented for demonstration. The tool prints a label, score, and matched terms for each headline.

## Method
The score is the sum of matching terms in small positive and negative word lists. A short negation window flips the polarity of nearby terms. The label is based on a simple configurable score boundary.

## Limits
This baseline has no Nigerian-language support, financial entity recognition, sarcasm handling, or contextual model. Headlines may omit nuance; terms such as inflation or rate changes can affect sectors differently. It has not been validated against labeled Nigerian news or connected to live sources. Do not use it as investment advice or a trading signal.
