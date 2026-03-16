import os
import json
import datetime

NOME_VENDEDOR = "Pedro"
DIAS_UTEIS = 24

def primeira_execucao(historico):
    meta = float(input("Digite a meta deste mês: "))
    valor_retroativo = float(input("Total vendido até hoje: "))
    dias_retroativos = int(input("Quantos dias você já trabalhou: "))

    historico["meta"] = meta
    historico["dias_retroativos"] = dias_retroativos
    nova_venda = {"data": str(datetime.date.today()), "valor":valor_retroativo, "retroativo":True}
    historico["vendas"].append(nova_venda)
    salvar_vendas(historico)

def carregar_vendas():
  try:
    with open("vendas.json", "r") as arquivo:
      return json.load(arquivo)
  except FileNotFoundError:
    return{"vendas":[]}

def registrar_venda():
  nova_venda = {"data": str(datetime.date.today()), "valor":float(input("Quantidade vendida hoje:"))}
  historico = carregar_vendas()
  historico["vendas"].append(nova_venda)
  salvar_vendas(historico)

def salvar_vendas(historico):
  with open("vendas.json", "w") as arquivo:
    json.dump(historico, arquivo, indent=4)

def exibir_resumo():
  historico = carregar_vendas()
  meta = historico["meta"]
  total_vendido = sum(venda["valor"] for venda in historico["vendas"])
  dias_trabalhados = len(set(
    venda["data"] for venda in historico["vendas"]
    if not venda.get("retroativo", False)    # ignora as retroativas
)) + historico["dias_retroativos"]
  media_diaria_ideal = meta / DIAS_UTEIS
  media_atual = total_vendido / dias_trabalhados
  distancia_meta = meta - total_vendido
  dias_restantes = DIAS_UTEIS - dias_trabalhados
  superavit = 0

  if dias_restantes > 0:
    nova_meta_diaria = distancia_meta / dias_restantes
  else:
    nova_meta_diaria = 0

  if total_vendido >= meta:
    comissao = total_vendido * 0.04
    superavit = abs(distancia_meta)
    nova_meta_diaria = 0
    distancia_meta = 0
  else:
    comissao = 0
  
  print(f"""
  ====== RESUMO - {NOME_VENDEDOR} ======
  Total vendido    : R$ {total_vendido:.2f}
  Dias trabalhados : {dias_trabalhados}
  Média ideal/dia  : R$ {media_diaria_ideal:.2f}
  Média atual/dia  : R$ {media_atual:.2f}
  Distância da meta: R$ {distancia_meta:.2f}
  Nova meta diária : R$ {nova_meta_diaria:.2f}
  Superavit        : R$ {superavit:.2f}
  Comissão         : R$ {comissao:.2f}
  ==============================
  """)

def corrigir_dados():
  historico = carregar_vendas()
  print("Opções:")
  print("1 - corrigir dias retroativos")
  print("2 - corrigir meta")
  print("3 - voltar")
  escolha = input("Digite uma opção: ")

  if escolha == "1":
    print(historico["dias_retroativos"])
    novo_valor = int(input("Digite o novo valor: "))
    historico["dias_retroativos"] = novo_valor
    salvar_vendas(historico)
  elif escolha == "2":
    print(historico["meta"])  
    nova_meta = float(input("Digite a nova meta: "))
    historico["meta"] = nova_meta
    salvar_vendas(historico)
  elif escolha == "3":
    return

def main():
    historico = carregar_vendas()
    if len(historico["vendas"]) == 0:
      primeira_execucao(historico)
    while True:
        print("1 - Registrar venda")
        print("2 - Ver resumo")
        print("3 - Corrigir dados")
        print("4 - Sair")

        escolha = input("Digite uma opção: ")

        if escolha == "1":
            registrar_venda()
        elif escolha == "2":
            exibir_resumo()
        elif escolha == "3":
            corrigir_dados()
        elif escolha == "4":
            break

if __name__ == "__main__":
    main()

    


