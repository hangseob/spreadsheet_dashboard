import sqlite3
import random
from datetime import datetime, timedelta

DATABASE = 'financial_data.db'

def create_database():
    """데이터베이스 및 테이블 생성"""
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    # IRS 금리 테이블 생성
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS irs_rates (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            tenor TEXT NOT NULL,
            rate REAL NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(date, tenor)
        )
    ''')
    
    conn.commit()
    conn.close()
    print("[OK] 데이터베이스 테이블 생성 완료")

def generate_sample_data():
    """2025년 11월 한 달간의 KRW IRS 샘플 데이터 생성"""
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    # 만기 구조
    tenors = ['3M', '6M', '9M', '1Y', '18M', '2Y', '3Y', '4Y', '5Y', '7Y', '10Y', '15Y', '20Y']
    
    # 기준 금리 (실제 시장 금리와 유사하게 설정)
    base_rates = {
        '3M': 3.20,
        '6M': 3.25,
        '9M': 3.30,
        '1Y': 3.35,
        '18M': 3.42,
        '2Y': 3.50,
        '3Y': 3.60,
        '4Y': 3.65,
        '5Y': 3.70,
        '7Y': 3.75,
        '10Y': 3.80,
        '15Y': 3.85,
        '20Y': 3.90
    }
    
    # 2025년 11월 1일부터 30일까지 (영업일만)
    start_date = datetime(2025, 11, 1)
    
    for day in range(30):
        current_date = start_date + timedelta(days=day)
        date_str = current_date.strftime('%Y-%m-%d')
        
        # 주말 제외
        if current_date.weekday() >= 5:  # 토요일(5), 일요일(6)
            continue
        
        for tenor in tenors:
            # 약간의 랜덤 변동 추가 (±5bp)
            base_rate = base_rates[tenor]
            daily_variation = random.uniform(-0.05, 0.05)
            rate = round(base_rate + daily_variation, 4)
            
            cursor.execute(
                'INSERT OR REPLACE INTO irs_rates (date, tenor, rate) VALUES (?, ?, ?)',
                (date_str, tenor, rate)
            )
    
    conn.commit()
    conn.close()
    print("[OK] 2025년 11월 KRW IRS 샘플 데이터 생성 완료")
    print(f"  - 만기: {', '.join(tenors)}")
    print(f"  - 영업일: 약 22일")

def display_sample_data():
    """샘플 데이터 일부 출력"""
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    # 첫 번째 영업일 데이터 조회
    cursor.execute('''
        SELECT date, tenor, rate 
        FROM irs_rates 
        WHERE date = (SELECT MIN(date) FROM irs_rates)
        ORDER BY 
            CASE 
                WHEN tenor LIKE '%M' THEN CAST(SUBSTR(tenor, 1, LENGTH(tenor)-1) AS REAL) / 12
                WHEN tenor LIKE '%Y' THEN CAST(SUBSTR(tenor, 1, LENGTH(tenor)-1) AS REAL)
            END
    ''')
    
    print("\n[샘플 데이터 - 첫 영업일]")
    print("-" * 40)
    rows = cursor.fetchall()
    if rows:
        print(f"날짜: {rows[0][0]}")
        print("\nTenor\tRate (%)")
        print("-" * 40)
        for row in rows:
            print(f"{row[1]}\t{row[2]:.4f}")
    
    # 총 레코드 수
    cursor.execute('SELECT COUNT(*) FROM irs_rates')
    total = cursor.fetchone()[0]
    print(f"\n총 데이터 포인트: {total}개")
    
    conn.close()

if __name__ == '__main__':
    print("데이터베이스 초기화 시작...\n")
    create_database()
    generate_sample_data()
    display_sample_data()
    print("\n[OK] 모든 초기화 작업 완료!")

