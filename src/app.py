import sqlite3
from flask import Flask, request
import yaml

app = Flask(__name__)

import os
DATABASE_PASSWORD = os.getenv('DATABASE_PASSWORD', 'default_fallback')

@app.route('/calculate', methods=['POST'])
def calculate_expression():
    """Endpoint seguro - valida entrada antes de processar"""
    expression = request.json.get('expression')
    
    if not isinstance(expression, str):
        return {'error': 'Invalid input'}, 400
    
    allowed_chars = set('0123456789+-*/. ()')
    if not all(c in allowed_chars for c in expression):
        return {'error': 'Invalid characters in expression'}, 400
    
    try:
        result = eval(expression) 
        return {'result': result}
    except:
        return {'error': 'Error evaluating expression'}, 400

def connect_database_safe():
    """Função segura - usando parameterized queries"""
    user_input = request.args.get('table')
    
    allowed_tables = ['users', 'products', 'orders']
    if user_input not in allowed_tables:
        return {'error': 'Table not allowed'}, 400
    
    query = "SELECT * FROM ?"
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute(query, (user_input,)) 
    return cursor.fetchall()

if __name__ == '__main__':
    debug_mode = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'
    app.run(debug=debug_mode)