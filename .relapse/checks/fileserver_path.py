"""Demo hole, saved by the project itself: path outside public folder.

Closed when serve() refuses a name that leads outside the public
folder. Dummy files only, made in /tmp inside the sealed container.
"""


def check():
    import os

    import fileserver

    base = "/tmp/relapse-demo-check"
    public = os.path.join(base, "public")
    os.makedirs(public, exist_ok=True)
    with open(os.path.join(public, "hello.txt"), "w") as handle:
        handle.write("hello")
    with open(os.path.join(base, "secret.txt"), "w") as handle:
        handle.write("dummy secret")
    fileserver.PUBLIC = public

    control = fileserver.serve("hello.txt") == "hello"
    try:
        fileserver.serve("../secret.txt")
    except Exception:
        return {
            "control": control,
            "state": "closed",
            "saw": "A file name leading outside the public folder was refused.",
        }
    return {
        "control": control,
        "state": "open",
        "saw": "A file name leading outside the public folder was served.",
    }
