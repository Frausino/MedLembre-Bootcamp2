"""Interface de linha de comando do MedLembre."""
 
import argparse
import io
import sys
from pathlib import Path
 
from medlembre import __version__
from medlembre import core, storage
 
# Garante saida UTF-8 no Windows (cp1252 nao suporta emojis/caracteres especiais)
if sys.stdout.encoding and sys.stdout.encoding.lower() not in ("utf-8", "utf8"):
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
if sys.stderr.encoding and sys.stderr.encoding.lower() not in ("utf-8", "utf8"):
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")
 
 
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="medlembre",
        description="MedLembre - Controle de medicamentos e horarios.",
    )
    parser.add_argument(
        "--version", action="version", version=f"%(prog)s {__version__}"
    )
    parser.add_argument(
        "--data",
        metavar="FILE",
        type=Path,
        default=storage.DEFAULT_FILE,
        help="Arquivo de dados (padrao: ~/.medlembre_data.json)",
    )
 
    subparsers = parser.add_subparsers(dest="command", required=True)
 
    # add
    add_p = subparsers.add_parser("add", help="Adicionar medicamento")
    add_p.add_argument("name", help="Nome do medicamento")
    add_p.add_argument("dosage", help='Dosagem (ex: "1 comprimido")')
    add_p.add_argument(
        "times",
        nargs="+",
        metavar="HH:MM",
        help="Horarios de administracao",
    )
 
    # list
    subparsers.add_parser("list", help="Listar medicamentos cadastrados")
 
    # remove
    rm_p = subparsers.add_parser("remove", help="Remover medicamento pelo ID")
    rm_p.add_argument("id", type=int, help="ID do medicamento")
 
    # check
    chk_p = subparsers.add_parser("check", help="Ver medicamentos do horario atual")
    chk_p.add_argument(
        "--time",
        metavar="HH:MM",
        default=None,
        help="Horario a consultar (padrao: agora)",
    )
 
    return parser
 
 
def cmd_add(args: argparse.Namespace) -> int:
    meds = storage.load(args.data)
    try:
        med = core.add_medication(meds, args.name, args.dosage, args.times)
        storage.save(meds, args.data)
        print(
            f"[OK] Medicamento adicionado (ID {med['id']}): "
            f"{med['name']} - {med['dosage']} as {', '.join(med['times'])}"
        )
    except ValueError as e:
        print(f"[ERRO] {e}", file=sys.stderr)
        return 1
    return 0
 
 
def cmd_list(args: argparse.Namespace) -> int:
    meds = storage.load(args.data)
    if not meds:
        print("Nenhum medicamento cadastrado.")
        return 0
    print(f"{'ID':<5} {'Nome':<25} {'Dosagem':<20} {'Horarios'}")
    print("-" * 65)
    for m in meds:
        print(f"{m['id']:<5} {m['name']:<25} {m['dosage']:<20} {', '.join(m['times'])}")
    return 0
 
 
def cmd_remove(args: argparse.Namespace) -> int:
    meds = storage.load(args.data)
    try:
        removed = core.remove_medication(meds, args.id)
        storage.save(meds, args.data)
        print(f"[REMOVIDO] {removed['name']} (ID {removed['id']})")
    except ValueError as e:
        print(f"[ERRO] {e}", file=sys.stderr)
        return 1
    return 0
 
 
def cmd_check(args: argparse.Namespace) -> int:
    meds = storage.load(args.data)
    due = core.get_due_now(meds, args.time)
    label = args.time or "agora"
    if not due:
        print(f"Nenhum medicamento agendado para {label}.")
        return 0
    print(f"Medicamentos para {label}:")
    for m in due:
        print(f"  - {m['name']} - {m['dosage']}")
    return 0
 
 
COMMANDS = {
    "add": cmd_add,
    "list": cmd_list,
    "remove": cmd_remove,
    "check": cmd_check,
}
 
 
def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    sys.exit(COMMANDS[args.command](args))
 
 
if __name__ == "__main__":
    main()