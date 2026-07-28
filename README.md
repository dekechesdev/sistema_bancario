# Sistema Bancário

## Descrição

Sistema bancário de console desenvolvido em Python aplicando conceitos de Programação Orientada a Objetos. Permite cadastrar pessoas, bancos e contas (corrente e poupança), realizar operações bancárias e persistir os dados em arquivo de texto.

## Funcionalidades

- Cadastro de pessoas
- Cadastro de bancos
- Cadastro de contas corrente e poupança
- Saque
- Depósito
- Simulação de novo mês (taxas ou rendimento)
- Listagem de pessoas e suas contas
- Listagem de bancos e suas contas
- Fechamento de conta
- Verificação de senha
- Persistência de dados em arquivo
- Carregamento automático dos dados ao iniciar
- Validação das entradas do usuário

## Tecnologias

- Python
- Biblioteca padrão (`abc`)

## Estrutura de Classes

- **Pessoa** - dados do titular (nome, sobrenome, idade, CPF) e suas contas.
- **Banco** - dados do banco (nome, CNPJ, número) e suas contas.
- **ContaBancaria** - classe abstrata com titular, banco, número, saldo e senha; define saque, depósito e verificação de senha.
- **ContaCorrente** - herda de ContaBancaria; possui taxas mensais e cobra a taxa no novo mês.
- **ContaPoupanca** - herda de ContaBancaria; possui rendimento, variação e limite de saques mensais.

## Conceitos de POO Aplicados

- Herança (ContaCorrente e ContaPoupanca herdam de ContaBancaria)
- Classe abstrata (ContaBancaria, via `ABC`)
- Encapsulamento com atributos privados/protegidos e getters/setters (`@property` / `@<property>.setter`)
- Métodos de classe (`@classmethod`) para construir objetos via teclado e via arquivo
- Sobrescrita do método `__str__`
- Sobrecarga de comportamento nos métodos (saque/depósito com valor por parâmetro ou por terminal)

## Regras de Negócio

- Número de conta, idade e número do banco devem ser inteiros positivos.
- Saldo, taxas, rendimento e variação não podem ser negativos.
- Valores monetários são exibidos com duas casas decimais, precedidos de R$.
- O saque só é realizado após verificação de senha e se houver saldo suficiente.
- A conta poupança é limitada a 3 saques por mês.
- No novo mês, a conta corrente cobra a taxa mensal e a conta poupança aplica o rendimento e reseta os saques para 3.

## Persistência

- Os dados são salvos no arquivo `dados.txt`, organizado em seções `[PESSOAS]`, `[BANCOS]` e `[CONTAS]`.
- Os campos são separados por ponto e vírgula (`;`).
- Os dados são carregados automaticamente ao iniciar o programa.

## Menu

| Opção | Ação |
|----------|----------|
| 1 | Cadastrar pessoa |
| 2 | Cadastrar banco |
| 3 | Cadastrar conta (poupança/corrente) |
| 4 | Operações (saque, depósito, novo mês) |
| 5 | Listar pessoas |
| 6 | Listar bancos |
| 7 | Fechar conta |
| 8 | Salvar dados |
| 9 | Sair |

## Como Executar

```bash
python sistemaBancario.py
```
