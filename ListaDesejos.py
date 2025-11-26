import pyfiglet
import sqlite3
def linha(msg):
    tamanho = len(msg) + 4
    print('\033[1;37m-\033[m'*tamanho)
    print(f'\033[40m| {msg} |\033[m')
    print('\033[1;37m-\033[m'*tamanho)


banner = pyfiglet.figlet_format("Lista de desejos")
print("\033[1;36m" + banner + "\033[m")

class ListaDeDesejos:
    def __init__ (self, db):
        self.items = []
        self.db = db

    
    def adicionar(self):
        nums = int(input("Quantos items deseja colocar na lista? => "))
        for _ in range(nums):
            x = input('Qual item deseja colocar? => ') 
            self.items.append(x)
            if x == 0:
                 print("Saindo... da adição de items")
            else:
                print("=== Itens adicionados ===")
    
    def deletar(self):
        if not self.items:
            print("A lista está vazia!")
            return
        
        print("\nItens atuais:")
        for item in self.items:
            linha(item)

        deletar = input("Qual item você deseja deletar? ")

        if deletar in self.items:
            self.items.remove(deletar)
            print("=== Item removido ===")
        else:
            print("O item não está na lista!")
    
    def mostrar(self):
        if not self.items:
            print("A lista está vazia")
        else:
            print("\n=== Sua lista ===")
            for item in self.items:
                linha(item)
    def limparLista(self):
        if self.items == []:
            print('Sua lista já está vazia')
        else:
            self.items.clear()
            print('=== Sua lista está limpa ===')
    def mostrar_listas_salvas(self):
        listas = self.db.pegar_listas()
        print("=== Minhas listas no banco ===")
        
        if not listas:
            print("Nenhuma lista salva!")
            return
        for id_,nome in listas:
            print(f"[{id_}] - {nome}")
    def SalvarListas(self):
        if not self.items:
            print("Nenhum item está salvo na lista, não há oq salvar")
            return
        nome = input("Digite um nome para sua lista: ")
        self.nome_lista = nome.strip()
        
        conn = sqlite3.connect("listas.db")
        cursor = conn.cursor()
        
        cursor.execute("INSERT INTO listas (nome) VALUES (?)", (self.nome_lista,))
        lista_id = cursor.lastrowid
        
        for item in self.items:
            cursor.execute("INSERT INTO itens (lista_id, nome) VALUES (?,?)", (lista_id,item))
        conn.commit()
        conn.close()
        
        print(f"Lista '{self.nome_lista}' salva com sucesso")
    def AbrirListasSalvas(self):
        listas = self.db.pegar_listas()
        
        if not listas:
            print("Nehuma lista encontrada")
            return
        print("=== Minhas listas ===")
        for id_, nome in listas:
            print(f"[{id_}] - {nome}")
        
        try:
            escolha = int(input("Digite o ID da lista que você deseja abrir: "))
        except ValueError:
            print("ID Inválido")
            return
        
        itens = self.db.pegar_items(escolha)
        
        if not itens:
            print("Essa lista está vazia")
            return
        print(f"\n=== Itens da lista {escolha} ===")
        for (item,) in itens:
            print(f"- {item}")
    
    def DeletarListaSalva(self):
        listas = self.db.pegar_listas()
        
        if not listas:
            print("Nenhuma lista encontrada")
            return
        print("=== Minhas listas ===")
        for id_, nome in listas:
            print(f"[{id_}] - {nome}")
        
        try:
            escolha = int(input("Digite o ID da lista que você deseja DELETAR: "))
        except ValueError:
            print("ID Invalido")
            return
        
        lista_existe = False
        for id_, nome in listas:
            if id_ == escolha:
                lista_existe = True
                break
        
        if not lista_existe:
            print("Lista não encontrada!")
            return
        
        confirma = input(f"Tem certeza que deseja deletar a lista {escolha}? (s/n)")
        
        if confirma == 's':
            self.db.deletar_lista(escolha)
            print("=== Lista deletada com sucesso ===")
        else:
            print("Operação cancelada")
    
    def ModificarLinhas(self):
        listas = self.db.pegar_listas()
        
        if not listas:
            print("Nenhuma lista encontrada")
            return
        print("=== Minhas listas ===")
        for id_, nome in listas:
            print(f"[{id_}] - {nome}")
        try:
            lista_id = int(input("Digite o ID da lista que você deseja modificar: "))
        except ValueError:
            print("ID Inválida")
            return
        itens = self.db.pegar_items_com_id(lista_id)
        if not itens:
            print("Essa lista está vazia ou não existe")
            return
        print(f"\n=== Itens da lista {lista_id} ===")
        for item_id, nome in itens:
            print(f"[{item_id}] - {nome}")
        try:
            item_id = int(input("\nDigite o ID do item que deseja modificar: "))
        except ValueError:
            print("ID Inválido")
            return
        item_existe = False
        for id_, nome in itens:
            if id_ == item_id:
                item_existe = True
                break
        if not item_existe:
            print("Item não encontrado!")
            return
        novo_nome = input("Digite o novo nome para o item: ").strip()
        
        if not novo_nome:
            print("Nome não pode estar vazio!")
            return
        self.db.modificar_item(item_id, novo_nome)
        print("=== Item modificado com sucesso ===")
        
    
