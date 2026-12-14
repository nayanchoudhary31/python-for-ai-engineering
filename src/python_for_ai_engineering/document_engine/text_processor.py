def normalize_document_name(name: str) -> str:
    return name.strip().lower()


def clean_text(text: str) -> str:
    return " ".join(text.split())


def count_words(text: str) -> int:
    return len(text.split())


def normalize_tags(tags: list[str]) -> list[str]:

    noramlize_tags: set[str] = set()

    for tag in tags:
        noramlize_tag = tag.strip().lower()

        if not noramlize_tag:
            continue

        noramlize_tags.add(noramlize_tag)

    return sorted(noramlize_tags)
