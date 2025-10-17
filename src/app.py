# Criar arquivo principal da aplicação
import os
import pickle
import subprocess
import sqlite3
from flask import Flask, request
import yaml

app = Flask(__name__)

# Vulnerabilidade potencial: Senha hardcoded
DATABASE_PASSWORD = "senha_muito_secreta_123"

@app.route('/eval', methods=['POST'])
def evaluate_code():
    """Endpoint perigoso - execução de código arbitrário"""
    code = request.json.get('code')
    # VULNERABILIDADE: eval com input do usuário
    result = eval(code)
    return {'result': result}

@app.route('/deserialize', methods=['POST'])
def deserialize_data():
    """Endpoint perigoso - desserialização insegura"""
    data = request.get_data()
    # VULNERABILIDADE: pickle inseguro
    obj = pickle.loads(data)
    return {'status': 'deserialized'}

def execute_command(command):
    """Função perigosa - execução de comandos do shell"""
    # VULNERABILIDADE: shell injection
    result = subprocess.check_output(command, shell=True)
    return result.decode()

def load_config():
    """Função perigosa - carga insegura de YAML"""
    with open('config.yaml', 'r') as f:
        # VULNERABILIDADE: yaml.load inseguro
        config = yaml.load(f)
    return config

def connect_database():
    """Função com SQL injection potencial"""
    user_input = request.args.get('table')
    # VULNERABILIDADE: SQL injection
    query = f"SELECT * FROM {user_input}"
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute(query)
    return cursor.fetchall()

if __name__ == '__main__':
    app.run(debug=True)  # VULNERABILIDADE: debug mode em produção