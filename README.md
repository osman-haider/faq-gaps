# faq-gaps

I did not find a LibAnswers feature that groups patron questions no FAQ covers, so staff know what to write next.

## Run
Python 3.10+, no packages.

```
python faqgaps.py sample/questions.csv sample/faqs.csv
python -m unittest
```

## Limits
Word matching (TF-IDF), so it misses paraphrases: in the sample, "open on Saturday" is not linked to the opening hours FAQ. Thresholds are untuned. Made-up data only.

Not affiliated with Springshare.
