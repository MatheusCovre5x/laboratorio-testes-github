"""
Módulo de Checkout do E-Commerce
Responsável pelo cálculo de valores finais, cupons e taxas de frete.
"""

CUPONS_ATIVOS = {
    "VERAO10": 0.10,   # 10% de desconto no subtotal
    "FESTA20": 0.20,   # 20% de desconto no subtotal
}
CUPONS_EXPIRADOS = {"INVERNO20"}

LIMITE_FRETE_GRATIS = 200.0
FRETE_FIXO = 20.0


def calcular_valor_final(valor_compra: float, cupom: str = None, e_vip: bool = False) -> float:
    """
    Calcula o valor final da compra considerando regras de desconto e frete:

    - Cupom 'VERAO10': 10% de desconto no subtotal dos produtos.
    - Cupom 'FESTA20': 20% de desconto no subtotal dos produtos.
    - Cupom 'BLACK30': 30% de desconto no subtotal dos produtos (Black Friday).
    - Cupons inativos/expirados ('INVERNO20') ou inválidos: lançam ValueError.
    - Frete Grátis: subtotal (após desconto) >= R$ 200,00 ou cliente VIP.
    - Frete Padrão: R$ 20,00 para os demais casos.
    """
    if valor_compra <= 0:
        raise ValueError("O valor da compra deve ser maior que zero.")

    desconto = 0.0
    if cupom:
        cupom_limpo = cupom.strip().upper()
        if cupom_limpo in CUPONS_ATIVOS:
            desconto = CUPONS_ATIVOS[cupom_limpo]
        elif cupom_limpo == "BLACK30":
            desconto = 0.30
        elif cupom_limpo in CUPONS_EXPIRADOS:
            raise ValueError("O cupom informado esta expirado.")
        else:
            raise ValueError("Cupom invalido.")

    # Arredonda em centavos antes de comparar com o limite do frete
    valor_com_desconto = round(valor_compra * (1 - desconto), 2)

    # Regra de Frete
    if e_vip or valor_com_desconto >= LIMITE_FRETE_GRATIS:
        frete = 0.0
    else:
        frete = FRETE_FIXO

    return round(valor_com_desconto + frete, 2)
