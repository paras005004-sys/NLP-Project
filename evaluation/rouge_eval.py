from rouge_score import rouge_scorer
from rouge_score import scoring


def compute_rouge(references, predictions):
    scorer = rouge_scorer.RougeScorer(
        ["rouge1", "rouge2", "rougeL"],
        use_stemmer=True
    )

    aggregator = scoring.BootstrapAggregator()

    for ref, pred in zip(references, predictions):
        scores = scorer.score(ref, pred)
        aggregator.add_scores(scores)

    result = aggregator.aggregate()

    def fmt(s):
        return {
            "precision": round(s.mid.precision, 4),
            "recall": round(s.mid.recall, 4),
            "f1": round(s.mid.fmeasure, 4),
        }

    return {
        "ROUGE-1": fmt(result["rouge1"]),
        "ROUGE-2": fmt(result["rouge2"]),
        "ROUGE-L": fmt(result["rougeL"]),
    }
