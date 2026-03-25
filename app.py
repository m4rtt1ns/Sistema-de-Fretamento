from flask import Flask, jsonify, request

app = Flask(__name__)

veiculos_db = [
    {"id": 1, "tipo": "Van Executiva", "capacidade": 15, "disponivel": True},
    {"id": 2, "tipo": "Micro-ônibus", "capacidade": 28, "disponivel": True}
]
reservas_db = []

@app.route('/veiculos', methods=['GET'])
def listar_veiculos():
    """Retorna a lista de todos os veículos cadastrados."""
    return jsonify({"veiculos": veiculos_db}), 200

@app.route('/reservas', methods=['POST'])
def criar_reserva():
    """Recebe dados em JSON para criar uma reserva de transporte."""
    dados = request.get_json()
    
    if not dados or 'veiculo_id' not in dados or 'passageiro' not in dados:
        return jsonify({"erro": "Dados incompletos. Informe 'veiculo_id' e 'passageiro'."}), 400
    
    nova_reserva = {
        "id": len(reservas_db) + 1,
        "veiculo_id": dados['veiculo_id'],
        "passageiro": dados['passageiro'],
        "status": "Confirmada"
    }
    reservas_db.append(nova_reserva)
    
    return jsonify({"mensagem": "Reserva criada com sucesso!", "reserva": nova_reserva}), 201


if __name__ == '__main__':
    app.run(debug=True)