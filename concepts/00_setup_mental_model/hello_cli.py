#!/usr/bin/env python3

"""Tiny CLI for quick design-pattern recall practice."""

PATTERN_HINTS = {
    "strategy": "Swap algorithm behavior at runtime without changing caller code.",
    "observer": "Notify subscribers when state/events change.",
    "factory-method": "Create objects via an interface, not direct constructors.",
    "decorator": "Add behavior dynamically by wrapping objects.",
    "state": "Change object behavior when internal state changes.",
}


def main() -> None:
    print("Design Pattern Quick Recall")
    print("Available:", ", ".join(PATTERN_HINTS.keys()))
    pattern = input("Pick one pattern: ").strip().lower()

    if pattern in PATTERN_HINTS:
        print(f"Hint: {PATTERN_HINTS[pattern]}")
        print("Quick check: What problem does this pattern solve in your codebase?")
    else:
        print("Pattern not in starter list. Add it when you study the next session.")


if __name__ == "__main__":
    main()
