# 이미지 제작 가이드

> image-maker 에이전트가 이미지를 생성할 때 따르는 규격과 제작 방식 가이드입니다.
> 모든 이미지는 HTML + CSS로 마크업하고, Python + Playwright로 PNG 캡처합니다.

---

## 1. 대표 이미지 (썸네일)

### 규격
- **크기**: 1080 × 1080px (1:1 정사각형)
- **포맷**: PNG

### 디자인
- **배경**: 어두운 블루-퍼플 그라데이션 (`#1a1a2e` → `#16213e`, 좌상단에서 우하단 방향)
- **메인 텍스트**: 글 제목, 큰 글씨, 흰색 (`#ffffff`)
- **보조 텍스트**: 카테고리 또는 부제, 작은 글씨, 연한 회색 (`#a0aec0`)
- **정렬**: 모든 텍스트 가로/세로 중앙 정렬
- **폰트**: Pretendard (없으면 Noto Sans KR → 시스템 기본 한글 폰트 순으로 fallback)
- **액센트 요소**: 우측 하단 또는 좌상단에 작은 도형, 코드 심볼(`</>`, `{ }`, `#` 등), 또는 단순한 아이콘 배치

### HTML 템플릿 구조
```html
<div style="
  width: 1080px; height: 1080px;
  background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
  display: flex; flex-direction: column;
  align-items: center; justify-content: center;
  font-family: 'Pretendard', 'Noto Sans KR', sans-serif;
  position: relative; padding: 80px; box-sizing: border-box;
">
  <!-- 액센트 요소 (좌상단 예시) -->
  <div style="position: absolute; top: 48px; left: 48px; ...">액센트</div>

  <!-- 보조 텍스트 (카테고리/부제) -->
  <p style="color: #a0aec0; font-size: 28px; margin-bottom: 24px; ...">카테고리</p>

  <!-- 메인 텍스트 (글 제목) -->
  <h1 style="color: #ffffff; font-size: 64px; text-align: center; line-height: 1.3; ...">글 제목</h1>
</div>
```

---

## 2. 본문 삽입 이미지

draft.md의 `[IMAGE: 설명]` 태그를 읽고 설명 내용에 맞는 유형을 아래 네 가지 중 선택합니다.

---

### 유형 1 — 비교 표

**사용 시점**: 두 개 이상의 제품, 방법, 옵션을 나란히 비교할 때

**규격**: 1200 × 600px (가로형)

**구성 요소**:
- 헤더 행: 비교 항목명, 배경 약간 밝게
- 각 행: 비교 기준 + 각 항목의 값
- 우위 항목 강조: 체크 아이콘(`✓`) 또는 굵은 텍스트
- 최대 4열 × 6행 이내 (텍스트가 넘치면 폰트 줄이기)

```html
<!-- 비교 표 템플릿 (핵심 구조) -->
<table style="width: 100%; border-collapse: collapse; font-family: 'Pretendard', sans-serif;">
  <tr style="background: #2d3748;">
    <th>항목</th>
    <th>A</th>
    <th>B</th>
  </tr>
  <tr style="background: #1a202c;">
    <td>기준 1</td>
    <td style="color: #68d391;">✓ 지원</td>
    <td style="color: #fc8181;">✗ 미지원</td>
  </tr>
</table>
```

---

### 유형 2 — 단계별 다이어그램

**사용 시점**: 절차, 순서, 워크플로를 보여줄 때

**규격**: 1200 × 500px (가로형) 또는 600 × 900px (세로 플로우)

**구성 요소**:
- 각 단계: 번호 원 + 단계명 + 짧은 설명 (1~2줄)
- 단계 사이: 화살표 (`→` 또는 `↓`)
- 배경: 어두운 카드 스타일 (`#2d3748`)
- 단계 번호 원: 액센트 컬러 (`#667eea` 또는 `#48bb78`)

