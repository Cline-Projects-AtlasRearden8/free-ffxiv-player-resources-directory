"""CLI entry point for the Freebies FFXIV resources directory."""

import sys
import argparse


def list_categories():
    """List all available resource categories."""
    categories = [
        "crafting-macros",
        "gear-trackers",
        "vent-charts",
        "party-finding",
    ]
    for cat in categories:
        print(f"  - {cat}")


def show_category(category):
    """Display resources for a given category."""
    import pathlib
    base = pathlib.Path(__file__).parent / category
    if not base.exists():
        print(f"Category '{category}' not found.")
        return
    files = sorted(base.rglob("*"))
    if not files:
        print(f"No resources in category '{category}'.")
        return
    for f in files:
        if f.is_file():
            print(f"  {f.relative_to(base)}")


def main():
    parser = argparse.ArgumentParser(
        description="Freebies: Offline FFXIV Player Resources directory"
    )
    subparsers = parser.add_subparsers(dest="command")

    subparsers.add_parser("list-categories", help="List all available resource categories")
    show_parser = subparsers.add_parser("show", help="Show resources in a category")
    show_parser.add_argument("category", help="Category name: crafting-macros, gear-trackers, vent-charts, party-finding")

    args = parser.parse_args()

    if args.command == "list-categories":
        list_categories()
    elif args.command == "show":
        show_category(args.category)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()