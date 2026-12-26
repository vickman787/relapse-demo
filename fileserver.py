"""A tiny file server, written for the Relapse demo.

It serves files from one public folder. Nothing else.
"""
import os

PUBLIC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "public")


def check_inside(folder, path):
    """Refuse any path that leads outside the folder."""
    folder = os.path.realpath(folder)
    path = os.path.realpath(path)
    if os.path.commonpath([folder, path]) != folder:
        raise ValueError("That file is not in the public folder.")


def _read(path):
    with open(path, encoding="utf-8") as handle:
        return handle.read()


# Serves files from the public folder.
def serve(name):
    """Return the text of a file in the public folder."""
    path = os.path.join(PUBLIC, name)
    check_inside(PUBLIC, path)
    return _read(path)


def list_files():
    """Names of the files in the public folder, sorted."""
    return sorted(os.listdir(PUBLIC))


def file_size(name):
    """Size in bytes of a file in the public folder."""
    path = os.path.join(PUBLIC, name)
    check_inside(PUBLIC, path)
    return os.path.getsize(path)


def serve_upper(name):
    """Return the text of a public file, in capital letters."""
    return serve(name).upper()
