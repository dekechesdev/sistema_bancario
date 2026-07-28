from abc import ABC, abstractmethod

class Pessoa:
    def __init__(self, nome: str, sobrenome: str, idade: int, cpf: str):
        self.nome = nome
        self.sobrenome = sobrenome
        self.idade = idade
        self.__cpf = cpf
        self.__contasBancarias = []

    @property
    def cpf(self):
        return self.__cpf
    
    @cpf.setter
    def cpf(self, novo_cpf):
        self.__cpf = novo_cpf
    
    @property
    def contasBancarias(self):
        return self.__contasBancarias

    @contasBancarias.setter
    def contasBancarias(self, novo_contasBancarias):
        self.__contasBancarias = novo_contasBancarias
    
    def info_pessoa(self):
        print("---- Informações Pessoais ----")
        print(f"Nome completo: {self.nome} {self.sobrenome}")
        print(f"Idade: {self.idade} anos")
        print(f"CPF: {self.cpf}")

    def info_contas(self):
        for conta in self.__contasBancarias:
            print(conta)

    @classmethod
    def cadastrar_pessoa(cls):
        flag_idade = True
        nome = input('Digite o seu nome: ').title()
        sobrenome = input('Digite seu sobrenome: ').title()
        while flag_idade:
            try:
                idade = int(input('Digite sua idade: '))
                if idade >= 0:
                    flag_idade = False
                else:
                    print('Idade não pode ser negativa')
            except ValueError:
                print('Digite um número inteiro para idade')
        cpf = input('Digite seu CPF: ')
        return cls(nome, sobrenome, idade, cpf)
    
    @classmethod
    def carregar_arquivo(cls, linha):
        dados = linha.split(';')
        return cls(dados[0], dados[1], int(dados[2]), dados[3])
    
    def salvar_arquivo(self):
        return f'{self.nome};{self.sobrenome};{self.idade};{self.cpf}'
    
class Banco:
    def __init__(self, nome: str, cnpj: str, nroBanco: int):
        self.__nome = nome
        self.__cnpj = cnpj
        self.__nroBanco = nroBanco
        self.__contasBancarias = []

    @property
    def nome(self):
        return self.__nome
    
    @nome.setter
    def nome(self, novo_nome):
        self.__nome = novo_nome

    @property
    def cnpj(self):
        return self.__cnpj
    
    @cnpj.setter
    def cnpj(self, novo_cnpj):
        self.__cnpj = novo_cnpj
    
    @property
    def nroBanco(self):
        return self.__nroBanco

    @property
    def contasBancarias(self):
        return self.__contasBancarias
    
    def info_banco(self):
        print("---- Informações Banco ----")
        print(f"Nome: {self.nome}")
        print(f"CNPJ: {self.cnpj}")
        print(f"Número do banco: {self.nroBanco}")

    def info_contas(self):
        for conta in self.contasBancarias:
            print(conta)
    
    @classmethod
    def cadastrar_banco(cls):
        flag_numeroBanco = True
        nome = input('Nome do banco: ')
        cnpj = input('CNPJ: ')
        while flag_numeroBanco:
            try:
                nroBanco = int(input('Número do banco: '))
                if nroBanco >= 0:
                    flag_numeroBanco = False
                else:
                    print('Número do banco inválido')
            except ValueError:
                print('Número do banco deve ser um inteiro')
        return cls(nome, cnpj, nroBanco)
    
    def fechar_conta(self):
        flag_fecharConta = True
        try:
            numero_conta = int(input('Digite o numero da conta que deseja fechar: '))
        except ValueError:
            print('Valor inválido')
            numero_conta = -1
        indice_conta = 0
        while flag_fecharConta and indice_conta < len(self.__contasBancarias):
            if self.__contasBancarias[indice_conta].nroConta == numero_conta:
                conta_temporaria = self.__contasBancarias[indice_conta]
                self.__contasBancarias.remove(conta_temporaria)
                conta_temporaria.titular.contasBancarias.remove(conta_temporaria)
                print('Conta fechada com sucesso')
                flag_fecharConta = False
            indice_conta += 1
        if flag_fecharConta:
                print('Conta não encontrada')

    @classmethod
    def carregar_arquivo(cls, linha):
        dados = linha.split(';')
        return cls(dados[0], dados[1], int(dados[2]))
    
    def salvar_arquivo(self):
        return f'{self.nome};{self.cnpj};{self.nroBanco}'