```html
<!-- 단계 카드 예시 -->
<div style="display: flex; align-items: center; gap: 16px; background: #2d3748; padding: 24px; border-radius: 12px;">
  <div style="width: 48px; height: 48px; border-radius: 50%; background: #667eea; display: flex; align-items: center; justify-content: center; color: white; font-weight: bold;">1</div>
  <div>
    <p style="color: #fff; font-weight: bold; margin: 0;">단계명</p>
    <p style="color: #a0aec0; font-size: 14px; margin: 4px 0 0;">짧은 설명</p>
  </div>
</div>
```

---

### 유형 3 — 핵심 포인트 카드

**사용 시점**: 3~5개의 요점을 한눈에 정리할 때

**규격**: 1200 × 500px (3~4개), 1200 × 700px (5개)

**구성 요소**:
- 카드 그리드: 3열 또는 2+3 배치
- 각 카드: 아이콘 or 숫자 + 제목 + 설명 1~2줄
- 배경: 카드마다 약간 다른 어두운 배경으로 구분 (`#2d3748`, `#1e2a3a` 등)
- 카드 상단에 얇은 액센트 컬러 보더 (`border-top: 3px solid #667eea`)

```html
<!-- 카드 예시 -->
<div style="background: #2d3748; border-radius: 12px; border-top: 3px solid #667eea; padding: 28px 24px;">
  <p style="color: #667eea; font-size: 28px; margin: 0 0 8px;">01</p>
  <h3 style="color: #fff; margin: 0 0 8px;">카드 제목</h3>
  <p style="color: #a0aec0; font-size: 14px; margin: 0; line-height: 1.6;">설명 텍스트</p>
</div>
```

---

### 유형 4 — 인용/강조 박스

**사용 시점**: 중요한 한 문장, 핵심 메시지, 인상적인 수치를 강조할 때

**규격**: 1200 × 400px

**구성 요소**:
- 좌측 굵은 액센트 보더 (`border-left: 6px solid #667eea`)
- 큰 인용 텍스트 (32~40px, 흰색)
- 하단 출처 또는 부연 텍스트 (14~16px, 연한 회색)
- 배경: 반투명 카드 (`#2d3748` 또는 살짝 밝은 `#2a3548`)

```html
<!-- 인용 박스 예시 -->
<div style="background: #2d3748; border-left: 6px solid #667eea; padding: 40px 48px; border-radius: 0 12px 12px 0;">
  <p style="color: #fff; font-size: 36px; line-height: 1.5; margin: 0 0 16px;">"인용 텍스트"</p>
  <p style="color: #a0aec0; font-size: 15px; margin: 0;">— 출처 또는 부연</p>
</div>
```

---

## 3. 공통 제작 규칙

- **배경 톤**: 전체 블로그 배경 톤(어두운 블루-퍼플 계열)과 어울리게 유지
- **텍스트 길이**: 최대한 짧게. 이미지는 보조 수단이므로 핵심만 담기
- **코드 스타일 활용**: 모노스페이스 폰트, 어두운 배경 코드 블록을 디자인 요소로 쓸 수 있음
- **파일명**: `[순서]-[설명].png` 형식 (예: `01-thumbnail.png`, `02-comparison.png`)
- **저장 경로**: `output/[주제]/images/` 폴더 아래 저장

---

## 4. Python + Playwright 캡처 방법

```python
from playwright.sync_api import sync_playwright

def capture_image(html_content: str, output_path: str, width: int, height: int):
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": width, "height": height})
        page.set_content(html_content)
        page.wait_for_timeout(500)  # 폰트 로딩 대기
        page.screenshot(path=output_path, full_page=False, clip={"x": 0, "y": 0, "width": width, "height": height})
        browser.close()
```

- Playwright가 설치되지 않은 경우 `pip install playwright` 및 `playwright install chromium` 실행
- 한글 폰트가 깨지는 경우 시스템에 Noto Sans KR 또는 Pretendard 설치 여부 확인
- `wait_for_timeout(500)` 으로 웹폰트 로딩 시간을 확보할 것
