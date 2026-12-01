# ⚖️ Sistema de Gestão Jurídica

Sistema web para escritórios de advocacia organizarem **clientes, processos, prazos, andamentos e sentenças**, com **cálculo automático da data final dos prazos** em dias úteis.

Projeto desenvolvido na disciplina de Programação Avançada II, no curso de Análise e Desenvolvimento de Sistemas do UniSALESIANO (Araçatuba/SP).

## 🛠️ Tecnologias

- Python 3 + Django 6
- MySQL
- HTML, CSS e templates do Django
- python-decouple (variáveis de ambiente)

## ✨ Funcionalidades

- **Login e cadastro de usuários**, com usuário personalizado (CPF e data de nascimento)
- **Dois níveis de acesso:**
  - **Administrador:** pode excluir registros e gerenciar os usuários
  - **Usuário comum:** pode cadastrar, editar e consultar
- **CRUD completo** de Clientes, Tipos de Processo, Processos, Prazos, Andamentos e Sentenças
- **Cálculo automático de prazos:** o usuário informa a data de início e a quantidade de dias úteis, e o sistema calcula a data final, pulando sábados e domingos
- **Filtros nas listagens:** por nome, e-mail, número do processo, cliente, tipo, período do prazo e nível do usuário
- **Exclusão lógica (soft delete):** os registros excluídos são marcados como inativos e continuam no banco
- **Tela de detalhe do processo**, reunindo sentença, prazos e andamentos

## 🗂️ Modelo de dados

| Tabela | Relacionamento |
|---|---|
| Cliente | 1:N com Processo |
| TipoProcesso | 1:N com Processo |
| Processo | 1:N com Prazo e com Andamento |
| Sentença | **1:1** com Processo |
| Usuário (CustomerUser) | Herda de `AbstractUser` e tem um campo de nível (admin/user) |

Todas as telas usam **views baseadas em classe** (`ListView`, `CreateView`, `UpdateView`, `DeleteView` e `DetailView`).

## 🚀 Como rodar o projeto

**1. Clone o repositório**
```bash
git clone https://github.com/Pedriix-dev/sistema-gestao-juridica.git
cd sistema-gestao-juridica
```

**2. Crie e ative o ambiente virtual**
```bash
python -m venv ambiente
ambiente\Scripts\activate        # Windows
source ambiente/bin/activate     # Linux/Mac
```

**3. Instale as dependências**
```bash
pip install -r requirements.txt
```

**4. Configure o banco de dados**

Crie um banco no MySQL. Depois copie o arquivo `.env.example` para `.env` e preencha com os seus dados:
```
SECRET_KEY=sua-chave-secreta
DEBUG=True
DB_NAME=prazos_processuais
DB_USER=root
DB_PASSWORD=sua-senha
DB_HOST=localhost
DB_PORT=3306
```

**5. Crie as tabelas e um administrador**
```bash
python manage.py migrate
python manage.py createsuperuser
```

**6. Rode o servidor**
```bash
python manage.py runserver
```
Depois acesse http://127.0.0.1:8000

## 👨‍💻 Autor

**Pedro Henrique Pinhata**
[LinkedIn](https://www.linkedin.com/in/pedro-pinhata-590207376) · [GitHub](https://github.com/Pedriix-dev)
