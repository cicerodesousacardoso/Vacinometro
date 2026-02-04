"""scripts/prepare_data.py
Ferramentas simples de preparação/concatenação de CSVs usadas pelo Vacinômetro.

Uso:
    python scripts/prepare_data.py --out data/processed

Cria arquivos combinados em `data/processed/` sem alterar os CSVs originais.
"""
from pathlib import Path
import pandas as pd
import logging
import argparse

LOG = logging.getLogger("prepare_data")

ENCODINGS = ["utf-8", "latin1", "iso-8859-1", "utf-16"]


def discover_csv_files(folder: Path):
    if not folder.exists():
        return []
    return sorted(folder.rglob("*.csv"))


def read_csv_with_encodings(path: Path):
    for enc in ENCODINGS:
        try:
            df = pd.read_csv(path, encoding=enc)
            return df
        except Exception:
            continue
    LOG.warning("Não foi possível ler %s com encodings padrão", path)
    return None


def concat_csvs(file_paths):
    frames = []
    for p in file_paths:
        df = read_csv_with_encodings(p)
        if df is None:
            continue
        # adicionar metadados úteis
        try:
            year = int(p.stem)
        except Exception:
            year = None
        df["__source_file"] = str(p.relative_to(Path.cwd()))
        df["__year"] = year
        frames.append(df)
    if not frames:
        return None
    return pd.concat(frames, ignore_index=True)


def save_processed(df: pd.DataFrame, out_path: Path):
    out_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out_path, index=False)
    LOG.info("Saved %s (rows=%d)", out_path, len(df))


def prepare_imunobiologicos(root: Path, out_dir: Path):
    folder = root / "Imunobiológicos"
    files = discover_csv_files(folder)
    if not files:
        LOG.warning("Nenhum CSV encontrado em %s", folder)
        return
    df = concat_csvs(files)
    if df is not None:
        save_processed(df, out_dir / "imunobiologicos_combined.csv")


def prepare_faixa_etaria(root: Path, out_dir: Path):
    base = root / "Faixa Etária"
    if not base.exists():
        LOG.warning("Diretório %s não existe", base)
        return
    for vaccine_dir in sorted(base.iterdir()):
        if not vaccine_dir.is_dir():
            continue
        files = discover_csv_files(vaccine_dir)
        if not files:
            continue
        df = concat_csvs(files)
        if df is not None:
            # slugify nome da vacina para arquivo
            slug = vaccine_dir.name.replace(" ", "_").replace("/", "_")
            out_file = out_dir / f"faixa_{slug}_combined.csv"
            save_processed(df, out_file)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".", help="Raiz do repositório (onde estão Imunobiológicos/ e Faixa Etária/)")
    parser.add_argument("--out", default="data/processed", help="Pasta de saída para arquivos processados")
    args = parser.parse_args()

    logging.basicConfig(level=logging.INFO)
    root = Path(args.root)
    out = Path(args.out)

    prepare_imunobiologicos(root, out)
    prepare_faixa_etaria(root, out)


if __name__ == "__main__":
    main()
