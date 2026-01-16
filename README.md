# 🔬 실험 프로토콜 명령어 생성기 사용 설명서

## 📋 목차

1. [소개](#-소개)
2. [시작하기](#-시작하기)
3. [기본 사용법](#-기본-사용법)
4. [고급 기능](#-고급-기능)
5. [CSV 출력 형식](#-csv-출력-형식)
6. [FAQ](#-faq)

---

## 🎯 소개

실험 프로토콜 명령어 생성기는 배터리 실험을 위한 프로토콜 명령어를 자동으로 생성하고 CSV 파일로 저장하는 도구입니다! 🚀

### 주요 기능 ✨

- 📝 다양한 실험 템플릿 지원
- 🎲 범위 기반 랜덤 값 생성
- 📊 실험 타입별 CSV 파일 자동 생성
- 🎨 직관적인 드래그 앤 드롭 인터페이스
- 🔄 실험 순서 자유롭게 조정

---

## 🚀 시작하기

### 시스템 요구사항

- Windows 10 이상
- Python 3.7 이상 (소스 코드 실행 시)
- 또는 실행 파일(.exe) 사용

### 실행 방법

#### 방법 1: 실행 파일 사용 (권장) 💻

1. `ExperimentProtocolGenerator.exe` 파일을 더블클릭합니다
2. 프로그램이 자동으로 실행됩니다! 🎉

#### 방법 2: Python으로 실행

```bash
python test.py
```

---

## 📖 기본 사용법

### 1단계: 전역 설정 입력 📝

프로그램 상단의 **전역 설정** 섹션에서 다음 정보를 입력합니다:

| 항목 | 설명 | 기본값 |
|------|------|--------|
| `model_type` | 모델 타입 | LFP |
| `chemistry` | 화학 조성 | Prada2013 |
| `temperature` | 온도 | (사용자 입력) |
| `num_points` | 데이터 포인트 수 | 100 |
| `parameter_overrides` | 파라미터 오버라이드 (JSON) | (기본값 제공) |
| `model_options` | 모델 옵션 (JSON) | (기본값 제공) |

```mermaid
graph TD
    A[프로그램 시작] --> B[전역 설정 입력]
    B --> C[실험 타입 추가]
    C --> D[템플릿 선택]
    D --> E[범위 입력]
    E --> F[문장 생성]
    F --> G[CSV 저장]
```

### 2단계: 실험 타입 추가 ➕

1. **"실험 타입 추가"** 버튼을 클릭합니다
2. 새로운 실험 타입이 생성됩니다
3. 여러 실험 타입을 추가할 수 있습니다! 🎯

### 3단계: 템플릿 선택 및 순서 지정 🎨

#### 템플릿 선택

왼쪽 패널에서 원하는 템플릿을 체크박스로 선택합니다:

- ✅ Discharge at {C-rate} until {voltage}V
- ✅ Charge at {C-rate} until {voltage}V
- ✅ Discharge at {C-rate} for {time} {unit}
- ✅ Charge at {C-rate} for {time} {unit}
- ✅ Discharge at {current}A until {voltage}V
- ✅ Charge at {current}A until {voltage}V
- ✅ Rest for {time} {unit}
- ✅ Hold at {voltage}V until {current}

#### 순서 지정 🎯

오른쪽 패널의 **"템플릿 실행 순서"** 리스트에서:

1. 템플릿을 **드래그 앤 드롭**하여 순서를 변경합니다
2. 예: Discharge → Charge → Rest → Charge 순서로 배치 가능! 🔄

```mermaid
sequenceDiagram
    participant U as 사용자
    participant C as 체크박스
    participant L as 순서 리스트
    participant G as 생성기
    
    U->>C: 템플릿 선택
    C->>L: 리스트에 추가
    U->>L: 드래그로 순서 변경
    U->>G: 문장 생성 클릭
    G->>G: 순서대로 문장 생성
    G->>U: 결과 표시
```

### 4단계: 범위 입력 📊

선택한 각 템플릿에 대해 범위를 입력합니다:

#### 예시: "Discharge at {C-rate} until {voltage}V"

- **C-rate 범위**: 최소값 ~ 최대값 (예: 3.6 ~ 6.0)
- **전압 범위**: 최소값 ~ 최대값 (예: 4.0 ~ 80.0)

#### 예시: "Rest for {time} {unit}"

- **시간 범위**: 최소값 ~ 최대값 (예: 1 ~ 2)
- **단위**: minutes / hours / seconds 선택

### 5단계: 문장 생성 🎲

1. **"각 템플릿당 생성할 문장 개수"**를 입력합니다 (예: 20)
2. **"문장 생성"** 버튼을 클릭합니다
3. 각 템플릿에서 1개씩 뽑아서 조합한 문장들이 생성됩니다! ✨

```mermaid
graph LR
    A[템플릿 1<br/>범위: 3.6~6.0] --> D[랜덤 값 생성]
    B[템플릿 2<br/>범위: 4.0~80.0] --> D
    C[템플릿 3<br/>범위: 1~2 hours] --> D
    D --> E[조합된 문장<br/>예: Discharge at 4.2C until 20.3V,<br/>Charge at 1C until 2.0V,<br/>Rest for 1.5 hours]
```

### 6단계: CSV 저장 💾

1. **"CSV 저장"** 버튼을 클릭합니다
2. 저장할 디렉토리를 선택합니다
3. 각 실험 타입마다 별도의 CSV 파일이 생성됩니다:
   - `experiment_type_1.csv`
   - `experiment_type_2.csv`
   - ...

---

## 🎓 고급 기능

### 실험 타입 관리

#### 실험 타입 추가 ➕

- **"실험 타입 추가"** 버튼으로 새로운 실험 타입 생성
- 각 실험 타입은 독립적으로 관리됩니다

#### 실험 타입 삭제 🗑️

- 각 실험 타입의 **"삭제"** 버튼 클릭
- 해당 실험 타입이 제거됩니다

### 템플릿 조합 예시

#### 예시 1: 단순 방전 실험

```
템플릿: Discharge at {C-rate} until {voltage}V
범위: C-rate 3.6~6.0, Voltage 4.0~80.0
생성 개수: 20

결과: 20개의 방전 명령어 생성
```

#### 예시 2: 충방전 사이클

```
템플릿 순서:
1. Charge at {C-rate} until {voltage}V
2. Discharge at {C-rate} until {voltage}V

범위:
- Charge: C-rate 0.5~1.0, Voltage 4.0~4.2
- Discharge: C-rate 1.0~2.0, Voltage 3.0~3.5

생성 개수: 20

결과: 각 조합마다 Charge 1개 + Discharge 1개 = 총 20개 실험
```

#### 예시 3: 복합 실험 프로토콜

```
템플릿 순서:
1. Charge at {C-rate} until {voltage}V
2. Rest for {time} {unit}
3. Discharge at {C-rate} until {voltage}V
4. Rest for {time} {unit}

결과: Charge → Rest → Discharge → Rest 순서로 실행되는 실험 생성
```

```mermaid
flowchart TD
    A[실험 시작] --> B[Charge at C-rate until voltage]
    B --> C[Rest for time]
    C --> D[Discharge at C-rate until voltage]
    D --> E[Rest for time]
    E --> F[실험 완료]
    
    style A fill:#e1f5ff
    style F fill:#d4edda
    style B fill:#fff3cd
    style D fill:#f8d7da
    style C fill:#d1ecf1
    style E fill:#d1ecf1
```

### C-rate 자동 포맷팅 🎨

프로그램은 C-rate 값을 자동으로 적절한 형식으로 변환합니다:

- `0.5` → `C/2`
- `1.0` → `1C`
- `2.5` → `2.5C`
- `0.1` → `C/10`

---

## 📊 CSV 출력 형식

### 컬럼 구조

| 컬럼명 | 설명 | 예시 |
|--------|------|------|
| `model_type` | 모델 타입 | LFP |
| `chemistry` | 화학 조성 | Prada2013 |
| `c_rate` | C-rate 값 (자동 계산) | 4.2 |
| `temperature` | 온도 | 25 |
| `duration_seconds` | 지속 시간 (3600/c_rate) | 857.14 |
| `num_points` | 데이터 포인트 수 | 100 |
| `parameter_overrides` | 파라미터 오버라이드 (JSON) | `{"Initial concentration...": 25000}` |
| `model_options` | 모델 옵션 (JSON) | `{"thermal": "lumped", ...}` |
| `experiment_steps` | 실험 스텝 배열 (JSON) | `["Discharge at 4.2C until 20.3V", ...]` |

### CSV 파일 예시

```csv
model_type,chemistry,c_rate,temperature,duration_seconds,num_points,parameter_overrides,model_options,experiment_steps
LFP,Prada2013,4.2,25,857.14,100,"{""Initial concentration..."": 25000}","{""thermal"": ""lumped""}","[""Discharge at 4.2C until 20.3V"", ""Charge at 1C until 2.0V""]"
```

### c_rate 계산 규칙 📐

```mermaid
graph TD
    A[문장들 분석] --> B{c_rate 포함 템플릿 개수}
    B -->|0개| C[c_rate = 빈 값]
    B -->|1개| D[c_rate = 해당 값]
    B -->|2개 이상| E[c_rate = 평균값]
    
    style C fill:#f8d7da
    style D fill:#d4edda
    style E fill:#fff3cd
```

---

## ❓ FAQ

### Q1: 템플릿 순서를 변경하려면? 🔄

**A:** 오른쪽 패널의 "템플릿 실행 순서" 리스트에서 템플릿을 드래그하여 순서를 변경할 수 있습니다!

### Q2: 여러 실험 타입을 만들 수 있나요? ➕

**A:** 네! "실험 타입 추가" 버튼을 여러 번 클릭하여 원하는 만큼 실험 타입을 추가할 수 있습니다. 각 실험 타입은 별도의 CSV 파일로 저장됩니다.

### Q3: 생성된 문장의 개수는 어떻게 되나요? 📊

**A:** 
- 선택한 템플릿이 1개: N개 생성
- 선택한 템플릿이 2개: 각 템플릿에서 1개씩 뽑아 조합하여 N개 생성
- 예: 템플릿 2개 + N=20 → 총 20개 실험 (각 실험은 2개 문장 포함)

### Q4: C-rate가 없는 템플릿(예: Rest for)이 포함되면? 🤔

**A:** c_rate 컬럼은 빈 값으로 저장됩니다. c_rate가 있는 템플릿과 함께 사용되면, c_rate가 있는 템플릿들의 평균값이 사용됩니다.

### Q5: CSV 파일은 어디에 저장되나요? 💾

**A:** "CSV 저장" 버튼을 클릭하면 디렉토리 선택 대화상자가 나타납니다. 선택한 디렉토리에 각 실험 타입별로 파일이 저장됩니다.

### Q6: 실행 파일을 다른 PC에서 사용하려면? 💻

**A:** `ExperimentProtocolGenerator.exe` 파일만 복사하여 다른 PC에서 실행하면 됩니다! Python 설치가 필요 없습니다. 🎉

---

## 🎉 마무리

이제 실험 프로토콜 명령어 생성기를 자유롭게 사용하실 수 있습니다! 

문제가 발생하거나 질문이 있으시면 언제든지 문의해주세요! 😊

---

**버전**: 1.0  
**작성일**: 2024  
**라이선스**: MIT
