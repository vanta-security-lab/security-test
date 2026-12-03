"""Synthetic source for the Vanta CodeQL acceptance test."""

def normalized_repository_name(owner: str, repository: str) -> str:
    return f"{owner.casefold()}/{repository.casefold()}"
