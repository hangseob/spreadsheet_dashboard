# 🏦 KRW IRS Bootstrapping Dashboard

[![Python](https://img.shields.io/badge/Python-3.12+-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg)](https://flask.palletsprojects.com/)
[![React](https://img.shields.io/badge/React-18.2.0-blue.svg)](https://react.dev/)
[![QuantLib](https://img.shields.io/badge/QuantLib-1.32-orange.svg)](https://www.quantlib.org/)

웹 기반 금융 계산기 대시보드로, **KRW IRS (Interest Rate Swap)** 금리 데이터를 관리하고 **QuantLib**을 이용한 부트스트래핑을 수행합니다.

![Dashboard Preview](https://via.placeholder.com/800x400?text=KRW+IRS+Dashboard+Preview)

---

## ✨ 주요 기능

### 📊 데이터 관리
- SQLite 데이터베이스에 일자별 금융상품 금리 데이터 저장
- 2025년 11월 한 달간의 KRW IRS 샘플 데이터 포함
- 13개 만기 구조: 3M, 6M, 9M, 1Y, 18M, 2Y, 3Y, 4Y, 5Y, 7Y, 10Y, 15Y, 20Y

### 📋 스프레드시트 인터페이스
- 엑셀과 완벽 호환되는 웹 기반 스프레드시트 (Handsontable)
- 엑셀에서 **복사/붙여넣기** 지원
- 실시간 데이터 편집 및 유효성 검사

### 🧮 IRS Bootstrapping
- QuantLib을 이용한 정교한 금리 곡선 구성
- Piecewise Log-Cubic Discount Curve 방식
- Zero Rate 및 Instantaneous Forward Rate 계산

### 📈 시각화
- 대화형 차트로 Zero Rate 및 Forward Rate 동시 표시
- 만기별 상세 데이터 테이블
- 아름다운 그라데이션 UI

---

## 🚀 빠른 시작

### 1단계: 초기 설정 (처음 한 번만)

```bash
setup.bat
```

이 명령은 다음을 자동으로 수행합니다:
- ✅ Python 가상환경 생성
- ✅ 필요한 패키지 설치
- ✅ 데이터베이스 생성 및 샘플 데이터 추가

### 2단계: 애플리케이션 실행

```bash
run_all.bat
```

### 3단계: 웹 브라우저에서 접속

```
http://localhost:3000
```

---

## 📖 문서

- **[빠른 시작 가이드](QUICKSTART.md)** - 1분 안에 시작하기
- **[사용 가이드](USAGE_GUIDE.md)** - 상세한 사용 방법
- **[API 문서](API_DOCUMENTATION.md)** - REST API 레퍼런스
- **[프로젝트 요약](PROJECT_SUMMARY.md)** - 기술 스택 및 아키텍처

---

## 🎯 사용 예시

### 1. 날짜별 금리 데이터 조회
```javascript
// 2025년 11월 3일의 금리 데이터
GET /api/rates/2025-11-03

// 응답
[
  {"tenor": "3M", "rate": 3.1907},
  {"tenor": "6M", "rate": 3.2265},
  {"tenor": "1Y", "rate": 3.3615},
  ...
]
```

### 2. Bootstrap 계산
```javascript
POST /api/bootstrap
{
  "valueDate": "2025-11-03",
  "rates": [
    {"tenor": "3M", "rate": 3.20},
    {"tenor": "1Y", "rate": 3.35},
    {"tenor": "5Y", "rate": 3.70},
    {"tenor": "10Y", "rate": 3.80}
  ]
}
```

### 3. 엑셀 데이터 붙여넣기
1. 엑셀에서 데이터 복사 (Ctrl+C)
2. 스프레드시트 클릭
3. 붙여넣기 (Ctrl+V)
4. Bootstrap 버튼 클릭

---

## 🛠️ 기술 스택

### Backend
- **Python 3.12+** - 프로그래밍 언어
- **Flask 3.0** - REST API 서버
- **QuantLib 1.32** - 금융 계산 라이브러리
- **SQLite** - 데이터베이스
- **NumPy & Pandas** - 데이터 처리

### Frontend
- **React 18** - UI 프레임워크
- **Handsontable 14** - 스프레드시트 컴포넌트
- **Chart.js 4** - 차트 라이브러리
- **Axios** - HTTP 클라이언트

---

## 📁 프로젝트 구조

```
spreadsheet_dashboard/
├── backend/              # Flask Backend
│   ├── app.py           # API 서버
│   ├── irs_calculator.py # QuantLib 로직
│   └── init_db.py       # DB 초기화
├── frontend/            # React Frontend
│   ├── src/
│   │   ├── App.js       # 메인 컴포넌트
│   │   └── App.css      # 스타일
│   └── package.json
├── setup.bat            # 초기 설정
├── run_all.bat          # 모든 서비스 실행
└── requirements.txt     # Python 의존성
```

---

## 🧪 API 테스트

### PowerShell에서 테스트

```powershell
# 서버 상태 확인
Invoke-RestMethod -Uri "http://localhost:5000/health"

# 날짜 목록 조회
Invoke-RestMethod -Uri "http://localhost:5000/api/dates"

# 금리 데이터 조회
$rates = Invoke-RestMethod -Uri "http://localhost:5000/api/rates/2025-11-03"
$rates | Format-Table
```

---

## 🔧 문제 해결

### QuantLib 설치 오류
Windows에서 QuantLib 설치가 실패하는 경우:
1. Visual C++ 재배포 패키지 설치
2. 또는 미리 컴파일된 wheel 다운로드

### 포트 충돌
```powershell
# 포트 5000 사용 프로세스 종료
Get-Process -Id (Get-NetTCPConnection -LocalPort 5000).OwningProcess | Stop-Process
```

### 데이터베이스 재초기화
```bash
cd backend
python init_db.py
```

---

## 🎨 스크린샷

### 메인 대시보드
- 날짜 선택 및 금리 데이터 입력
- 엑셀 호환 스프레드시트

### Bootstrap 결과
- Zero Rate 및 Forward Rate 차트
- 만기별 상세 데이터 테이블

---

## 🚧 향후 계획

- [ ] 여러 통화 지원 (USD, EUR, JPY)
- [ ] 히스토리컬 데이터 차트
- [ ] 실시간 시장 데이터 연동
- [ ] 데이터 내보내기 (Excel, CSV)
- [ ] 사용자 인증 시스템
- [ ] Docker 컨테이너화

---

## 📄 라이센스

이 프로젝트는 교육 및 데모 목적으로 제작되었습니다.

---

## 🙏 감사의 말

- **QuantLib** - 강력한 금융 계산 라이브러리
- **Handsontable** - 훌륭한 스프레드시트 컴포넌트
- **Chart.js** - 아름다운 차트 라이브러리

---

## 📞 지원

문제가 발생하거나 질문이 있으시면 이슈를 생성해주세요.

**프로젝트 버전**: 1.0.0  
**최종 업데이트**: 2025년 12월 29일

