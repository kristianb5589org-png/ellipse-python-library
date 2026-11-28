import random
import sys


def _set_hook(hook):
    sys.displayhook = hook


def ellipse(label):
    _set_hook(lambda v: print(label) if v is ... else (print(repr(v)) if v is not None else None))
    print("The text for the ... command has been changed.")


def reset():
    _set_hook(sys.__displayhook__)
    print("The ... command has been reset to default.")


def cycle(*labels):
    if not labels:
        raise ValueError("Provide at least one label.")
    index = 0

    def hook(v):
        nonlocal index
        if v is ...:
            print(labels[index % len(labels)])
            index += 1
        elif v is not None:
            print(repr(v))

    _set_hook(hook)
    print("Cycling mode enabled for ... command.")


def random_label(*labels):
    if not labels:
        raise ValueError("Provide at least one label.")

    def hook(v):
        if v is ...:
            print(random.choice(labels))
        elif v is not None:
            print(repr(v))

    _set_hook(hook)
    print("Random label mode enabled for ... command.")


def counter(prefix="Count: "):
    count = 0

    def hook(v):
        nonlocal count
        if v is ...:
            count += 1
            print(f"{prefix}{count}")
        elif v is not None:
            print(repr(v))

    _set_hook(hook)
    print("Counter mode enabled for ... command.")