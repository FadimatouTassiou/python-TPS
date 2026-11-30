"""Saisies au clavier, contrôlées."""


def saisir_montant(message: str) -> int:
    """Demande un entier et le redemande tant que la saisie n'en est pas un."""
    while True:
        texte = input(message).strip()
        try:
            return int(texte)
        except ValueError:
            print(f"« {texte} » n'est pas un entier. Recommencez.")
