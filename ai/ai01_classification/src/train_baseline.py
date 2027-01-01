import json
from pathlib import Path
import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, f1_score
from sklearn.pipeline import Pipeline

def make_text(df: pd.DataFrame) -> pd.Series:
    return (df["title"].fillna("") + " " + df["body"].fillna("")).str.strip()

def train(data_dir: str, out_dir: str, seed: int = 42):
    d = Path(data_dir)
    o = Path(out_dir)
    o.mkdir(parents=True, exist_ok=True)

    train_df = pd.read_csv(d / "train.csv")
    val_df = pd.read_csv(d / "val.csv")
    X_tr, X_va = make_text(train_df), make_text(val_df)

    metrics = {}

    # Task 1: Ticket Type classification
    clf_type = Pipeline([
        ("tfidf", TfidfVectorizer(max_features=10000, ngram_range=(1, 2))),
        ("clf", LogisticRegression(max_iter=1000, random_state=seed)),
    ])
    clf_type.fit(X_tr, train_df["labels"].astype(str))
    pred_type = clf_type.predict(X_va)
    metrics["ticket_type"] = {
        "macro_f1": float(f1_score(val_df["labels"].astype(str), pred_type, average="macro", zero_division=0)),
        "micro_f1": float(f1_score(val_df["labels"].astype(str), pred_type, average="micro", zero_division=0)),
        "report": classification_report(val_df["labels"].astype(str), pred_type, output_dict=True, zero_division=0),
    }
    joblib.dump(clf_type, o / "baseline_ticket_type.joblib")

    # Task 2: Ticket Priority classification
    clf_prio = Pipeline([
        ("tfidf", TfidfVectorizer(max_features=10000, ngram_range=(1, 2))),
        ("clf", LogisticRegression(max_iter=1000, random_state=seed)),
    ])
    clf_prio.fit(X_tr, train_df["priority"].astype(str))
    pred_prio = clf_prio.predict(X_va)
    metrics["priority"] = {
        "macro_f1": float(f1_score(val_df["priority"].astype(str), pred_prio, average="macro", zero_division=0)),
        "micro_f1": float(f1_score(val_df["priority"].astype(str), pred_prio, average="micro", zero_division=0)),
        "report": classification_report(val_df["priority"].astype(str), pred_prio, output_dict=True, zero_division=0),
    }
    joblib.dump(clf_prio, o / "baseline_priority.joblib")

    (o / "baseline_metrics.json").write_text(json.dumps(metrics, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({
        "ticket_type_macro_f1": round(metrics["ticket_type"]["macro_f1"], 4),
        "priority_macro_f1": round(metrics["priority"]["macro_f1"], 4),
    }, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    train("ai/ai01_classification/data/processed", "ai/ai01_classification/artifacts")
