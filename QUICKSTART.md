# 빠른 시작 가이드

## 1분 안에 시작하기

### 1단계: 환경 설정 (처음 한 번만)

Windows PowerShell 또는 명령 프롬프트를 열고 프로젝트 디렉토리로 이동한 후:

```bash
setup.bat
```

이 명령은 다음을 자동으로 수행합니다:
- ✅ Python 가상환경 생성
- ✅ 필요한 패키지 설치 (Flask, QuantLib, pandas 등)
- ✅ SQLite 데이터베이스 생성
- ✅ 2025년 11월 샘플 데이터 생성 (20 영업일 × 13 만기)

### 2단계: 애플리케이션 실행

```bash
run_all.bat
```

이 명령은:
- 백엔드 서버(Flask)를 시작합니다 → http://localhost:5000
- 프론트엔드 앱(React)을 시작합니다 → http://localhost:3000

### 3단계: 웹 브라우저에서 사용

브라우저가 자동으로 열리며 `http://localhost:3000`에 접속됩니다.

---

## 주요 기능 사용법

### 📅 날짜 선택하기
1. 상단의 **날짜 선택** 드롭다운 클릭
2. 2025년 11월의 영업일 중 하나 선택
3. 자동으로 해당 날짜의 IRS 금리 데이터가 로드됨

### 📊 금리 데이터 편집

#### 방법 1: 직접 입력
- 스프레드시트 셀을 더블클릭하여 편집
- **Tenor**: `3M`, `6M`, `1Y`, `2Y`, `5Y`, `10Y` 등
- **Rate**: 퍼센트 단위 (예: 3.5)

#### 방법 2: 엑셀 복사/붙여넣기
1. 엑셀에서 데이터 복사 (**Ctrl+C**)
2. 스프레드시트의 첫 번째 셀 클릭
3. 붙여넣기 (**Ctrl+V**)

**예제 데이터 (엑셀 형식):**
```
3M    3.20
6M    3.25
1Y    3.35
2Y    3.50
3Y    3.60
5Y    3.70
7Y    3.75
10Y   3.80
```

### 🚀 Bootstrap 실행

1. 금리 데이터를 입력/편집한 후
2. **"🚀 Bootstrap"** 버튼 클릭
3. 계산이 완료되면 아래에 결과가 표시됩니다:
   - **차트**: Zero Rate(파란색) 및 Forward Rate(빨간색)
   - **테이블**: 만기별 상세 금리 값

---

## 샘플 데이터

프로젝트는 2025년 11월의 KRW IRS 금리 데이터를 포함합니다:

### 만기 구조
- 단기: 3M, 6M, 9M
- 중기: 1Y, 18M, 2Y, 3Y, 4Y, 5Y
- 장기: 7Y, 10Y, 15Y, 20Y

### 금리 범위
- 3개월: 약 3.20%
- 1년: 약 3.35%
- 5년: 약 3.70%
- 10년: 약 3.80%
- 20년: 약 3.90%

---

## 문제 해결

### 포트가 이미 사용 중인 경우

**Backend (포트 5000):**
```powershell
# 사용 중인 프로세스 확인
Get-Process -Id (Get-NetTCPConnection -LocalPort 5000).OwningProcess

# 프로세스 종료
Stop-Process -Id <PID> -Force
```

**Frontend (포트 3000):**
```powershell
Get-Process -Id (Get-NetTCPConnection -LocalPort 3000).OwningProcess
Stop-Process -Id <PID> -Force
```

### QuantLib 설치 실패

Windows에서 QuantLib 설치가 실패하는 경우:

1. Visual C++ 재배포 패키지 설치
2. 또는 미리 컴파일된 wheel 다운로드:
   https://www.lfd.uci.edu/~gohlke/pythonlibs/#quantlib

### 데이터베이스 초기화

데이터를 초기 상태로 되돌리려면:

```bash
cd backend
python init_db.py
```

---

## API 엔드포인트

Backend는 다음 REST API를 제공합니다:

| Method | Endpoint | 설명 |
|--------|----------|------|
| GET | `/api/dates` | 사용 가능한 날짜 목록 |
| GET | `/api/rates/<date>` | 특정 날짜의 금리 데이터 |
| POST | `/api/bootstrap` | IRS 부트스트래핑 수행 |
| POST | `/api/rates` | 새 금리 데이터 저장 |
| GET | `/health` | 서버 상태 확인 |

### API 테스트 (PowerShell)

```powershell
# 날짜 목록 조회
Invoke-RestMethod -Uri "http://localhost:5000/api/dates"

# 특정 날짜의 금리 조회
Invoke-RestMethod -Uri "http://localhost:5000/api/rates/2025-11-03"

# 헬스체크
Invoke-RestMethod -Uri "http://localhost:5000/health"
```

---

## 개발자 모드

### Backend만 실행
```bash
start_backend.bat
```

### Frontend만 실행
```bash
start_frontend.bat
```

### 로그 확인
- Backend 로그: Flask 콘솔 창에서 실시간 확인
- Frontend 로그: React 개발 서버 콘솔 및 브라우저 개발자 도구

---

## 다음 단계

### 커스터마이징
- `backend/init_db.py`: 샘플 데이터 수정
- `frontend/src/App.js`: UI 커스터마이징
- `backend/irs_calculator.py`: 계산 로직 조정

### 기능 확장 아이디어
- [ ] 여러 통화 지원 (USD, EUR, JPY)
- [ ] 히스토리컬 데이터 차트
- [ ] 금리 비교 기능
- [ ] 데이터 내보내기 (Excel, CSV)
- [ ] 사용자 인증 시스템
- [ ] 실시간 시장 데이터 연동

---

## 지원 및 문의

프로젝트 디렉토리 구조:
```
spreadsheet_dashboard/
├── backend/           # Flask API 서버
├── frontend/          # React 웹 앱
├── venv/             # Python 가상환경
├── *.bat             # Windows 실행 스크립트
└── README.md         # 프로젝트 개요
```

추가 도움이 필요하시면 `USAGE_GUIDE.md`를 참조하세요.

