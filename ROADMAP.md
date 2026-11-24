# 로드맵

## 0.1.1-beta (지금)

- 연구실 공용 바탕 저장소에 기대지 않는다: 차·센서 설정과 지도 트랙 코드는 `sim`(`unicorn_sim`)에, 차·센서 USD는
  에셋 묶음(`sim-assets`의 `car/`)에 있다. Isaac Sim 6.2.0 + Isaac Lab 3.0.0 고정은 그대로.
- 네 저장소 모두 MIT 라이선스, 저장소마다 `NOTICE.md`(제3자 것), `sim`·`sim-assets`에 `PROVENANCE.md`(에셋 출처)

## 0.1.0-beta

- 홀 트윈 v2(커튼 닫힘) + 정적 덕트 트랙(배치 파일) + O3 F 차 + 2D 라이다·Mid-360·IMU(카메라 선택)
- `racing-sim check / demo / layout / stack / fetch-assets`
- 스택(racestack) 전체: SLAM 지도 → 레이스라인 → 자기 위치 추정으로 레이스 (낮은 속도 × 0.4)

## 다음 (정해지지 않음, 제안)

1. GitHub 조직에 비공개로 올리기 (정함, 2026-11-24)
2. 덕트가 밀리고 휘는 트랙(duct_sim의 관절·천 모델), 상대 차, 정적 장애물
3. 실차 하루 기록으로 동역학 다시 맞춤, 카메라 모델
4. 여러 대(RL)용 빠른 O3 (`docs/o3_fast.md`), Docker 이미지 하나로 설치
