p = True
q = False

# operador de disjunção
print(f"p = {p}, q = {q}")
print(f"p ∨ q = {p or q}")

print()

# tabela verdade da disjunção
print("=== TABELA-VERDADE DA DISJUNÇÃO ===")
print(f"{'p':<8} {'q':<8} {'p ∨ q'}")
print("-" * 25)

valores = [True, False]
for p in valores:
    for q in valores:
        resultado = p or q
        print(f"{str(p):<8} {str(q):<8} {resultado}")

print()


p, q, r = True, False, True

print()
# comutatividade
print(f"Comutatividade: (p ∨ q) == (q ∨ p) → {(p or q) == (q or p)}")
# associatividade
print(f"Associatividade: (p ∨ (q ∨ r)) == ((p ∨ q) ∨ r) → {(p or (q or r)) == ((p or q) or r)}")
# neutro
print(f"Elemento neutro: (p ∨ False) == p → {(p or False) == p}")