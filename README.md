# 🎯 Lista de Desejos com SQLite

Este é um projeto simples desenvolvido em Python com o objetivo de praticar **Programação Orientada a Objetos (POO)** e **banco de dados SQLite**.  
A aplicação permite gerenciar listas de desejos através de um menu interativo no terminal.

---

## 🧩 Funcionalidades

- ✔ Criar uma lista de desejos na memória
- ✔ Adicionar itens à lista
- ✔ Remover itens individuais
- ✔ Visualizar itens existentes
- ✔ Limpar todos os itens da lista atual
- ✔ Salvar listas no banco de dados
- ✔ Listar listas salvas (mostrando ID e nome)
- ✔ Abrir lista salva e visualizar seus itens
- ✔ Modificar nomes de itens salvos no banco
- ✔ Deletar listas armazenadas

---

## 🛠 Tecnologias Utilizadas

| Tecnologia | Uso |
|-----------|-----|
| Python 3+ | Lógica principal do sistema |
| SQLite3 | Banco de dados local para persistência |
| Pyfiglet | Exibição estilizada do banner no terminal |

---

## 📌 Arquitetura do Projeto

O código segue um padrão organizado baseado em **camadas**:

| Classe | Responsabilidade |
|--------|-----------------|
| `ListaDeDesejos` | Controla os itens da lista e operações CRUD da lista em memória |
| `BancoDeDados` | Conecta ao SQLite e executa queries |
| `Interface` | Gerencia o menu e interações com o usuário |

→ Segue princípios básicos de **POO**, com boa modularização e separação de responsabilidade.

---

## 🚀 Como Executar

### Pré-requisitos
Certifique-se que possui Python instalado e o pacote `pyfiglet`:

```bash
pip install pyfiglet

### Executar o codigo
Batas rodar no terminal

```bash
python ListaDesejos.py

###👤 Autor
João Gabriel Neves