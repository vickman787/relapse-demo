"""A tiny file server, written for the Relapse demo.

It serves files from one public folder. Nothing else.
"""
import os

PUBLIC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "public")


def serve(name):
    """Return the text of a file in the public folder."""
    path = os.path.join(PUBLIC, name)
    with open(path, encoding="utf-8") as handle:
        return handle.read()
