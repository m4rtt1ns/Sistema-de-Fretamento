# Martysync API - Sistema de Fretamento

Esta é uma API RESTful desenvolvida em Python utilizando o micro-framework **Flask**. O objetivo deste projeto é fornecer uma interface de back-end simples e eficiente para um sistema de transporte e fretamento de passageiros.

Projeto desenvolvido como parte de um desafio prático para a posição de Tutor de Python.

## 🛠️ Tecnologias e Bibliotecas Utilizadas
* Python 3.x
* Flask 3.0.2 (Framework Web)
* Funções integradas utilizadas: `request` (para manipulação de dados de entrada) e `jsonify` (para formatação de respostas HTTP).

## 🚀 Como executar o projeto localmente

1. Clone o repositório ou baixe os arquivos fonte.
2. Crie e ative um ambiente virtual (Recomendado):
   ```bash
   python -m venv venv
   # No Linux/Mac:
   source venv/bin/activate  
   # No Windows:
   venv\Scripts\activate
   ```
3. Instale as dependências obrigatórias através do arquivo `requirements.txt`:
   ```bash
   pip install -r requirements.txt
   ```
4. Inicie o servidor da API:
   ```bash
   python app.py
   ```
5. O servidor estará rodando no endereço local: `http://127.0.0.1:5000/`

## 🔀 Endpoints Disponíveis

### 1. Listar Veículos
* **Rota:** `GET /veiculos`
* **Descrição:** Retorna a lista de veículos de transporte disponíveis no sistema.
* **Exemplo de Resposta (200 OK):**
  ```json
  {
    "veiculos": [
      {
        "capacidade": 15,
        "disponivel": true,
        "id": 1,
        "tipo": "Van Executiva"
      },
      {
        "capacidade": 28,
        "disponivel": true,
        "id": 2,
        "tipo": "Micro-ônibus"
      }
    ]
  }
  ```

### 2. Criar Reserva
* **Rota:** `POST /reservas`
* **Descrição:** Cria uma nova reserva de assento para um passageiro em um veículo específico.
* **Corpo da Requisição (JSON):**
  ```json
  {
    "veiculo_id": 1,
    "passageiro": "William"
  }
  ```
* **Exemplo de Resposta (201 Created):**
  ```json
  {
    "mensagem": "Reserva criada com sucesso!",
    "reserva": {
      "id": 1,
      "passageiro": "William",
      "status": "Confirmada",
      "veiculo_id": 1
    }
  }
  ```
* **Exemplo de Erro (400 Bad Request):**
  ```json
  {
    "erro": "Dados incompletos. Informe 'veiculo_id' e 'passageiro'."
  }
  ```