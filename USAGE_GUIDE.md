# 사용 가이드

## 설치 및 실행

### 1. 초기 설정 (처음 한 번만 실행)

```bash
setup.bat
```

이 스크립트는 다음을 수행합니다:
- Python 가상환경 생성
- Python 패키지 설치 (Flask, QuantLib 등)
- SQLite 데이터베이스 생성
- 2025년 11월 KRW IRS 샘플 데이터 생성

### 2. 서버 실행

#### 옵션 A: 모든 서비스 한 번에 실행 (권장)

```bash
run_all.bat
```

#### 옵션 B: 개별 실행

**Backend (Flask) 실행:**
```bash
start_backend.bat
```

**Frontend (React) 실행 (새 터미널에서):**
```bash
start_frontend.bat
```

### 3. 웹 브라우저에서 접속

```
http://localhost:3000
```

## 주요 기능 사용법

### 1. 날짜 선택
- 상단의 드롭다운에서 원하는 날짜 선택
- 자동으로 해당 날짜의 금리 데이터가 로드됩니다

### 2. 금리 데이터 편집

#### 수기 입력
- 스프레드시트의 셀을 더블클릭하여 직접 입력
- Tenor는 `3M`, `6M`, `1Y`, `2Y` 등의 형식으로 입력
- Rate는 퍼센트 단위로 입력 (예: 3.5)

#### 엑셀에서 복사/붙여넣기
1. 엑셀에서 데이터 복사 (Ctrl+C)
2. 스프레드시트의 원하는 셀 선택
3. 붙여넣기 (Ctrl+V)

#### 행 추가
- "➕ 행 추가" 버튼 클릭

### 3. Bootstrapping 실행
- "🚀 Bootstrap" 버튼 클릭
- 계산이 완료되면 아래에 차트와 결과 테이블이 표시됩니다

### 4. 결과 확인

#### 차트
- Zero Rate (파란색 선)
- Instantaneous Forward Rate (빨간색 선)
- 만기별 금리 곡선 시각화

#### 결과 테이블
- Zero Rates: 만기별 제로 금리
- Forward Rates: 만기별 순간 포워드 금리

## 데이터베이스 재초기화

데이터베이스를 초기 상태로 되돌리려면:

```bash
venv\Scripts\activate
cd backend
python init_db.py
```

## 문제 해결

### QuantLib 설치 오류
Windows에서 QuantLib 설치가 실패하는 경우:

```bash
pip install QuantLib-Python
```

또는 미리 컴파일된 wheel 파일 다운로드:
https://www.lfd.uci.edu/~gohlke/pythonlibs/#quantlib

### Port 충돌
- Backend(5000) 또는 Frontend(3000) 포트가 사용 중인 경우
- 해당 포트를 사용하는 프로세스를 종료하거나
- `backend/app.py`의 port 번호 변경

### CORS 오류
Backend API 호출 시 CORS 오류가 발생하는 경우:
- Backend 서버가 실행 중인지 확인
- `backend/app.py`의 CORS 설정 확인

## 기술 스택

### Backend
- **Python 3.8+**
- **Flask**: REST API 서버
- **QuantLib**: 금융 계산 라이브러리
- **SQLite**: 데이터베이스

### Frontend
- **React 18**: UI 프레임워크
- **Handsontable**: 스프레드시트 컴포넌트
- **Chart.js**: 차트 라이브러리
- **Axios**: HTTP 클라이언트

## 프로젝트 구조

```
spreadsheet_dashboard/
├── backend/
│   ├── app.py              # Flask API 서버
│   ├── init_db.py          # 데이터베이스 초기화
│   └── irs_calculator.py   # QuantLib 계산 로직
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── App.js          # 메인 컴포넌트
│   │   ├── App.css         # 스타일
│   │   └── index.js        # 진입점
│   └── package.json
├── financial_data.db       # SQLite 데이터베이스 (자동 생성)
├── requirements.txt        # Python 의존성
├── setup.bat              # 초기 설정 스크립트
├── start_backend.bat      # Backend 실행
├── start_frontend.bat     # Frontend 실행
└── run_all.bat           # 모든 서비스 실행
```

## API 엔드포인트

### GET `/api/dates`
사용 가능한 날짜 목록 반환

### GET `/api/rates/<date>`
특정 날짜의 금리 데이터 반환

### POST `/api/bootstrap`
IRS 부트스트래핑 수행

Request:
```json
{
  "valueDate": "2025-11-01",
  "rates": [
    {"tenor": "3M", "rate": 3.20},
    {"tenor": "6M", "rate": 3.25},
    ...
  ]
}
```

Response:
```json
{
  "zeroRates": [...],
  "forwardRates": [...],
  "discountFactors": [...]
}
```

### POST `/api/rates`
새로운 금리 데이터 저장

## 라이센스

이 프로젝트는 교육 및 데모 목적으로 제작되었습니다.

