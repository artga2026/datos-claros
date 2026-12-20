import argparse, json, sys
from pathlib import Path
from .core import profile_csv, render_markdown

def main(argv=None):
    p = argparse.ArgumentParser(prog="datos-claros",
        description="Perfil de un CSV en una página: tipos, nulos, duplicados, rangos, outliers.")
    p.add_argument("csv", help="archivo CSV a perfilar")
    p.add_argument("--json", action="store_true", help="salida JSON")
    a = p.parse_args(argv)
    r = profile_csv(Path(a.csv).read_text(encoding="utf-8"))
    print(json.dumps(r, ensure_ascii=False, indent=2) if a.json else render_markdown(r))
    return 0

if __name__ == "__main__":
    sys.exit(main())
