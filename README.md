<div align="center">
  <picture>
      <img src="figures/FRIDAY-Logo-Minimalism.png" width="30%">
  </picture>
</div>

<hr>

<p align="center">
<b>📰&nbsp;&nbsp;<a href="https://marvelcinematicuniverse.fandom.com/wiki/F.R.I.D.A.Y.">F.R.I.D.A.Y.</a></b> &nbsp;&nbsp;&nbsp; | &nbsp;&nbsp;&nbsp; <b>📄&nbsp;&nbsp;<a href="https://arxiv.org/abs/2203.02155">Full Report</a></b>
</p>

## 1. Introduction

이건 아이언맨 AI 비서 프라이데이를 구현한거잖슴! Langchain으로 Agent를 구현해서 연구를 도와주는 비서잖슴~

<div align="center">
  <picture>
      <img src="figures/time-travel-tony-stark.jpg" width="80%" alt="Evaluation Results">
  </picture>
</div>

### Key Features
- 자율 코드 생성 및 실행 (Autonomous Code Execution)
- 자기 수정 및 디버깅 루프 (Self-Correction & Debugging)
- 동적 데이터 시각화 (Dynamic Data Visualization)
- 연구 기록 및 아카이빙 (Research Archiving & Reporting)
- 문헌 검색 및 아이디어 검증 (Literature Search & Novelty Check)


<hr>


## TODO 🛡️ AI 에이전트 보안 샌드박싱 (Security Sandboxing)

**위험 요소 (Risks)**

- **시스템 호출 남용:** 에이전트가 자기 자신을 재실행(relaunch)하여 프로세스 폭주 발생 가능.
- **스토리지 고갈:** 무분별한 체크포인트 저장으로 디스크 용량(TB 단위) 점유 위험.
- **제약 우회:** 에이전트가 코드 수정을 통해 타임아웃을 강제로 연장하거나 무한 루프에 빠짐.
- **위험한 라이브러리:** 검증되지 않은 낯선 Python 라이브러리 임포트 및 실행.

**필수 보안 조치 (Action Items)**
1. **컨테이너 격리 (Containerization):**
    * 모든 코드는 호스트와 완전히 분리된 **Docker** 컨테이너 또는 **샌드박스 환경(예: E2B)** 내부에서만 실행.

2. **네트워크 제한 (Restricted Access):**
    * 필수 API(예: Semantic Scholar)를 제외한 **일반 인터넷 접근 차단**.

3. **리소스 할당량 설정 (Resource Limits):**

    **스토리지:** 컨테이너가 사용할 수 있는 최대 디스크 용량 제한.
    
    **시간:** 코드 실행에 대한 엄격한 타임아웃(Time limits) 설정.

4. **환경 통제:**
    * 시스템 파일 접근 권한 차단 및 허용된 라이브러리만 사용하도록 설정.


<hr>

## 7. Citation

https://github.com/SakanaAI/AI-Scientist