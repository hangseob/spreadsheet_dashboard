# 🐛 디버깅 가이드

Bootstrap 과정을 단계별로 디버깅하는 방법을 안내합니다.

---

## 📋 목차

1. [VS Code를 이용한 디버깅](#vs-code를-이용한-디버깅)
2. [PyCharm을 이용한 디버깅](#pycharm을-이용한-디버깅)
3. [Python pdb를 이용한 디버깅](#python-pdb를-이용한-디버깅)
4. [로그 확인](#로그-확인)
5. [주요 브레이크포인트 위치](#주요-브레이크포인트-위치)

---

## VS Code를 이용한 디버깅

### 1단계: 준비

이미 `.vscode/launch.json` 파일이 생성되어 있습니다.

### 2단계: 브레이크포인트 설정

**주요 위치:**

1. **`backend/irs_calculator.py`**
   - `Line 36`: Bootstrap 함수 시작
   - `Line 60`: 헬퍼 생성 루프
   - `Line 88`: Yield Curve 구성
   - `Line 100`: Zero Rate 계산

2. **`backend/app.py`**
   - `Line 59`: Bootstrap API 엔드포인트

### 3단계: 디버거 실행

1. **VS Code에서 F5 키를 누르거나**:
   - 좌측 사이드바에서 "Run and Debug" 아이콘 클릭 (벌레 모양)
   - "Python: Flask Backend" 선택
   - ▶️ 버튼 클릭

2. **브레이크포인트 설정 방법**:
   - 코드 라인 번호 왼쪽 클릭 (빨간 점이 표시됨)

3. **디버깅 중 단축키**:
   - `F5`: Continue (다음 브레이크포인트까지)
   - `F10`: Step Over (다음 줄로)
   - `F11`: Step Into (함수 안으로 들어가기)
   - `Shift+F11`: Step Out (함수에서 나오기)
   - `Shift+F5`: Stop Debugging

### 4단계: 웹 페이지에서 Bootstrap 실행

1. 브라우저에서 `standalone_dashboard.html` 열기
2. Bootstrap 버튼 클릭
3. VS Code에서 브레이크포인트에 멈춤

### 5단계: 변수 검사

**디버깅 패널에서 확인할 수 있는 것들:**

- **Variables 탭**: 현재 스코프의 모든 변수
- **Watch 탭**: 관심있는 표현식 추가
- **Call Stack**: 함수 호출 스택
- **Debug Console**: 파이썬 명령 실행

**유용한 Watch 표현식:**
```python
# 입력 데이터
rates_data
len(rates_data)

# QuantLib 객체
value_date
helpers
len(helpers)

# Curve 정보
curve.referenceDate()
curve.maxDate()

# 계산 결과
zero_rate * 100
df
forward_rate * 100
```

---

## PyCharm을 이용한 디버깅

### 1단계: Run Configuration 생성

1. **Run → Edit Configurations**
2. **+ → Python**
3. 설정:
   ```
   Name: Flask Backend Debug
   Script path: backend/app.py
   Python interpreter: 프로젝트 venv
   Working directory: C:\GitRepositories\spreadsheet_dashboard
   ```

### 2단계: 브레이크포인트 설정

- 코드 라인 번호 왼쪽 클릭

### 3단계: Debug 실행

- **Shift+F9** 또는 벌레 아이콘 클릭

---

## Python pdb를 이용한 디버깅

### 코드에 직접 브레이크포인트 추가

`backend/irs_calculator.py`에 다음 코드 추가:

```python
def bootstrap(self, value_date_str, rates_data):
    # ... 기존 코드 ...
    
    # 헬퍼 생성
    helpers = []
    
    import pdb; pdb.set_trace()  # 🔴 여기서 멈춤
    
    for idx, rate_entry in enumerate(rates_data):
        # ...
```

### pdb 명령어

```bash
# 한 줄 실행
n (next)

# 함수 안으로
s (step)

# 변수 출력
p variable_name
pp variable_name  # Pretty print

# 모든 로컬 변수
locals()

# 계속 실행
c (continue)

# 종료
q (quit)

# 도움말
h
```

### 실행

```bash
cd backend
python app.py
```

브라우저에서 Bootstrap 실행하면 터미널에 pdb 프롬프트 나타남

---

## 로그 확인

상세한 로그가 자동으로 출력됩니다.

### 콘솔에서 로그 보기

```bash
cd backend
python app.py
```

### 로그 레벨 조정

`backend/irs_calculator.py` 상단:

```python
# 더 자세한 로그
logging.basicConfig(level=logging.DEBUG)

# 덜 자세한 로그
logging.basicConfig(level=logging.INFO)

# 에러만
logging.basicConfig(level=logging.ERROR)
```

### 로그 파일로 저장

`backend/irs_calculator.py`:

```python
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('bootstrap_debug.log'),
        logging.StreamHandler()
    ]
)
```

---

## 주요 브레이크포인트 위치

### 🎯 핵심 단계별 브레이크포인트

#### 1. **입력 검증** (`irs_calculator.py:36`)
```python
def bootstrap(self, value_date_str, rates_data):
    # 🔴 브레이크포인트 1: 입력 데이터 확인
    logger.info(f"Starting Bootstrap Process")
```

**확인 사항:**
- `rates_data` 형식 확인
- `value_date_str` 유효성

#### 2. **날짜 설정** (`irs_calculator.py:51`)
```python
value_date = ql.Date(int(date_parts[2]), int(date_parts[1]), int(date_parts[0]))
ql.Settings.instance().evaluationDate = value_date
# 🔴 브레이크포인트 2: QuantLib 날짜 확인
```

**확인 사항:**
- `value_date` 올바른지
- `ql.Settings.instance().evaluationDate` 값

#### 3. **헬퍼 생성** (`irs_calculator.py:60`)
```python
for idx, rate_entry in enumerate(rates_data):
    # 🔴 브레이크포인트 3: 각 헬퍼 생성 과정
    tenor_str = rate_entry['tenor']
    rate = rate_entry['rate'] / 100.0
```

**확인 사항:**
- `tenor_str`, `rate` 값
- `helper` 객체 생성 성공 여부

#### 4. **Curve 구성** (`irs_calculator.py:88`)
```python
curve = ql.PiecewiseLogCubicDiscount(value_date, helpers, self.day_count)
# 🔴 브레이크포인트 4: Curve 생성
curve.enableExtrapolation()
```

**확인 사항:**
- `curve.referenceDate()`
- `curve.maxDate()`
- `curve.nodes()` - interpolation 포인트

#### 5. **Zero Rate 계산** (`irs_calculator.py:110`)
```python
zero_rate = curve.zeroRate(
    target_date,
    self.day_count,
    ql.Continuous
).rate()
# 🔴 브레이크포인트 5: 각 포인트의 Zero Rate
```

**확인 사항:**
- `target_date`
- `zero_rate` 값 (소수)
- `zero_rate * 100` (퍼센트)

#### 6. **Forward Rate 계산** (`irs_calculator.py:130`)
```python
forward_rate = curve.forwardRate(
    target_date,
    self.calendar.advance(target_date, ql.Period(1, ql.Months)),
    self.day_count,
    ql.Simple
).rate()
# 🔴 브레이크포인트 6: Forward Rate
```

---

## 🔍 디버깅 시나리오별 가이드

### 시나리오 1: "금리 곡선이 이상해요"

**브레이크포인트:**
1. `irs_calculator.py:60` - 입력 데이터 확인
2. `irs_calculator.py:88` - Curve 생성 후 `curve.nodes()` 확인

**Watch 추가:**
```python
[helper.quote().value() for helper in helpers]
curve.nodes()
```

### 시나리오 2: "특정 만기의 Zero Rate가 이상해요"

**브레이크포인트:**
1. `irs_calculator.py:110` - Zero Rate 계산 부분

**Conditional Breakpoint:**
```python
# Line 110에서 우클릭 → Add Conditional Breakpoint
tenor_str == '5Y'
```

### 시나리오 3: "QuantLib 에러가 나요"

**Try-Except 추가:**
```python
try:
    curve = ql.PiecewiseLogCubicDiscount(value_date, helpers, self.day_count)
except Exception as e:
    import pdb; pdb.set_trace()  # 에러 발생 시 디버깅
    raise
```

---

## 🎓 실전 디버깅 예제

### 예제: Bootstrap 전체 과정 추적

1. **VS Code에서 브레이크포인트 설정**:
   ```
   irs_calculator.py:36  (bootstrap 시작)
   irs_calculator.py:60  (헬퍼 루프)
   irs_calculator.py:88  (Curve 생성)
   irs_calculator.py:110 (Zero Rate 계산)
   ```

2. **F5로 디버거 실행**

3. **웹 페이지에서 Bootstrap 실행**

4. **각 단계에서 확인**:
   
   **Step 1** (Line 36):
   ```python
   # Debug Console에서
   >>> len(rates_data)
   13
   >>> rates_data[0]
   {'tenor': '3M', 'rate': 3.2}
   ```

   **Step 2** (Line 60):
   ```python
   >>> tenor_str
   '3M'
   >>> rate
   0.032
   >>> period
   3M
   ```

   **Step 3** (Line 88):
   ```python
   >>> len(helpers)
   13
   >>> curve.referenceDate()
   November 3rd, 2025
   ```

   **Step 4** (Line 110):
   ```python
   >>> target_date
   February 3rd, 2026
   >>> zero_rate * 100
   3.2145
   ```

---

## 💡 팁 & 트릭

### 1. Conditional Breakpoint
특정 조건일 때만 멈추기:
```python
# 우클릭 → Add Conditional Breakpoint
tenor_str == '10Y' and rate > 0.04
```

### 2. Logpoint
코드 수정 없이 로그 출력:
```python
# 우클릭 → Add Logpoint
Zero rate for {tenor_str}: {zero_rate * 100}
```

### 3. 함수 호출 추적
```python
import sys
import traceback

# 특정 위치에서
traceback.print_stack()
```

### 4. 시간 측정
```python
import time

start = time.time()
# ... 코드 ...
print(f"Elapsed: {time.time() - start:.4f}s")
```

---

## 🚨 일반적인 문제 해결

### 문제 1: "브레이크포인트가 작동하지 않아요"

**해결책:**
- Python 인터프리터가 올바른지 확인
- `justMyCode: false`로 설정하여 라이브러리 코드도 디버깅

### 문제 2: "디버거가 너무 느려요"

**해결책:**
- `justMyCode: true` 유지
- 불필요한 Watch 제거
- Conditional Breakpoint 활용

### 문제 3: "QuantLib 내부를 보고 싶어요"

**해결책:**
```json
// launch.json
"justMyCode": false
```

그러나 QuantLib은 C++ 확장이므로 Python 레벨에서는 제한적

---

## 📚 추가 자료

### QuantLib 디버깅 팁
- [QuantLib Python Cookbook](https://quantlib-python-docs.readthedocs.io/)
- [QuantLib Source Browser](https://github.com/lballabio/QuantLib)

### VS Code 디버깅
- [공식 문서](https://code.visualstudio.com/docs/python/debugging)

### Python 디버깅
- [pdb 문서](https://docs.python.org/3/library/pdb.html)

---

## 🎯 빠른 시작 체크리스트

- [ ] VS Code 설치됨
- [ ] Python 확장 설치됨
- [ ] `.vscode/launch.json` 생성됨
- [ ] 브레이크포인트 설정함
- [ ] F5로 디버거 실행함
- [ ] 웹에서 Bootstrap 실행함
- [ ] 변수 확인함
- [ ] Step through 코드 실행함

---

**Happy Debugging! 🐛🔍**

