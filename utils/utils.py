import re
import textwrap


def str_method(instance: object) -> str:
    """
    Método que retorna as string do __str__.

    Args:
        instance (Object): instancia da classe que será extraída os atributos.

    Returns:
        str: string formatada contendo todos os atributos da instancia.
    """
    return textwrap.dedent(
        f"{instance.__class__.__name__}:\n\t"
        f"{
            ',\n\t'.join(
                [
                    f'{re.sub("_", "", chave)}={valor}'
                    for chave, valor in instance.__dict__.items()
                ]
            )
        }"
    )
