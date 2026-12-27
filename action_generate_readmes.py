"""Refresh documentation from the existing materialised catalogue."""
from working_3mf import designs
from working_trunking_docs import publish_docs


def main(**kwargs):
    kwargs.setdefault("filter","")
    publish_docs(list(designs(**kwargs)),full_catalogue=not kwargs["filter"])


if __name__ == "__main__":
    main()
    import working_showcase
    working_showcase.main()
