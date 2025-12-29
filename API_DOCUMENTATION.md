# API 문서

KRW IRS Bootstrapping Dashboard의 REST API 문서입니다.

## Base URL

```
http://localhost:5000
```

---

## 엔드포인트

### 1. 서버 헬스체크

#### `GET /health`

서버가 정상적으로 실행 중인지 확인합니다.

**Response:**
```json
{
  "status": "healthy"
}
```

**예제:**
```powershell
Invoke-RestMethod -Uri "http://localhost:5000/health"
```

---

### 2. 사용 가능한 날짜 목록 조회

#### `GET /api/dates`

데이터베이스에 저장된 모든 날짜 목록을 반환합니다.

**Response:**
```json
[
  "2025-11-03",
  "2025-11-04",
  "2025-11-05",
  ...
]
```

**예제:**
```powershell
Invoke-RestMethod -Uri "http://localhost:5000/api/dates"
```

---

### 3. 특정 날짜의 금리 데이터 조회

#### `GET /api/rates/<date>`

특정 날짜의 IRS 금리 데이터를 조회합니다.

**Parameters:**
- `date` (path parameter): 날짜 (YYYY-MM-DD 형식)

**Response:**
```json
[
  {
    "tenor": "3M",
    "rate": 3.1907
  },
  {
    "tenor": "6M",
    "rate": 3.2265
  },
  {
    "tenor": "1Y",
    "rate": 3.3615
  },
  ...
]
```

**예제:**
```powershell
$rates = Invoke-RestMethod -Uri "http://localhost:5000/api/rates/2025-11-03"
$rates | Format-Table
```

---

### 4. IRS Bootstrap 계산

#### `POST /api/bootstrap`

주어진 금리 데이터로 부트스트래핑을 수행하여 Zero Rate 및 Forward Rate를 계산합니다.

**Request Body:**
```json
{
  "valueDate": "2025-11-03",
  "rates": [
    {
      "tenor": "3M",
      "rate": 3.20
    },
    {
      "tenor": "6M",
      "rate": 3.25
    },
    {
      "tenor": "1Y",
      "rate": 3.35
    },
    {
      "tenor": "2Y",
      "rate": 3.50
    },
    {
      "tenor": "5Y",
      "rate": 3.70
    },
    {
      "tenor": "10Y",
      "rate": 3.80
    }
  ]
}
```

**Response:**
```json
{
  "zeroRates": [
    {
      "tenor": "3M",
      "years": 0.25,
      "rate": 3.2015
    },
    {
      "tenor": "6M",
      "years": 0.5,
      "rate": 3.2523
    },
    ...
  ],
  "forwardRates": [
    {
      "tenor": "3M",
      "years": 0.25,
      "rate": 3.2105
    },
    {
      "tenor": "6M",
      "years": 0.5,
      "rate": 3.2734
    },
    ...
  ],
  "discountFactors": [
    {
      "tenor": "3M",
      "years": 0.25,
      "df": 0.992034
    },
    ...
  ]
}
```

**예제 (PowerShell):**
```powershell
$body = @{
    valueDate = "2025-11-03"
    rates = @(
        @{ tenor = "3M"; rate = 3.20 },
        @{ tenor = "6M"; rate = 3.25 },
        @{ tenor = "1Y"; rate = 3.35 },
        @{ tenor = "2Y"; rate = 3.50 },
        @{ tenor = "5Y"; rate = 3.70 },
        @{ tenor = "10Y"; rate = 3.80 }
    )
} | ConvertTo-Json

$result = Invoke-RestMethod -Uri "http://localhost:5000/api/bootstrap" `
    -Method Post `
    -Body $body `
    -ContentType "application/json"

$result.zeroRates | Format-Table
```

**예제 (curl):**
```bash
curl -X POST http://localhost:5000/api/bootstrap \
  -H "Content-Type: application/json" \
  -d '{
    "valueDate": "2025-11-03",
    "rates": [
      {"tenor": "3M", "rate": 3.20},
      {"tenor": "6M", "rate": 3.25},
      {"tenor": "1Y", "rate": 3.35},
      {"tenor": "2Y", "rate": 3.50},
      {"tenor": "5Y", "rate": 3.70},
      {"tenor": "10Y", "rate": 3.80}
    ]
  }'
