# 프로젝트 요약

## 🎯 프로젝트 개요

**KRW IRS Bootstrapping Dashboard**는 금융 금리 데이터를 관리하고 QuantLib을 이용한 이자율 스왑(IRS) 부트스트래핑을 수행하는 웹 기반 대시보드입니다.

---

## ✨ 주요 기능

### 1. 데이터 관리
- ✅ SQLite 데이터베이스에 일자별 금리 데이터 저장
- ✅ 2025년 11월 한 달간의 KRW IRS 샘플 데이터 (20 영업일)
- ✅ 13개 만기 구조: 3M, 6M, 9M, 1Y, 18M, 2Y, 3Y, 4Y, 5Y, 7Y, 10Y, 15Y, 20Y

### 2. 스프레드시트 인터페이스
- ✅ 엑셀과 호환되는 웹 기반 스프레드시트 (Handsontable)
- ✅ 엑셀에서 복사/붙여넣기 지원
- ✅ 실시간 데이터 편집

### 3. IRS Bootstrapping
- ✅ QuantLib을 이용한 정교한 금리 곡선 구성
- ✅ Piecewise Log-Cubic Discount Curve 방식
- ✅ Zero Rate 및 Instantaneous Forward Rate 계산

### 4. 시각화
- ✅ 대화형 차트 (Chart.js)
- ✅ Zero Rate 및 Forward Rate 동시 표시
- ✅ 만기별 상세 데이터 테이블

---

## 🏗️ 기술 스택

### Backend
| 기술 | 버전 | 용도 |
|------|------|------|
| Python | 3.12+ | 백엔드 언어 |
| Flask | 3.0.0 | REST API 서버 |
| QuantLib | 1.32 | 금융 계산 라이브러리 |
| SQLite | 3 | 데이터베이스 |
| NumPy | 1.26.2 | 수치 계산 |
| Pandas | 2.1.4 | 데이터 처리 |

### Frontend
| 기술 | 버전 | 용도 |
|------|------|------|
| React | 18.2.0 | UI 프레임워크 |
| Handsontable | 14.0.0 | 스프레드시트 컴포넌트 |
| Chart.js | 4.4.0 | 차트 라이브러리 |
| Axios | 1.6.2 | HTTP 클라이언트 |

---

## 📁 프로젝트 구조

```
spreadsheet_dashboard/
│
├── backend/                      # Flask Backend
│   ├── app.py                   # Flask API 서버
│   ├── irs_calculator.py        # QuantLib 계산 로직
│   ├── init_db.py               # 데이터베이스 초기화
│   ├── config.py                # 설정 파일
│   └── financial_data.db        # SQLite 데이터베이스
│
├── frontend/                     # React Frontend
│   ├── public/
│   │   └── index.html           # HTML 템플릿
│   ├── src/
│   │   ├── App.js               # 메인 컴포넌트
│   │   ├── App.css              # 스타일시트
│   │   ├── index.js             # 진입점
│   │   └── index.css            # 글로벌 스타일
│   └── package.json             # NPM 의존성
│
├── venv/                         # Python 가상환경
│
├── setup.bat                     # 초기 설정 스크립트
├── start_backend.bat             # Backend 실행
├── start_frontend.bat            # Frontend 실행
├── run_all.bat                   # 모든 서비스 실행
│
├── requirements.txt              # Python 의존성
├── .gitignore                    # Git 무시 파일
│
├── README.md                     # 프로젝트 개요
├── QUICKSTART.md                 # 빠른 시작 가이드
├── USAGE_GUIDE.md                # 상세 사용 가이드
├── API_DOCUMENTATION.md          # API 문서
└── PROJECT_SUMMARY.md            # 이 파일
```

---

## 🚀 빠른 시작

### 1. 초기 설정
```bash
setup.bat
```

### 2. 실행
```bash
run_all.bat
```

### 3. 접속
```
http://localhost:3000
```

---

## 📊 데이터 구조

### 데이터베이스 스키마

**테이블: `irs_rates`**

| 컬럼 | 타입 | 설명 |
|------|------|------|
| id | INTEGER | Primary Key (자동 증가) |
| date | TEXT | 날짜 (YYYY-MM-DD) |
| tenor | TEXT | 만기 (3M, 1Y 등) |
| rate | REAL | 금리 (퍼센트) |
| created_at | TIMESTAMP | 생성 시각 |

**제약조건**: `UNIQUE(date, tenor)`

### 샘플 데이터

```sql
SELECT * FROM irs_rates WHERE date = '2025-11-03' LIMIT 5;

-- 결과:
-- tenor | rate
-- ------|-------
-- 3M    | 3.1907
-- 6M    | 3.2265
-- 9M    | 3.2605
-- 1Y    | 3.3615
-- 18M   | 3.4085
```

---

## 🔧 API 엔드포인트

| Method | Endpoint | 설명 |
|--------|----------|------|
| GET | `/health` | 서버 상태 확인 |
| GET | `/api/dates` | 사용 가능한 날짜 목록 |
| GET | `/api/rates/<date>` | 특정 날짜의 금리 데이터 |
| POST | `/api/bootstrap` | IRS 부트스트래핑 수행 |
| POST | `/api/rates` | 새 금리 데이터 저장 |

자세한 내용은 `API_DOCUMENTATION.md` 참조

---

## 🧮 Bootstrap 알고리즘

### QuantLib 설정
- **Calendar**: South Korea
- **Day Count Convention**: Actual/365 Fixed
- **Business Convention**: Modified Following
- **Fixed Leg Frequency**: Quarterly
- **Floating Index**: Euribor 3M (KRW CD 대용)

