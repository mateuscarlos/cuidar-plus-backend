# Cuidar + — Backend

API REST para a plataforma de gestão homecare [Cuidar +](https://github.com/mateuscarlos/cuidar-plus). Construída com Flask seguindo Clean Architecture, oferece endpoints de autenticação, pacientes, medicamentos, agendamentos e inventário.

## Stack

- **Python 3.12** + **Flask 3.1** + **flask-smorest** (Swagger/ReDoc automático)
- **SQLAlchemy 2.0** + **PostgreSQL** + **Alembic** (migrações)
- **JWT** (access + refresh tokens) + **bcrypt** via passlib
- **Pydantic 2** + Marshmallow (validação de entrada/saída)
- **Redis** (cache de sessão)
- **Ruff** + **mypy** (linting e type-check)
- **Pytest** + factory-boy + Faker (testes)

## Arquitetura

```text
src/
├── domain/              # Entidades, repositórios (ABC), value objects, serviços de domínio
│   ├── entities/        # User, Patient, Medication, Appointment
│   ├── repositories/    # Interfaces (contratos)
│   ├── value_objects/   # CPF, Email, Phone (validação e imutabilidade)
│   └── services/        # MedicationScheduler
├── application/         # Casos de uso e DTOs (regras de negócio puras)
│   └── use_cases/
│       ├── users/       # CreateUser, GetUserById
│       ├── patients/    # CreatePatient, ListPatients
│       ├── medications/ # CreateMedication, ListMedications, UpdateMedication, DeactivateMedication
│       └── appointments/# CreateAppointment, ListAppointments, UpdateAppointment
├── infrastructure/      # Implementações concretas
│   ├── database/        # Models SQLAlchemy, sessão, migrações Alembic
│   ├── repositories/    # Implementações SQLAlchemy dos repositórios
│   └── security/        # JWTHandler, PasswordHasher
├── presentation/        # Camada HTTP (Flask Blueprints)
│   └── api/v1/routes/   # auth, users, patients, medications, appointments, inventory
└── shared/              # Exceptions, decorators, logger
```

## Endpoints

| Método | Rota                                   | Descrição                          |
| ------ | -------------------------------------- | ---------------------------------- |
| POST   | `/api/v1/auth/login`                   | Login — retorna access + refresh   |
| POST   | `/api/v1/auth/refresh`                 | Renova access token                |
| GET    | `/api/v1/users`                        | Listar usuários                    |
| POST   | `/api/v1/users`                        | Criar usuário                      |
| GET    | `/api/v1/patients`                     | Listar pacientes (paginado)        |
| POST   | `/api/v1/patients`                     | Admitir paciente                   |
| GET    | `/api/v1/patients/<id>`                | Detalhes do paciente               |
| GET    | `/api/v1/medications/patient/<id>`     | Listar medicamentos do paciente    |
| POST   | `/api/v1/medications`                  | Prescrever medicamento             |
| PATCH  | `/api/v1/medications/<id>`             | Atualizar medicamento              |
| DELETE | `/api/v1/medications/<id>`             | Desativar medicamento (soft delete)|
| GET    | `/api/v1/appointments/patient/<id>`    | Listar agendamentos do paciente    |
| POST   | `/api/v1/appointments`                 | Criar agendamento                  |
| PATCH  | `/api/v1/appointments/<id>`            | Atualizar / concluir / cancelar    |
| DELETE | `/api/v1/appointments/<id>`            | Remover agendamento                |

Documentação interativa disponível em `/api/v1/docs` (Swagger UI) e `/api/v1/redoc`.

## Setup Local

### Pré-requisitos

- Python 3.12+
- PostgreSQL 15+
- Redis (opcional)

### Instalação

```bash
git clone https://github.com/mateuscarlos/cuidar-plus-backend.git
cd cuidar-plus-backend
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### Configuração

Crie um arquivo `.env` na raiz:

```env
DATABASE_URL=postgresql://usuario:senha@localhost:5432/cuidar_plus
SECRET_KEY=sua-chave-secreta-aqui
JWT_SECRET_KEY=sua-chave-jwt-aqui
JWT_ACCESS_TOKEN_EXPIRES=3600
JWT_REFRESH_TOKEN_EXPIRES=604800
REDIS_URL=redis://localhost:6379/0
FLASK_ENV=development
```

### Banco de Dados

```bash
alembic upgrade head
```

### Executar

```bash
flask run              # Desenvolvimento (http://localhost:5000)
gunicorn src.main:app  # Produção
```

### Testes

```bash
pytest                 # Todos os testes
pytest --cov=src       # Com cobertura
```

## Status do Projeto

| Módulo                           | Status                |
| -------------------------------- | --------------------- |
| Auth (JWT access + refresh)      | ✅ Completo           |
| Usuários (CRUD)                  | ✅ Completo           |
| Pacientes (admissão + listagem)  | ✅ Completo           |
| Medicamentos (CRUD + soft delete) | ✅ Completo          |
| Agendamentos (CRUD + ações)      | ✅ Completo           |
| Inventário                       | 🔄 Em desenvolvimento |
| Relatórios                       | 🔄 Em desenvolvimento |
| Testes e2e                       | 🔄 Em desenvolvimento |

## Autor

**Mateus Carlos** — [@mateuscarlos](https://github.com/mateuscarlos)