class BancoDeDados:
    def __init__(self):
        self.conn = sqlite3.connect("listas.db")
        self.cursor = self.conn.cursor()
        self.CriarTables()
        
    def CriarTables(self):

        self.cursor.execute("""
                       CREATE TABLE IF NOT EXISTS listas(
                           id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
                           nome TEXT NOT NULL
                       )
                       """)
        self.cursor.execute("""
                       CREATE TABLE IF NOT EXISTS itens(
                           id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
                           lista_id INTEGER NOT NULL,
                           nome TEXT NOT NULL,
                           FOREIGN KEY(lista_id) REFERENCES listas(id)
                       )
                       """)
        self.conn.commit()
    def criar_lista(self, nome):
        self.cursor.execute("INSERT INTO listas (nome) VALUES (?)", (nome,))
        self.conn.commit()
        return self.cursor.lastrowid
    def pegar_listas(self):
        self.cursor.execute("SELECT id,nome FROM listas")
        return self.cursor.fetchall()
    def pegar_items(self, lista_id):
        self.cursor.execute("SELECT nome FROM itens WHERE lista_id = ? ", (lista_id,))
        return self.cursor.fetchall()
    def pegar_items_com_id(self,lista_id):
        self.cursor.execute("SELECT id, nome FROM itens WHERE lista_id = ?",(lista_id,))
        return self.cursor.fetchall()
    def modificar_item(self, item_id, novo_nome):
        self.cursor.execute("UPDATE itens SET nome = ? WHERE id = ?", (novo_nome, item_id))
        self.conn.commit()
    def deletar_lista(self, lista_id):
        self.cursor.execute("DELETE FROM itens WHERE lista_id = ?", (lista_id,))
        self.cursor.execute("DELETE FROM listas WHERE id = ?", (lista_id,))
        self.conn.commit()
        
              
class Interface:
    def __init__(self,lista_de_desejos):
        self.lista = lista_de_desejos
    def menu(self):
        while True:
            print("="*60)
            print( " "*20 + "\033[1;36m MENU PRINCIPAL \033[m")
            print("="*60)
            
            print("\033[1;32m[1] Adicionar Items\033[m     " +
                  "\033[1;32m[2] Deletar Items\033[m       " +
                  "\033[1;32m[3] Mostrar Lista\033[m")
            
            print("\033[1;32m[4] Limpar Tudo\033[m         " +
                  "\033[1;32m[5] Minhas Listas\033[m       " +
                  "\033[1;32m[6] Salvar Lista\033[m")
            
            print("\033[1;32m[7] Abrir Lista\033[m         " +
                  "\033[1;32m[8] Deletar Lista Salva\033[m " +
                  "\033[1;32m[9] Modificar Lista\033[m")
            
            
            print("\n" + " "*20 + "\033[1;31m[10] Sair\033[m")
            print("="*60 + "\n")
            
            try:
                escolha = int(input('Qual opção você deseja escolher? '))
            except ValueError:
                print('Por favor Inserir um numero da Lista')
                continue
            if escolha == 1:
                self.lista.adicionar()
            elif escolha == 2: 
                self.lista.deletar()
            elif escolha == 3:
                self.lista.mostrar()
            elif escolha == 4:
                self.lista.limparLista()
            elif escolha == 5:
                self.lista.mostrar_listas_salvas()
            elif escolha == 6:
                self.lista.SalvarListas()
            elif escolha == 7:
                self.lista.AbrirListasSalvas()
            elif escolha == 8:
                self.lista.DeletarListaSalva()
            elif escolha == 9:
                self.lista.ModificarLinhas()                  
            elif escolha == 10: 
                print('Saindo...')
                break
            else:
                print("Opção inválida! Escolha um número de 1 a 10.")

db = BancoDeDados()    
lista = ListaDeDesejos(db)
interface = Interface(lista)
interface.menu()
