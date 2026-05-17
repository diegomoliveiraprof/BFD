def progressao_aritmetica_iterativa(a1, r, n):
    """
    Gera uma progressão aritmética usando um loop.

    Args:
        primeiro_termo: O primeiro termo da PA.
        razao: A razão da PA.
        numero_termos: O número de termos a serem gerados.

    Returns:
        Uma lista contendo a progressão aritmética.
    """
    pa = list()
    termoAtual = a1
    for i in range(n):
        pa.append(termoAtual)
        termoAtual += r
    return pa

def somaPa(a1, r, n):

  soma = 0
  termo = a1
  for _ in range(n):
    soma += termo
    termo += r
  return soma

# Exemplo de uso
a1 = 2
r = 3
n = 5

pa = progressao_aritmetica_iterativa(a1, r, n)
soma = somaPa(a1, r, n)

print(f"PA: {pa}")
print(f"Soma (iterativa): {soma}")