# 라이선스와 제3자 고지

이 저장소(안내, QUICKSTART, 저장소 목록, `tools/get_repos.py`, 그림)는 MIT 라이선스다
(`LICENSE`, Copyright (c) 2026 UNICORN Racing (HMCLab, UNIST)).

- 제3자 코드는 없다. `tools/get_repos.py`는 Python 표준 라이브러리만 쓴다. `repos*.yaml`은 vcstool 형식을 따른다(형식만).
- `img/`의 그림은 시뮬레이터로 만든 렌더와 그림이다(사람 없음).
- 각 저장소의 제3자 것: `sim/NOTICE.md`(Isaac Sim EULA, Isaac Lab BSD-3, duct_sim에서 온 코드), `sim-assets/NOTICE.md`
  (제조사 공개 CAD에서 바꾼 센서·컴퓨터 메시, Livox의 MIT 스캔 패턴), `sim2real/NOTICE.md`.
- 스택(racestack)과 그 submodule(lidar2d-slam: Apache-2.0, pitwall: MIT)은 각 저장소의 라이선스를 따른다.
  `repos-stack.yaml`이 함께 받는 `HMCL-UNIST/unicorn-racing-stack`(공개 저장소, 2026-11-24 기준 라이선스 파일 없음)은 racestack의
  빌드 입력(지도, 설정, 메시지 정의)으로만 쓰고 이 저장소들에 넣지 않는다.