class ContaBancaria(ABC):
    def __init__(self, titular: Pessoa, banco: Banco, nroConta: int, saldo: float, senha: str):
        self._titular = titular
        self._banco = banco
        self._nroConta = nroConta
        self._saldo = saldo
        self._senha = senha
    
    @property
    def titular(self):
        return self._titular

    @property
    def banco(self):
        return self._banco

    @property
    def nroConta(self):
        return self._nroConta

    @property
    def saldo(self):
        return self._saldo

    @property
    def senha(self):
        return self._senha

    def verificar_senha(self, senha_digitada=None):
        if senha_digitada is None:
            senha_digitada = input('Digite a senha: ')
        if senha_digitada == self._senha:
            print('Senha correta!')
            return True
        else:
            print('Senha incorreta!')
            return False

    def saque(self, valor_saque=None):
        if valor_saque is None:
            flag_saque = True
            while flag_saque:
                try:
                    valor_saque = float(input('Valor para sacar: R$'))
                    if valor_saque > 0:
                        flag_saque = False
                    else:
                        print('Saque deve ser positivo')
                except ValueError:
                    print('Valor inválido')
        if valor_saque <= 0:
            print('Valor inválido')
            return False
        if self.verificar_senha():
            if self._saldo >= valor_saque:
                self._saldo -= valor_saque
                print(f'Saque de R${valor_saque:.2f} realizado com sucesso. Saldo atual: R${self._saldo:.2f}')
                return True
            else:
                print('Saldo insuficiente.')
                return False
        else:
            return False

    def depositar(self, valor_deposito=None):
        if valor_deposito is None:
            flag_deposito = True
            while flag_deposito:
                try:
                    valor_deposito = float(input('Valor para depositar: R$'))
                    if valor_deposito > 0:
                        flag_deposito = False
                    else:
                        print('O valor deve ser positivo')
                except ValueError:
                        print('Depósito deve ser um valor válido')
        if valor_deposito <= 0:
            print('Valor inválido')
            return False
        self._saldo += valor_deposito
        print(f'Depósito de R${valor_deposito:.2f} realizado com sucesso. Saldo atual: R${self._saldo:.2f}')

class ContaCorrente(ContaBancaria):
    def __init__(self, titular, banco, nroConta, saldo, senha, taxasMensais: float):
        super().__init__(titular, banco, nroConta, saldo, senha)
        self.__taxasMensais = taxasMensais

    @property
    def taxasMensais(self):
        return self.__taxasMensais

    def __str__(self):
        return (
            "---- Informações Conta Corrente ----\n"
            f"Titular: {self._titular.nome}\n"
            f"Banco: {self._banco.nome}\n"
            f"Número da conta: {self._nroConta}\n"
            f"Saldo: R${self._saldo:.2f}\n"
            f"Taxas mensais: {self.__taxasMensais}"
        )
    
    def novo_mes(self):
        self._saldo -= self.__taxasMensais
        print(f"Taxa mensal de R${self.__taxasMensais} debitada com sucesso! Saldo atual: R${self._saldo:.2f}")

    @classmethod
    def cadastrar_corrente(cls, titular: Pessoa, banco: Banco):
        flag_cadastro = True
        flag_saldo = True
        flag_taxas = True
        while flag_cadastro:
            try:
                numero_conta = int(input('Digite o número da conta: '))
                if numero_conta >= 0:
                    flag_cadastro = False
                else:
                    print('Número da conta deve ser positivo.')
            except ValueError:
                print('Digite um número inteiro')
        while flag_saldo:
            try:
                saldo = float(input('Saldo inicial: R$'))
                if saldo >= 0:
                    flag_saldo = False
                else:
                    print('Saldo não pode ser negativo')
            except ValueError:
                print('Digite um valor válido')
        senha = input('Crie uma senha: ')
        while flag_taxas:
            try:
                taxas = float(input('Taxa mensal da conta: R$'))
                if taxas >= 0:
                    flag_taxas = False
                else:
                    print('Taxa não pode ser negativo')
            except ValueError:
                print('Digite um valor válido')
        return cls(titular, banco, numero_conta, saldo, senha, taxas)
    
    @classmethod
    def carregar_arquivo(cls, linha, lista_pessoas, lista_bancos):
        dados = linha.split(';')
        titular = None
        for pessoa in lista_pessoas:
            if pessoa.cpf == dados[4]:
                titular = pessoa
        banco = None
        for bancos in lista_bancos:
            if bancos.nroBanco == int(dados[5]):
                banco = bancos
        return cls(titular, banco, int(dados[1]), float(dados[2]), dados[3], float(dados[6]))

    def salvar_arquivo(self):
        return f'corrente;{self.nroConta};{self.saldo};{self.senha};{self.titular.cpf};{self.banco.nroBanco};{self.taxasMensais}'

