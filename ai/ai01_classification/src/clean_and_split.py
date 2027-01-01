import re
import json
import hashlib
from pathlib import Path
import pandas as pd
from sklearn.model_selection import GroupShuffleSplit

EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b")
PHONE_RE = re.compile(r"\b(?:\+84|0)[35789]\d{8}\b")
URL_RE = re.compile(r"https?://\S+")

def scrub_pii(text: str) -> str:
    if not isinstance(text, str):
        return ""
    text = EMAIL_RE.sub("[EMAIL]", text)
    text = PHONE_RE.sub("[PHONE]", text)
    text = URL_RE.sub("[URL]", text)
    return text.strip()

def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()

def run(input_csv: str, out_dir: str, seed: int = 42):
    out_path = Path(out_dir)
    out_path.mkdir(parents=True, exist_ok=True)
    raw_df = pd.read_csv(input_csv)

    df = pd.DataFrame()
    df["ticket_id"] = raw_df["Ticket ID"].astype(str)
    df["group_id"] = raw_df["Customer Email"].fillna(raw_df["Ticket ID"].astype(str)).astype(str)
    df["title"] = raw_df["Ticket Subject"].fillna("").apply(scrub_pii)
    df["body"] = [
        scrub_pii(str(desc).replace("{product_purchased}", str(prod)))
        for desc, prod in zip(raw_df["Ticket Description"].fillna(""), raw_df["Product Purchased"].fillna(""))
    ]
    df["labels"] = raw_df["Ticket Type"].fillna("Unknown").astype(str).str.strip()
    df["priority"] = raw_df["Ticket Priority"].fillna("Unknown").astype(str).str.strip()

    # 70% train, 30% temp (group by Customer Email de chong ro ri)
    gss1 = GroupShuffleSplit(n_splits=1, test_size=0.30, random_state=seed)
    train_idx, temp_idx = next(gss1.split(df, groups=df["group_id"]))
    train_df, temp_df = df.iloc[train_idx].copy(), df.iloc[temp_idx].copy()

    # 15% val, 15% test
    gss2 = GroupShuffleSplit(n_splits=1, test_size=0.50, random_state=seed)
    val_idx, test_idx = next(gss2.split(temp_df, groups=temp_df["group_id"]))
    val_df, test_df = temp_df.iloc[val_idx].copy(), temp_df.iloc[test_idx].copy()

    train_df.to_csv(out_path / "train.csv", index=False)
    val_df.to_csv(out_path / "val.csv", index=False)
    test_df.to_csv(out_path / "test.csv", index=False)

    checksum = sha256_file(Path(input_csv))
    split_ids = {
        "train": train_df["ticket_id"].tolist(),
        "val": val_df["ticket_id"].tolist(),
        "test": test_df["ticket_id"].tolist(),
        "counts": {"total": len(df), "train": len(train_df), "val": len(val_df), "test": len(test_df)},
        "source_checksum_sha256": checksum,
    }
    (out_path / "split_ids.json").write_text(json.dumps(split_ids, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Done: total={len(df)}, train={len(train_df)}, val={len(val_df)}, test={len(test_df)}")
    print(f"SHA256: {checksum}")

if __name__ == "__main__":
    run("ai/ai01_classification/data/tickets_real.csv", "ai/ai01_classification/data/processed")
