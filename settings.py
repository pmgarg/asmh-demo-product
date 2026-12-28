import os


def port():
    """The declared setting PORT."""
    return int(os.environ.get("PORT", "8080"))


def name():
    return "UP"