class ContaPoupanca(ContaBancaria):
    def __init__(self, titular, banco, nroConta, saldo, senha, rendimento: float, variacao: float):
        super().__init__(titular, banco, nroConta, saldo, senha)
        self.__rendimento = rendimento
        self.__variacao = variacao
        self.__saquesMensais = 3

    @property
    def rendimento(self):
        return self.__rendimento
    
    @property
    def variacao(self):
        return self.__variacao
    
    @property
    def saquesMensais(self):
        return self.__saquesMensais

    def __str__(self):
        return (
            "---- Informações Conta Poupança ----\n"
            f"Banco: {self._banco.nome}\n"
            f"Número da conta: {self._nroConta}\n"
            f"Variação: {self.__variacao}\n"
            f"Titular: {self._titular.nome}\n"
            f"Saldo: R${self._saldo:.2f}\n"
            f"Rendimento mensal: {self.__rendimento}%\n"
            f"Saques mensais disponíveis: {self.__saquesMensais}"
        )

    def novo_mes(self):
        self._saldo = self._saldo + (self._saldo * (self.__rendimento / 100))
        self.__saquesMensais = 3
        print(f"Rendimento aplicado! Saldo atual: R${self._saldo:.2f}")
        print(f"Saques mensais resetado. Saques disponiveis: {self.__saquesMensais}")

    def saque(self, valor_saque=None):
        if self.__saquesMensais > 0:
            sucesso = super().saque(valor_saque)
            if sucesso:
                self.__saquesMensais -= 1
                print(f'Saques disponiveis: {self.__saquesMensais}')
        else:
            print('Limite de saques atingidos.')

    @classmethod
    def cadastrar_poupanca(cls, titular: Pessoa, banco: Banco):
        flag_cadastro = True
        flag_saldo = True
        flag_rendimento = True
        flag_variacao = True
        while flag_cadastro:
            try:
                numero_conta = int(input('Digite o número da conta: '))
                if numero_conta >= 0:
                    flag_cadastro = False
                else:
                    print('Número da conta deve ser positivo.')
            except ValueError:
                print('Digite um número inteiro')
        while flag_saldo:
            try:
                saldo = float(input('Saldo inicial: R$'))
                if saldo >= 0:
                    flag_saldo = False
                else:
                    print('Saldo não pode ser negativo')
            except ValueError:
                print('Digite um valor válido')
        senha = input('Crie uma senha: ')
        while flag_rendimento:
            try:
                rendimento = float(input('Percentual de rendimento mensal: '))
                if rendimento >= 0:
                    flag_rendimento = False
                else:
                    print('Rendimento não pode ser negativo')
            except ValueError:
                print('Digite um valor válido')
        while flag_variacao:
            try:
                variacao = float(input('Variação da poupança: '))
                if variacao >= 0:
                    flag_variacao = False
                else:
                    print('Variação não pode ser negativo')
            except ValueError:
                print('Digite um valor válido')
        return cls(titular, banco, numero_conta, saldo, senha, rendimento, variacao)
    
    @classmethod
    def carregar_arquivo(cls, linha, lista_pessoas, lista_bancos):
        dados = linha.split(';')
        titular = None
        for pessoa in lista_pessoas:
            if pessoa.cpf == dados[4]:
                titular = pessoa
        banco = None
        for bancos in lista_bancos:
            if bancos.nroBanco == int(dados[5]):
                banco = bancos
        return cls(titular, banco, int(dados[1]), float(dados[2]), dados[3], float(dados[6]), float(dados[7]))

    def salvar_arquivo(self):
        return f"poupanca;{self.nroConta};{self.saldo};{self.senha};{self.titular.cpf};{self.banco.nroBanco};{self.rendimento};{self.variacao}"

