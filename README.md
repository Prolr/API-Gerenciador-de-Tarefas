Projeto de API: Gerenciador de Tarefas (Task Manager)
Este é um projeto perfeito para ser construído com qualquer um dos frameworks (FastAPI, Flask ou DRF). 
Estrutura de Diretórios
.
├── app/
│   ├── __init__.py
│   ├── core/
│   │   ├── config.py
│   │   └── database.py
│   ├── schemas/
│   │   ├── task.py
│   │   └── __init__.py
│   ├── models/
│   │   ├── task.py
│   │   └── __init__.py
│   ├── api/
│   │   ├── endpoints/
│   │   │   ├── tasks.py
│   │   │   └── __init__.py
│   │   └── __init__.py
│   └── main.py
├── requirements.txt
└── README.md
Resumo de Cada Arquivo e Diretório
•	app/: Diretório principal do seu aplicativo.
•	app/core/: Contém a lógica central e configurações.
•	config.py: Armazena as configurações do aplicativo (DB, secret keys etc.).
•	database.py: Configuração da conexão com o banco de dados (SQLite recomendado).
•	app/schemas/: Define a estrutura de dados (esquemas) para entrada e saída da API.
•	task.py (schemas): Modelo Pydantic para representar uma tarefa (id, title, description, completed).
•	app/models/: Modelos de dados que interagem diretamente com o banco de dados.
•	task.py (models): Classe Task mapeando para a tabela no banco (usando SQLAlchemy).
•	app/api/: Contém as rotas da API.
•	endpoints/: Arquivos com os endpoints da API.
•	tasks.py: Rotas de CRUD de tarefas (POST, GET, PUT, DELETE).
•	main.py: Ponto de entrada da aplicação. Inicializa a API e inclui os roteadores.
•	requirements.txt: Lista bibliotecas necessárias (fastapi, uvicorn, pydantic, sqlalchemy).
•	README.md: Documentação do projeto com instruções de instalação e uso.
Funcionalidades para Implementar
1.	Criar Tarefa (POST): Permitir que um usuário crie uma nova tarefa.
2.	Listar Tarefas (GET): Retornar a lista de todas as tarefas cadastradas.
3.	Buscar Tarefa por ID (GET): Retornar os detalhes de uma tarefa específica.
4.	Atualizar Tarefa (PUT): Permitir a edição de uma tarefa existente.
5.	Deletar Tarefa (DELETE): Excluir uma tarefa do sistema.
Essa estrutura proporciona uma visão completa de como construir uma API organizada e funcional. O FastAPI é uma ótima escolha para praticar esses conceitos.