### 계산 프로세스
1. 입력 금리로 Swap Rate Helper 생성
2. Piecewise Log-Cubic Discount Curve 구성
3. Zero Rate 추출 (Continuous Compounding)
4. Instantaneous Forward Rate 계산 (1M forward)
5. Discount Factor 계산

### 수식

**Zero Rate:**
```
r_zero(T) = -ln(DF(T)) / T
```

**Forward Rate:**
```
f(t,T) = -∂ln(DF(T)) / ∂T
```

---

## 📈 UI 스크린샷 설명

### 메인 대시보드
1. **헤더**: 타이틀 및 설명
2. **컨트롤 패널**: 날짜 선택 및 액션 버튼
3. **스프레드시트**: 금리 데이터 입력/편집
4. **차트**: Zero Rate 및 Forward Rate 시각화
5. **결과 테이블**: 계산된 금리 상세 정보

---

## 🎨 디자인 특징

### 색상 테마
- **Primary Gradient**: #667eea → #764ba2 (보라색 그라데이션)
- **Chart Colors**:
  - Zero Rate: 청록색 (rgb(75, 192, 192))
  - Forward Rate: 분홍색 (rgb(255, 99, 132))

### 반응형 디자인
- 데스크톱, 태블릿, 모바일 지원
- 미디어 쿼리: `@media (max-width: 768px)`

---

## 🧪 테스트 방법

### Backend 테스트

```powershell
# 서버 상태 확인
Invoke-RestMethod -Uri "http://localhost:5000/health"

# 날짜 목록 조회
Invoke-RestMethod -Uri "http://localhost:5000/api/dates"

# 금리 데이터 조회
Invoke-RestMethod -Uri "http://localhost:5000/api/rates/2025-11-03"
```

### Frontend 테스트
1. 브라우저에서 `http://localhost:3000` 접속
2. 날짜 선택
3. 데이터 편집
4. Bootstrap 실행
5. 결과 확인

---

## 📦 배포 고려사항

### Production 설정

**Backend:**
- Gunicorn 또는 uWSGI 사용
- 환경 변수로 설정 관리
- HTTPS 적용
- CORS 도메인 제한

**Frontend:**
- `npm run build`로 프로덕션 빌드
- Nginx 또는 Apache로 정적 파일 서빙
- API URL 환경 변수 설정

**데이터베이스:**
- 프로덕션에서는 PostgreSQL 또는 MySQL 고려
- 백업 전략 수립
- 인덱스 최적화

---

## 🔐 보안 고려사항

- [ ] API 인증/인가 추가 (JWT 등)
- [ ] SQL Injection 방지 (Parameterized Query 사용 중)
- [ ] XSS 방지 (React의 기본 보호 활용)
- [ ] CSRF 토큰 추가
- [ ] Rate Limiting
- [ ] HTTPS 강제

---

## 🚧 향후 개선 사항

### 기능 추가
- [ ] 여러 통화 지원 (USD, EUR, JPY)
- [ ] 히스토리컬 데이터 차트
- [ ] 금리 곡선 비교 기능
- [ ] 데이터 내보내기 (Excel, CSV)
- [ ] 실시간 시장 데이터 연동 (Bloomberg, Reuters API)

### 기술 개선
- [ ] WebSocket을 이용한 실시간 업데이트
- [ ] Redis 캐싱
- [ ] 비동기 처리 (Celery)
- [ ] 단위 테스트 및 통합 테스트
- [ ] CI/CD 파이프라인
- [ ] Docker 컨테이너화

### UI/UX 개선
- [ ] 다크 모드
- [ ] 다국어 지원
- [ ] 키보드 단축키
- [ ] 데이터 유효성 검사 강화
- [ ] 로딩 인디케이터 개선

---

## 📝 개발 노트

### 개발 환경
- **OS**: Windows 10/11
- **Python**: 3.12.7
- **Node.js**: 18+ (권장)
- **IDE**: VS Code, PyCharm 등

### 알려진 이슈
1. Windows에서 QuantLib 설치 시 Visual C++ 재배포 패키지 필요
2. PowerShell에서 `&&` 연산자 미지원 → `;` 사용
3. 한글 출력 시 인코딩 이슈 → UTF-8 설정 필요

### 해결 방법
- `init_db.py`에서 특수문자(✓) 제거
- Batch 스크립트로 실행 자동화
- 데이터베이스 경로를 절대 경로로 설정

---

## 📚 참고 자료

### QuantLib
- [QuantLib 공식 문서](https://www.quantlib.org/)
- [QuantLib Python Cookbook](https://quantlib-python-docs.readthedocs.io/)

### Flask
- [Flask 공식 문서](https://flask.palletsprojects.com/)
- [Flask-CORS](https://flask-cors.readthedocs.io/)

### React
- [React 공식 문서](https://react.dev/)
- [Handsontable](https://handsontable.com/)
- [Chart.js](https://www.chartjs.org/)

### 금융 이론
- Interest Rate Swaps
- Bootstrapping Yield Curves
- Forward Rate Agreements

---

## 👥 기여 방법

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

---

## 📄 라이센스

이 프로젝트는 교육 및 데모 목적으로 제작되었습니다.

---

## 🙏 감사의 말

- **QuantLib**: 강력한 금융 계산 라이브러리
- **Handsontable**: 훌륭한 스프레드시트 컴포넌트
- **Chart.js**: 아름다운 차트 라이브러리
- **Flask & React**: 견고한 웹 개발 프레임워크

---

## 📞 연락처

프로젝트에 대한 질문이나 제안사항이 있으시면 이슈를 생성해주세요.

**프로젝트 생성일**: 2025년 12월 29일
**버전**: 1.0.0

