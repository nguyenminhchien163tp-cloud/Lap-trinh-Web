import json
from pathlib import Path
import pandas as pd

def audit(data_dir: str, out_file: str):
    d = Path(data_dir)
    train = pd.read_csv(d / "train.csv")
    val = pd.read_csv(d / "val.csv")
    test = pd.read_csv(d / "test.csv")

    def group_set(df):
        return set(df["group_id"].astype(str))

    g_tr, g_va, g_te = group_set(train), group_set(val), group_set(test)

    report = {
        "counts": {"train": len(train), "val": len(val), "test": len(test)},
        "group_leakage_overlap": {
            "train_val": len(g_tr & g_va),
            "train_test": len(g_tr & g_te),
            "val_test": len(g_va & g_te),
        },
        "label_distribution": {
            split: df["labels"].value_counts(dropna=False).to_dict()
            for split, df in (("train", train), ("val", val), ("test", test))
        },
        "priority_distribution": {
            split: df["priority"].value_counts(dropna=False).to_dict()
            for split, df in (("train", train), ("val", val), ("test", test))
        },
    }

    Path(out_file).parent.mkdir(parents=True, exist_ok=True)
    Path(out_file).write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(report, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    audit("ai/ai01_classification/data/processed", "ai/ai01_classification/artifacts/audit_report.json")
