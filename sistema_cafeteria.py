# ====================================================================
# PROJETO: Sistema de Gestão para a Cafeteria Tia Rosa
# Autor: Vitória
# ====================================================================

# Importação da biblioteca 'os' para funcionalidades do sistema, como limpar o console.
import os

# ====================================================================
# DEFINIÇÃO DE VARIÁVEIS GLOBAIS
# ====================================================================

# Dicionário 'produtos' para armazenar o cardápio.
# Cada item possui um ID (chave) e um dicionário com os detalhes do produto.
produtos = {
    "1": {
        "prodnome": "Croissant de Pistache",
        "ingredientes": "Massa folhada, recheio de pistache",
        "preco": 15.50
    },
    "2": {
        "prodnome": "Latte de Caramelo",
        "ingredientes": "Café expresso, leite, xarope de caramelo",
        "preco": 12.90
    },
    "3": {
        "prodnome": "Torta Red Velvet",
        "ingredientes": "Farinha, cacau, corante, recheio de cream cheese",
        "preco": 18.00
    },
    "4": {
        "prodnome": "Pão de Queijo Recheado",
        "ingredientes": "Pão de queijo, recheio de linguiça artesanal",
        "preco": 9.50
    }
}

# Listas para armazenar clientes e pedidos, inicialmente vazias.
clientes = []
pedidos = []

# Variável para controlar a geração de IDs únicos para os pedidos.
proximo_id_pedido = 1

# ====================================================================
# FUNÇÕES DE UTILIDADE
# ====================================================================


def limpar_tela():
    """Limpa o console para uma interface mais organizada."""
    os.system('cls' if os.name == 'nt' else 'clear')


def pausar():
    """Pausa a execução do programa, aguardando a interação do usuário."""
    input("\nPressione Enter para continuar...")

# ====================================================================
# FUNÇÕES DE INTERFACE DO USUÁRIO
# ====================================================================


def menu_principal():
    """
    Exibe o menu principal do sistema e gerencia a navegação.
    Possui validação de entrada para garantir uma opção válida.
    """
    limpar_tela()
    print("========================================")
    print("      SISTEMA DE GESTÃO DA CAFETERIA    ")
    print("========================================")
    print("1. Gerenciar Produtos")
    print("2. Gerenciar Pedidos")
    print("3. Gerenciar Clientes")
    print("4. Sair do Sistema")
    print("----------------------------------------")

    while True:
        try:
            opcao = int(input("Escolha uma opção: "))
            if 1 <= opcao <= 4:
                return opcao
            else:
                print("Opção inválida. Digite um número de 1 a 4.")
        except ValueError:
            print("Entrada inválida. Por favor, digite um número.")

# ====================================================================
# FUNCIONALIDADES DE GESTÃO DE PRODUTOS
# ====================================================================


def menu_produtos():
    """Menu para as operações de gestão de produtos."""
    while True:
        limpar_tela()
        print("========================================")
        print("         GERENCIAR PRODUTOS         ")
        print("========================================")
        print("1. Listar Produtos")
        print("2. Adicionar Novo Produto")
        print("3. Voltar ao Menu Principal")
        print("----------------------------------------")

        try:
            opcao = int(input("Escolha uma opção: "))
            if opcao == 1:
                listar_produtos()
            elif opcao == 2:
                adicionar_produto()
            elif opcao == 3:
                break
            else:
                print("Opção inválida.")
        except ValueError:
            print("Entrada inválida. Digite um número.")
        pausar()


def listar_produtos():
    """Exibe a lista de produtos com seus detalhes."""
    limpar_tela()
    print("========================================")
    print("         LISTA DE PRODUTOS          ")
    print("========================================")
    for codproduto, dados in produtos.items():
        print(
            f"ID: {codproduto} | Nome: {dados['prodnome']:<20} | Preço: R$ {dados['preco']:.2f}")
        print(f"Ingredientes: {dados['ingredientes']}")
    print("----------------------------------------")


def adicionar_produto():
    """Permite adicionar um novo produto ao cardápio."""
    limpar_tela()
    print("========================================")
    print("        ADICIONAR NOVO PRODUTO      ")
    print("========================================")
    novo_id = str(len(produtos) + 1)
    nome = input("Digite o nome do produto: ")
    ingredientes = input("Digite os ingredientes: ")
    while True:
        try:
            preco = float(input("Digite o preço do produto: "))
            if preco > 0:
                break
            else:
                print("O preço deve ser um valor positivo.")
        except ValueError:
            print("Entrada inválida. Por favor, digite um número.")

    produtos[novo_id] = {"prodnome": nome,
                         "ingredientes": ingredientes, "preco": preco}
    print(f"\nProduto '{nome}' adicionado com sucesso!")

# ====================================================================
# FUNCIONALIDADES DE GESTÃO DE PEDIDOS
# ====================================================================


