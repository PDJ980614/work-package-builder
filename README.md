# work-package-builder

작업·조사·구현계획·리뷰 결과·핸드오프를 Codex, Claude Code 등 파일 인식 에이전트가 실행 가능한 **이식형 멀티파일 작업 패키지**로 변환하는 Claude Code 플러그인.

단일 프롬프트 대신 증거(`01_CONTEXT`)·범위(`02_SCOPE_AND_RULES`)·실행계획(`03_EXECUTION_PLAN`)·검증 매트릭스(`04_VALIDATION_MATRIX`)·롤백(`06_RISKS_AND_ROLLBACK`)·핸드오프 보고(`07_HANDOFF_REPORT_TEMPLATE`)를 분리한 폴더를 만들어 다른 AI 에이전트에게 넘긴다.

## 설치 (`/plugin`)

Claude Code에서 다음을 실행한다.

```
/plugin marketplace add PDJ980614/work-package-builder
/plugin install work-package-builder@work-package-builder
```

설치 후 `work-package-builder` 스킬이 활성화되며, 작업을 패키지로 만들고 싶을 때 자동으로 트리거된다.

## 구성

| 구성요소 | 내용 |
|---|---|
| Skill | `work-package-builder` (SKILL.md + references + scripts) |
| Scripts | `create_work_package.py` — 표준 패키지 스켈레톤 생성기 (`--help` 참고) |
| References | `method.md`, `agent-surfaces.md`, `pressure-tests.md` |

## 스크립트 단독 사용

```powershell
python plugins/work-package-builder/skills/work-package-builder/scripts/create_work_package.py --help
```
