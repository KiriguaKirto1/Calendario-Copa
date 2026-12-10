from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.validators import validate_matches_payload


def main() -> int:
    path = ROOT / "data" / "dados_copa.json"
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERRO: nao foi possivel ler {path}: {exc}")
        return 1

    ok, errors = validate_matches_payload(payload)
    if not ok:
        print("ERRO: dados invalidos")
        for error in errors:
            print(f"- {error}")
        return 1

    partidas = payload["partidas"]
    print(f"OK: {len(partidas)} partidas validadas em {path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