def menu_pedidos():
    """Menu para as operações de pedidos."""
    while True:
        limpar_tela()
        print("========================================")
        print("         GERENCIAR PEDIDOS          ")
        print("========================================")
        print("1. Fazer Novo Pedido")
        print("2. Ver Pedidos Ativos")
        print("3. Voltar ao Menu Principal")
        print("----------------------------------------")

        try:
            opcao = int(input("Escolha uma opção: "))
            if opcao == 1:
                fazer_novo_pedido()
            elif opcao == 2:
                ver_pedidos_ativos()
            elif opcao == 3:
                break
            else:
                print("Opção inválida.")
        except ValueError:
            print("Entrada inválida. Digite um número.")
        pausar()


def fazer_novo_pedido():
    """Cria um novo pedido e adiciona itens."""
    global proximo_id_pedido
    limpar_tela()
    print("========================================")
    print("         FAZER NOVO PEDIDO          ")
    print("========================================")

    novo_pedido = {
        "id": proximo_id_pedido,
        "itens": [],
        "total": 0.0
    }

    while True:
        listar_produtos()
        id_produto = input(
            "Digite o ID do produto para adicionar (ou '0' para finalizar): ")

        if id_produto == '0':
            break

        if id_produto in produtos:
            produto_encontrado = produtos[id_produto]
            novo_pedido['itens'].append(produto_encontrado)
            novo_pedido['total'] += produto_encontrado['preco']
            print(f"'{produto_encontrado['prodnome']}' adicionado ao pedido.")
        else:
            print("ID de produto não encontrado.")

    if novo_pedido['itens']:
        pedidos.append(novo_pedido)
        proximo_id_pedido += 1
        print("\nPedido finalizado com sucesso!")
        print(
            f"ID do Pedido: {novo_pedido['id']} | Total: R$ {novo_pedido['total']:.2f}")
    else:
        print("\nPedido cancelado. Nenhum item foi adicionado.")


def ver_pedidos_ativos():
    """Exibe todos os pedidos em andamento."""
    limpar_tela()
    print("========================================")
    print("          PEDIDOS ATIVOS            ")
    print("========================================")
    if not pedidos:
        print("Nenhum pedido em andamento.")
    else:
        for pedido in pedidos:
            print(f"--- Pedido ID: {pedido['id']} ---")
            print("Itens:")
            for item in pedido['itens']:
                print(f"  - {item['prodnome']} (R$ {item['preco']:.2f})")
            print(f"Total: R$ {pedido['total']:.2f}")
            print("----------------------------------------")

# ====================================================================
# FUNCIONALIDADES DE GESTÃO DE CLIENTES
# ====================================================================


def menu_clientes():
    """Menu para as operações de gestão de clientes."""
    while True:
        limpar_tela()
        print("========================================")
        print("          GERENCIAR CLIENTES        ")
        print("========================================")
        print("1. Cadastrar Novo Cliente")
        print("2. Listar Clientes")
        print("3. Voltar ao Menu Principal")
        print("----------------------------------------")

        try:
            opcao = int(input("Escolha uma opção: "))
            if opcao == 1:
                cadastrar_cliente()
            elif opcao == 2:
                listar_clientes()
            elif opcao == 3:
                break
            else:
                print("Opção inválida.")
        except ValueError:
            print("Entrada inválida. Digite um número.")
        pausar()


def cadastrar_cliente():
    """Permite o cadastro de um novo cliente, incluindo um campo para pontos de fidelidade."""
    limpar_tela()
    print("========================================")
    print("        CADASTRAR NOVO CLIENTE      ")
    print("========================================")
    nome = input("Digite o nome do cliente: ")
    telefone = input("Digite o telefone do cliente: ")

    novo_id = len(clientes) + 1
    novo_cliente = {"id": novo_id, "nome": nome,
                    "telefone": telefone, "pontos": 0}
    clientes.append(novo_cliente)
    print(
        f"\nCliente '{nome}' cadastrado com sucesso. Pontos de fidelidade inicial: 0.")


def listar_clientes():
    """Exibe a lista de clientes cadastrados."""
    limpar_tela()
    print("========================================")
    print("          LISTA DE CLIENTES         ")
    print("========================================")
    if not clientes:
        print("Nenhum cliente cadastrado.")
    else:
        for cliente in clientes:
            print(
                f"ID: {cliente['id']} | Nome: {cliente['nome']:<20} | Telefone: {cliente['telefone']:<15} | Pontos: {cliente['pontos']}")
    print("----------------------------------------")

# ====================================================================
# LOOP PRINCIPAL DE EXECUÇÃO DO PROGRAMA
# ====================================================================


if __name__ == "__main__":
    while True:
        opcao_menu = menu_principal()

        if opcao_menu == 1:
            menu_produtos()
        elif opcao_menu == 2:
            menu_pedidos()
        elif opcao_menu == 3:
            menu_clientes()
        elif opcao_menu == 4:
            limpar_tela()
            print("Sistema encerrado. Obrigado por utilizar!")
            break
