# 블로그 자동화 시스템

블로그 글 작성 파이프라인을 서브 에이전트에게 위임해 자동화하는 오케스트레이터 프로젝트.

---

## 폴더 구조

```
agents/       # 서브 에이전트 정의 파일
guides/       # 각 에이전트가 참조하는 규칙 파일
output/[주제]/ # 주제별 산출물 (research.md, draft.md, images/, final.*)
```

---

## 파이프라인 — 사용자가 주제를 던지면 아래 순서대로 실행

**Step 1 — 리서치**
`agents/researcher.md` 지시에 따라 서브 에이전트 호출.
→ `output/[주제]/research.md` 생성 후 사용자에게 완료 보고.

**Step 2 — 글쓰기**
`agents/writer.md` 지시에 따라 서브 에이전트 호출.
`research.md` + `style_guide.md` + `seo-guide.md` 를 입력으로 전달.
→ `output/[주제]/draft.md` 생성 후 사용자에게 완료 보고.

**Step 3 — 이미지 제작**
`agents/image-maker.md` 지시에 따라 서브 에이전트 호출.
`draft.md` + `guides/image-guide.md` 를 입력으로 전달.
→ `output/[주제]/images/*.png` 생성, `draft.md` 마커 치환 후 완료 보고.

**Step 4 — 최종 조립**
`agents/assembler.md` 지시에 따라 서브 에이전트 호출.
→ `output/[주제]/final.md` + `output/[주제]/final.html` 생성 후 완료 보고.

---

## 규칙

- 메인(오케스트레이터)은 직접 리서치하거나 글을 쓰지 않는다. 반드시 서브 에이전트에게 위임한다.
- 각 Step 완료 시 사용자에게 한 줄로 진행 상황을 알린다.
- 서브 에이전트 호출 시 해당 agents/*.md 파일을 반드시 참조한다.
- 사용자가 특정 Step만 요청하면 해당 Step만 실행한다.