def carregar_arquivo(lista_pessoas, lista_bancos):
    try:
        arquivo = open('dados.txt', 'r')
    except FileNotFoundError:
        print('Arquivo dados.txt não encontrado')
        return
    secao = ''
    for linha in arquivo:
        linha = linha.strip()
        if linha == '[PESSOAS]':
            secao = 'pessoas'
        elif linha == '[BANCOS]':
            secao = 'bancos'
        elif linha == '[CONTAS]':
            secao = 'contas'
        elif linha != '':
            if secao == 'pessoas':
                pessoa = Pessoa.carregar_arquivo(linha)
                lista_pessoas.append(pessoa)
            elif secao == 'bancos':
                banco = Banco.carregar_arquivo(linha)
                lista_bancos.append(banco)
            elif secao == 'contas':
                tipo = linha.split(';')[0]
                if tipo == 'corrente':
                    conta = ContaCorrente.carregar_arquivo(linha, lista_pessoas, lista_bancos)
                    conta.banco.contasBancarias.append(conta)
                    conta.titular.contasBancarias.append(conta)
                elif tipo == 'poupanca':
                    conta = ContaPoupanca.carregar_arquivo(linha, lista_pessoas, lista_bancos)
                    conta.banco.contasBancarias.append(conta)
                    conta.titular.contasBancarias.append(conta)
    arquivo.close()

def salvar_arquivos(lista_pessoas, lista_bancos):
    arquivo = open('dados.txt', 'w')
    arquivo.write('[PESSOAS]\n')
    for pessoa in lista_pessoas:
        arquivo.write(pessoa.salvar_arquivo() + '\n')
    arquivo.write('[BANCOS]\n')
    for banco in lista_bancos:
        arquivo.write(banco.salvar_arquivo() + '\n')
    arquivo.write('[CONTAS]\n')
    for banco in lista_bancos:
        for conta in banco.contasBancarias:
            arquivo.write(conta.salvar_arquivo() + '\n')
    arquivo.close()