```

---

### 5. 금리 데이터 저장

#### `POST /api/rates`

새로운 금리 데이터를 데이터베이스에 저장합니다. 같은 날짜의 기존 데이터는 삭제됩니다.

**Request Body:**
```json
{
  "date": "2025-11-03",
  "rates": [
    {
      "tenor": "3M",
      "rate": 3.20
    },
    {
      "tenor": "6M",
      "rate": 3.25
    },
    ...
  ]
}
```

**Response:**
```json
{
  "success": true
}
```

**예제 (PowerShell):**
```powershell
$body = @{
    date = "2025-11-03"
    rates = @(
        @{ tenor = "3M"; rate = 3.20 },
        @{ tenor = "6M"; rate = 3.25 },
        @{ tenor = "1Y"; rate = 3.35 }
    )
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:5000/api/rates" `
    -Method Post `
    -Body $body `
    -ContentType "application/json"
```

---

## 에러 응답

API 에러 발생 시 다음과 같은 형식으로 응답합니다:

```json
{
  "error": "에러 메시지"
}
```

**HTTP 상태 코드:**
- `200`: 성공
- `400`: 잘못된 요청 (파라미터 오류, 계산 실패 등)
- `404`: 리소스를 찾을 수 없음
- `500`: 서버 내부 오류

---

## 데이터 형식

### Tenor 형식
- **개월**: `3M`, `6M`, `9M`
- **년**: `1Y`, `2Y`, `3Y`, `5Y`, `7Y`, `10Y`, `15Y`, `20Y`
- **혼합**: `18M` (1.5년)

### Rate 형식
- 퍼센트 단위의 실수
- 예: `3.5` (3.5%)
- 소수점 4자리까지 지원

### Date 형식
- ISO 8601 형식: `YYYY-MM-DD`
- 예: `2025-11-03`

---

## Bootstrap 알고리즘

QuantLib을 사용한 Piecewise Log-Cubic Discount Curve 구성:

1. **입력**: 만기별 IRS 금리 (Par Rate)
2. **처리**: 
   - Swap Rate Helper 생성
   - Discount Curve 부트스트래핑
   - Zero Rate 추출
   - Forward Rate 계산
3. **출력**: Zero Rate, Forward Rate, Discount Factor

### 계산 가정
- **Calendar**: South Korea
- **Day Count**: Actual/365 Fixed
- **Business Convention**: Modified Following
- **Fixed Leg Frequency**: Quarterly
- **Floating Leg**: Euribor 3M (KRW CD 대용)

---

## 성능 고려사항

- **Bootstrap 계산 시간**: 일반적으로 < 100ms
- **데이터베이스 조회**: < 10ms
- **동시 요청**: Flask 기본 설정 (단일 스레드)

프로덕션 환경에서는 Gunicorn 등의 WSGI 서버 사용을 권장합니다.

---

## 예제 시나리오

### 시나리오 1: 특정 날짜의 데이터로 Bootstrap

```powershell
# 1. 날짜 목록 조회
$dates = Invoke-RestMethod -Uri "http://localhost:5000/api/dates"
$selectedDate = $dates[0]

# 2. 해당 날짜의 금리 데이터 조회
$rates = Invoke-RestMethod -Uri "http://localhost:5000/api/rates/$selectedDate"

# 3. Bootstrap 수행
$body = @{
    valueDate = $selectedDate
    rates = $rates
} | ConvertTo-Json

$result = Invoke-RestMethod -Uri "http://localhost:5000/api/bootstrap" `
    -Method Post `
    -Body $body `
    -ContentType "application/json"

# 4. 결과 확인
Write-Host "Zero Rates:"
$result.zeroRates | Format-Table

Write-Host "Forward Rates:"
$result.forwardRates | Format-Table
```

### 시나리오 2: 커스텀 데이터로 Bootstrap

```powershell
$customRates = @{
    valueDate = "2025-11-15"
    rates = @(
        @{ tenor = "3M"; rate = 3.15 },
        @{ tenor = "6M"; rate = 3.20 },
        @{ tenor = "1Y"; rate = 3.30 },
        @{ tenor = "2Y"; rate = 3.45 },
        @{ tenor = "3Y"; rate = 3.55 },
        @{ tenor = "5Y"; rate = 3.65 },
        @{ tenor = "7Y"; rate = 3.72 },
        @{ tenor = "10Y"; rate = 3.78 }
    )
} | ConvertTo-Json

$result = Invoke-RestMethod -Uri "http://localhost:5000/api/bootstrap" `
    -Method Post `
    -Body $customRates `
    -ContentType "application/json"

# 결과를 CSV로 저장
$result.zeroRates | Export-Csv -Path "zero_rates.csv" -NoTypeInformation
```

---

## CORS 설정

Frontend가 Backend API를 호출할 수 있도록 CORS가 활성화되어 있습니다.

**허용된 Origin**: `http://localhost:3000` (개발 환경)

프로덕션 환경에서는 `backend/app.py`의 CORS 설정을 수정하세요:

```python
from flask_cors import CORS

app = Flask(__name__)
CORS(app, origins=['https://your-production-domain.com'])
```

