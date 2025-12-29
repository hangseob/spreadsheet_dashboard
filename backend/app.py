from flask import Flask, jsonify, request
from flask_cors import CORS
import sqlite3
from datetime import datetime
import json
import os
from irs_calculator import IRSBootstrapper

app = Flask(__name__)
CORS(app)

# 데이터베이스 경로를 절대 경로로 설정
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASE_DIR, 'financial_data.db')

def get_db_connection():
    """SQLite 데이터베이스 연결"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/api/dates', methods=['GET'])
def get_available_dates():
    """사용 가능한 날짜 목록 반환"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT DISTINCT date FROM irs_rates ORDER BY date')
    dates = [row['date'] for row in cursor.fetchall()]
    conn.close()
    return jsonify(dates)

@app.route('/api/rates/<date>', methods=['GET'])
def get_rates_by_date(date):
    """특정 날짜의 IRS 금리 데이터 반환"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT tenor, rate 
        FROM irs_rates 
        WHERE date = ? 
        ORDER BY 
            CASE 
                WHEN tenor LIKE '%M' THEN CAST(SUBSTR(tenor, 1, LENGTH(tenor)-1) AS REAL) / 12
                WHEN tenor LIKE '%Y' THEN CAST(SUBSTR(tenor, 1, LENGTH(tenor)-1) AS REAL)
            END
    ''', (date,))
    
    rates = []
    for row in cursor.fetchall():
        rates.append({
            'tenor': row['tenor'],
            'rate': row['rate']
        })
    
    conn.close()
    return jsonify(rates)

@app.route('/api/bootstrap', methods=['POST'])
def bootstrap():
    """IRS 부트스트래핑 수행"""
    try:
        data = request.json
        value_date = data.get('valueDate')
        rates_data = data.get('rates')  # [{tenor: '3M', rate: 3.5}, ...]
        
        # QuantLib을 이용한 부트스트래핑
        bootstrapper = IRSBootstrapper()
        result = bootstrapper.bootstrap(value_date, rates_data)
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/rates', methods=['POST'])
def save_rates():
    """새로운 금리 데이터 저장"""
    try:
        data = request.json
        date = data.get('date')
        rates = data.get('rates')
        
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # 기존 데이터 삭제
        cursor.execute('DELETE FROM irs_rates WHERE date = ?', (date,))
        
        # 새 데이터 삽입
        for rate_entry in rates:
            cursor.execute(
                'INSERT INTO irs_rates (date, tenor, rate) VALUES (?, ?, ?)',
                (date, rate_entry['tenor'], rate_entry['rate'])
            )
        
        conn.commit()
        conn.close()
        
        return jsonify({'success': True})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/health', methods=['GET'])
def health_check():
    """서버 상태 확인"""
    return jsonify({'status': 'healthy'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