if __name__ == "__main__":
    lista_pessoas = []
    lista_bancos = []
    carregar_arquivo(lista_pessoas, lista_bancos)
    flag = True
    while flag:
        try:
            menu = int(input("1. Cadastrar pessoa\n2. Cadastrar banco\n3. Cadastrar conta (Poupança/Corrente)\n4. Operações (Saque, Depósito, Novo Mês)\n5. Listar pessoas\n6. Listar bancos\n7. Fechar conta\n8. Salvar dados\n9. Sair\nEscolha: "))
        except ValueError:
            print('Opção inválida')
            continue
        if menu == 1:
            nova_pessoa = Pessoa.cadastrar_pessoa()
            lista_pessoas.append(nova_pessoa)
            print('Pessoa cadastrada com sucesso!')
        elif menu == 2:
            novo_banco = Banco.cadastrar_banco()
            lista_bancos.append(novo_banco)
            print('Banco adicionado com sucesso')
        elif menu == 3:
            flag_cpf = True
            cpf_titular = None
            indice_pessoa = 0
            cpf_busca = input('Digite o CPF do titular: ')
            while flag_cpf and indice_pessoa < len(lista_pessoas):
                if lista_pessoas[indice_pessoa].cpf == cpf_busca:
                    cpf_titular = lista_pessoas[indice_pessoa]
                    flag_cpf = False
                indice_pessoa += 1
            if cpf_titular is None:
                print('CPF não cadastrado')
            else:
                try:
                    banco_busca = int(input('Digite o número do banco: '))
                except ValueError:
                    print('Número do banco deve ser um inteiro')
                    banco_busca = -1 # valor invalido
                numero_banco = None
                flag_nroBanco = True
                indice_banco = 0
                while flag_nroBanco and indice_banco < len(lista_bancos):
                    if lista_bancos[indice_banco].nroBanco == banco_busca:
                        numero_banco = lista_bancos[indice_banco]
                        flag_nroBanco = False
                    indice_banco += 1
                if numero_banco is None:
                    print('Banco não cadastrado')
                else:
                    print(f'Titular: {cpf_titular.nome} - Banco: {numero_banco.nome}')
                    try:
                        tipo_conta = int(input('1. Conta poupança\n2. Conta corrente\nEscolha: '))
                    except ValueError:
                        print('Opção inválida')
                        tipo_conta = -1
                    if tipo_conta == 1:
                        nova_conta = ContaPoupanca.cadastrar_poupanca(cpf_titular, numero_banco)
                        numero_banco.contasBancarias.append(nova_conta)
                        cpf_titular.contasBancarias.append(nova_conta)
                        print(f'Conta número {nova_conta.nroConta} criada com sucesso.')
                    elif tipo_conta == 2:
                        nova_conta = ContaCorrente.cadastrar_corrente(cpf_titular, numero_banco)
                        numero_banco.contasBancarias.append(nova_conta)
                        cpf_titular.contasBancarias.append(nova_conta)
                        print(f'Conta número {nova_conta.nroConta} criada com sucesso.')
        elif menu == 4: #4. Operações (Saque, Depósito, Novo Mês)
            try:
                banco_num = int(input('Número do banco: '))
                conta_num = int(input('Número da conta: '))
            except ValueError:
                print('Valores digitados devem ser inteiros.')
                banco_num = -1
                conta_num = -1
            
            conta_encontrada = None
            flag_banco = True
            banco_indice = 0
            while flag_banco and banco_indice < len(lista_bancos):
                if lista_bancos[banco_indice].nroBanco == banco_num:    #achou banco
                    flag_conta = True
                    indice_conta = 0
                    contas_banco = lista_bancos[banco_indice].contasBancarias
                    while flag_conta and indice_conta < len(contas_banco):
                        if contas_banco[indice_conta].nroConta == conta_num:
                            conta_encontrada = contas_banco[indice_conta]
                            flag_banco = False
                            flag_conta = False
                        indice_conta += 1
                    if conta_encontrada is None:
                        flag_banco = False
                banco_indice += 1
            if conta_encontrada is None:
                print('Conta não encontrada.')
            else:
               print("1. Saque\n2. Depósito\n3. Novo Mês")
               try:
                    operacao = int(input("Escolha a operação: "))
               except ValueError:
                   print('Digite um valor válido')
                   operacao = -1
               if operacao == 1:
                   conta_encontrada.saque()
               elif operacao == 2:
                   conta_encontrada.depositar()
               elif operacao == 3:
                   conta_encontrada.novo_mes()
        elif menu == 5:
           indice_lista_pessoa = 0
           while indice_lista_pessoa < len(lista_pessoas):
               lista_pessoas[indice_lista_pessoa].info_pessoa()
               lista_pessoas[indice_lista_pessoa].info_contas()
               indice_lista_pessoa += 1
        elif menu == 6:
           indice_lista_bancos = 0
           while indice_lista_bancos < len(lista_bancos):
               lista_bancos[indice_lista_bancos].info_banco()
               lista_bancos[indice_lista_bancos].info_contas()
               indice_lista_bancos += 1
        elif menu == 7:
            try:
                fechar_conta = int(input('Digite numero do banco: '))
            except ValueError:
                print('Digite um número válido')
                fechar_conta = -1
            banco_encontrado = None
            flag_banco = True
            banco_indice = 0
            while flag_banco and banco_indice < len(lista_bancos):
                if lista_bancos[banco_indice].nroBanco == fechar_conta:
                    banco_encontrado = lista_bancos[banco_indice]
                    flag_banco = False
                banco_indice += 1
            if banco_encontrado is None:
                print('Banco não encontrado')
            else:
                banco_encontrado.fechar_conta()
        elif menu == 8:
            salvar_arquivos(lista_pessoas, lista_bancos)
            print('Dados salvos')
        elif menu == 9:
            print('Fechando sistema')
            flag = False
        else:
            print('Opção inválida')