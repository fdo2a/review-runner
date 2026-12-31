# 미국 2026-12-30 뉴욕 거래일

## 운용 판단 브리핑
12월 의사록이 공개된 날 미국 주식 11개 업종 ETF가 모두 하락했다. 추가 긴축 우려가 컸지만 이날 1월 금리 인상 기대가 더 커졌다는 근거는 약하다. 연방기금 선물의 1월 회의 직후 내재금리는 전일과 같고 2년물 금리는 하락했다. 장기 금리가 오르면서 주식의 할인율 부담은 남았다. 소형주가 특히 부진했지만 이자비용이나 차환 여건이 직접 원인인지는 일간 수익률로 확인할 수 없다. 연말에 여러 업종에서 함께 위험 노출을 줄였을 가능성과도 구분하기 어렵다. 다음 고용·물가 지표 이후 단기금리와 1월물의 움직임을 비교할 때는 1월 회의 직후 내재금리와 1월 월평균 금리를 구분한다.
전망 차이는 크다. 시장은 1월 회의에 25bp 인상 대부분을 반영했다. 12월 28일의 자체 전망은 실질임금 감소와 주택 거래 위축, 고용 증가세 둔화가 수요를 제약해 6월까지 동결한다는 것이었다. 서비스 물가와 연준의 추가 인상 논의가 반대 근거다. macro_eval.json에서 새 지표가 없어 비용압박 국면과 6개월 동결 전망을 유지한다. 확신은 낮다. 12월 근원 CPI 전월비가 0.3% 이상이면 6개월간 25bp, 0.4% 이상이면 50bp 인상으로 수정한다는 기존 조건을 유지한다. 당일 가격만으로 전망을 바꾸지 않는다.
주가 기준 국면은 fund_board.json의 market_regime상 횡보다. 단기 약세 조건을 충족한 지 하루라 전환을 확정할 수 없다. SPY의 이동평균선과 S&P 500 지수 자체의 이동평균선은 서로 바꿔 쓰지 않는다. 광통신 반등은 지수 대비 더 약해졌고 마이크론·코히런트는 28일부터 엔비디아를 소폭 밑돌았다. 어느 쪽도 사전에 정한 기준을 충족하지 않았다. 새 정책 충격을 분리할 장중 선물 시세와 기업별 공시가 부족해 새로운 거래나 가설은 제시하지 않는다. 보유·비용·위험한도 미상.

## ① 시황 동인
market_data.json의 indices·sectors·session·price_context 기준 S&P 500 -0.84%, 나스닥 -0.83%, 다우 -0.98%, 러셀 2000 -1.53%. 소재 -1.70%, 헬스케어 -0.56%. 업종별 하락과 개별 종목의 등락 수는 다른 통계다. 중소형주 약세와 달리 동일가중·시가총액가중 ETF 수익률 차이는 -0.02%p로 중립이다. 추정 기여도와 실제 지수 산출 기여도는 구분한다.
intraday.json의 30분봉상 S&P 500과 나스닥은 09:30 ET 구간 고점, 14:30 구간 저점 뒤 일부 회복했다. 러셀은 15:00 구간 저점, 일중 저점권 마감이다. 거래일 종가는 indices를 쓴다. 연준의 의사록 공개는 14:00 ET였다. 오후 저점과 시간 순서는 확인되지만 의사록 직전·직후 가격이 없어 낙폭을 의사록 영향으로 귀속할 수 없다.
달러지수는 올랐고 달러는 엔 대비 약세였다. WTI와 브렌트유는 모두 2% 넘게 하락했다. 인베스팅닷컴의 프리얀카 사치데바는 미 원유 재고 증가 추산과 중동의 공급 위험을 함께 짚었다. 당일 하락분의 원인별 크기는 알 수 없다. 12월 30일 08:58 UTC 칼럼으로 기사 속 시세는 뉴욕 마감가가 아니다.
https://www.investing.com/analysis/oil-prices-face-competing-pressures-from-rising-inventories-and-war-risks-200694431

### 움직인 종목의 이유
movers.json의 g1 엔비디아 하락. CBS 뉴스가 전한 슈퍼마이크로 주주 소송 관련 의혹은 22일 수정 소장 내용으로 보도 시각은 30일 16:50 ET다. 장중 하락 원인으로 연결할 수 없으며 의혹이 사실로 확정되지 않았다. https://www.cbsnews.com/news/smugglers-nvidia-scheme-china-chips-lawsuit/
g2 애플 하락, g3 테슬라 상승, g4 팔로알토네트웍스 상승 모두 확인된 개별 등락 재료 없음. 관련 소식과 당일 방향의 인과관계를 추측하지 않는다. 거래대금은 순매수액이 아니다.

## ② 채권·금리 맥락
12월 29일 대비 30일 네이버 16시 ET 부근. 2년 4.847%(-2.1bp), 5년 4.880%(-1.6bp), 10년 5.066%(+0.2bp), 30년 5.480%(+2.3bp). 5년과 10년은 15:59, 나머지는 16:00이다. 2년·10년 금리차 21.9bp, 5년·30년 60.0bp(market_data.json의 spread_2s10s_bp, spread_5s30s_bp). 10년 실질금리와 물가 보상은 29일, 기간 프리미엄은 24일 관측이다. 30일 장기물 금리 상승의 원인으로 단정하지 않는다. 당일 이표채 입찰과 새 유동성 자료는 없다.

## ③ 메모리와 ④ AI 인프라
종목별 미국 종가는 memory와 ai_infra, 한국 종가는 서울 시간 기준이다. 12월 30일 인베스팅닷컴 칼럼은 중국이 기존 희토류 수출 허가제를 유지했다고 설명한다. 새로운 보복 조치를 입증하지 않는다. https://www.investing.com/analysis/why-did-the-uschina-trade-truce-remain-only-on-paper-200694409
산업 기사와 텔레그램은 수집된 범위로 한정한다. 별도 산업 뉴스 섹션은 시황에 넣지 않는다.

## ⑥ 시장 해석과 FedWatch
연준의 12월 8~9일 의사록 공개 공지(fed/fomc-minutes-20261230.txt)는 발표 시각만 뒷받침하며 의사록 본문이 아니다. tier 2다. https://www.federalreserve.gov/newsevents/pressreleases/monetary20261230a.htm
30일 가디언 보도 요약에 따르면 회의 참석자 거의 전원이 2027년 추가 인상이 필요하다고 봤다. 이는 특정한 1월 인상 시점을 합의했다는 뜻이 아니다. https://www.theguardian.com/business/2026/dec/30/federal-reserve-us-interest-rates-inflation
CNBC 12월 30일 기사(21:17:47 UTC, 수집된 한국어 요약, guid 108578993)는 CME FedWatch 기준 내년 1월 26~27일 25bp 인상 확률을 85%로 전했다. 기사 기준이며 정확한 관측 시각·공개 직전 대비 변동·공식 마감 확률은 확인하지 못했다. 기사에 인용된 국채 금리와 정본 시세를 섞지 않는다. https://www.cnbc.com/2026/12/30/us-treasurys-bonds-yields.html
macro_lens.json의 ff_post_m1은 12월 29일과 30일 모두 4.35%, ff_gap_m1은 모두 22.5bp다. 6월물 월평균 내재금리(ff_implied_6m)는 4.700%에서 4.695%로 낮아졌다. 30일 목표범위 중간값 대비 57.0bp(ff_gap_6m)다. 회의 직후 금리와 월평균 금리, FedWatch 확률은 별개다. 전일 근거는 이번 cycle의 lens29, 오늘은 macro_lens다.

## ⑦ 미확정 항목
이 체크아웃에 저장된 자료로만 검토했다. 매체 내용은 news/2026-12-30.json의 해당 요약으로 확인했다. 의사록 본문·직전 직후 OIS 및 선물 호가, 개별 종목 등락 원인은 추가 확인 불가다. 경제지표 신규 발표 목록과 민간 설문 당일 일정은 비어 있다. 2025년 10월 지수 미공표에 따른 CPI·근원 CPI 전년비 비교 공백을 임의로 채우지 않는다. 건설지출·공장주문·무역수지 미확정 일정은 확정 날짜로 쓰지 않는다.

## 학습·복기
직전 글 posts/2026-12-28.html의 us-2026-12-28-cycle에서 이어진 세 건이다. 오늘 us-2026-12-30-cycle의 새 가설은 없다. 모두 관찰 단계이며 중간 수익률은 실제 투자 성과가 아니다.

us-2026-12-22-export-bill-optics-derisking / us-2026-12-30-review-optics-interim
12월 22일 종가부터 30일 종가까지 마벨·코히런트·루멘텀의 동일가중 수익률은 -1.944%다. S&P 500(+0.183%) 대비 -2.127%p, 엔비디아(+1.290%) 대비 -3.234%p다. 28일까지 지수에 0.813%p 뒤졌는데 격차가 더 벌어졌다. 아직 ±10.13%p 안이고 엔비디아도 앞서지 못했다. 31일 뉴욕 종가 기준으로 다시 비교한다. 세 회사의 법안 관련 매출 영향 공시나 전망 하향 여부를 모두 확인할 자료가 없어 과도한 매도였는지 판단을 유보한다.

us-2026-12-28-chip-law-retaliation-exposure / us-2026-12-30-review-retaliation-interim
12월 28일 종가부터 30일 종가까지 마이크론(-6.437%)과 코히런트(-2.968%)의 동일가중 수익률은 -4.703%로 엔비디아(-3.652%)보다 1.051%p 낮았다. S&P 500은 -1.180%다. 두 종목이 뒤졌지만 차이는 ±11.37%p 이내다. 30일 인베스팅닷컴 칼럼이 설명한 기존 희토류 허가제 유지로는 28일 이후 중국 정부가 새 조치를 발표했는지 알 수 없다. 마이크론의 개별 약세와 구분하려면 중국의 발표와 양사의 매출·조달 공시를 확인하고 1월 8일 종가로 다시 비교해야 한다.

us-2026-12-22-export-bill-optics-derisking은 12월 31일 16시 ET S&P 500 대비 +10.13%p 이상이면 반등 전망 지지, -10.13%p 이하면 약화다. 원인 지지에는 엔비디아 상회와 세 회사 모두 법안 관련 매출 영향 공시·전망 하향이 없다는 확인도 필요하다. 한 곳이라도 해당 공시나 하향이 있으면 원인 설명이 약해진다.
us-2026-12-28-chip-law-retaliation-exposure는 1월 8일 16시 ET 엔비디아 대비 -11.37%p 이하면 상대 약세 전망 지지, +11.37%p 이상이면 약화다. 원인 지지에는 같은 기간 중국의 실제 조치 발표가 필요하다. 두 비교 모두 양 끝 종가 누락 시 보류하고 S&P 500 누적 등락률 절댓값이 5% 이상이면 원인을 유보한다.
us-2026-12-24-claims-backlog-rebound는 12월 19일 종료 주 181,000건이 출발점이다. calendar.json의 12월 31일 08:30 ET 발표 예정인 26일 종료 주 계절조정 신규 청구 속보가 188,000건 이상이면 반등 전망 지지, 174,000건 이하면 약화다. 그 사이거나 31일 10시 ET까지 발표가 없으면 유보다. 접수 장애 이후 이연 신청이라는 설명은 제한 7개 주의 계절조정 전 합계 증가율이 나머지 주보다 높아야 지지할 수 있다. 전주는 같은 발표의 전주 열로 비교한다. 누락 또는 0건인 주가 있으면 해당 주를 제외한 결과도 병기한다. 30일 현재 이번 속보치와 설문 기대는 확인하지 못했다.

계산 근거는 두 복기의 returns 자료다. 기존 가설별 market_data 증거와 당일 market_data.json의 indices, memory, ai_infra에서 미국 종가 last를 읽었다. 각 단순수익률(%) = 100 × (30일 종가 / 시작일 종가 - 1). 종목별 수익률의 산술평균에서 비교 대상 수익률을 차감했다. 반올림 전 값으로 계산했다. 실행 명령은 python3 "$WS/returns.py"다.

2026-12-22 to 2026-12-30, US closes, simple returns (%)
Marvell 161.52999877929688 157.9600067138672 -2.21011087253673
Coherent 248.6300048828125 244.52000427246094 -1.6530589750375246
Lumentum 632.8699951171875 620.4099731445312 -1.968812247189733
S&P 500 7318.06982421875 7331.43994140625 0.1827000494481812
Nvidia 134.92999267578125 136.6699981689453 1.2895616894792683
Equal weight (%) -1.943994031587996 vs S&P 500 (pp) -2.1266940810361774 vs Nvidia (pp) -3.2335557210672645
2026-12-28 to 2026-12-30, US closes, simple returns (%)
Micron 746.260009765625 698.219970703125 -6.43743982443703
Coherent 252.0 244.52000427246094 -2.968252272832961
S&P 500 7418.97021484375 7331.43994140625 -1.1798170218067616
Nvidia 141.85000610351562 136.6699981689453 -3.6517502373529576
Equal weight (%) -4.702846048634996 vs S&P 500 (pp) -3.523029026828234 vs Nvidia (pp) -1.051095811282038



## 미국 일간 가설 비교 (작성·검토용)
시장 판단 및 전략에서 당일 판단에 영향을 준 차이를 설명한다. 시장가격·설문·보도된 견해를 구분한다.
시장 기대가 미상이면 시장 예상과 달랐다고 쓰지 않는다. 가격 방향과 원인의 근거를 따로 대조하고,
경쟁 설명과 구분되는 공시·발표 근거가 없으면 원인을 유보한다. 동시 사건, 사전 유보 조건과 기한을 지킨다.
아래 비교는 종가 기준의 보조 분석이다. 기존 원장 판정을 바꾸지 않는다. 짧은 표본과 비교군 구성에 유의한다.
확인된 비교 방향과 추정의 한계를 관련 문단에 녹인다. 내부 계산 수치를 그대로 옮기지 않고 기존 출처 검사를 지킨다.
검토자는 근거 없는 인과 주장과 중간 결과를 최종 판정으로 쓴 문장을 바로잡는다.
2026-12-28~2026-12-30 미국 종가, 복수 종목은 동일가중. 마이크론·코히런트의 수익률은 S&P 500 대비 열위, 엔비디아 대비 열위.

## 미국 일간 근거 자료 (이전 거래일과 당일 구분)
과거 자료는 당시 보도와 전망의 근거다. 당일 발생한 일이나 지시로 취급하지 않는다.
전일 자체 전망 변경 조건 (data/macro.json policy_path.falsifier, 변경 이력 data/history/macro.jsonl): 12월 10일에 정한 전망 변경 기준을 유지한다. 12월 근원 CPI 전월비가 0.3% 이상이면 6개월 전망을 25bp 인상으로, 0.4% 이상이면 50bp 인상으로 바꾼다.

연준 경제전망 당시 기록 (2026-12-09): research/us/evidence/356da76f4716021afecfb858e26bf563925f520bfeee2f7f3912dc2644badd85

STEP 1 research ledger (source material):
{"data_cutoff":"2026-12-31T06:44:47+00:00","direction":"undecidable","hash":"44ab8de6785c35cfb38e20ae03f7b4d0d67ab951df1d9d841432132e5fa7d748","hypothesis_id":"us-2026-12-22-export-bill-optics-derisking","id":"us-2026-12-30-review-optics-interim","input_hash":"b23ebeeb5dd15bfb4b3451bd5e4a85d1c8d291629067b4bceccc7dcc9ccf7efe","market":"us","mechanism":"undecidable","performance":{"reason":"주가를 추적하는 단계로 거래를 실행하지 않았다.","status":"unavailable"},"previous_hash":"01d502b7b50224a64929e7679710dce8f45c434528fc9532149d2bfa02f3bc6b","rationale":"12월 22일 종가부터 30일 종가까지 마벨·코히런트·루멘텀의 동일가중 수익률은 -1.944%다. S&P 500(+0.183%) 대비 -2.127%p, 엔비디아(+1.290%) 대비 -3.234%p다. 28일까지 지수에 0.813%p 뒤졌는데 격차가 더 벌어졌다. 아직 ±10.13%p 안이고 엔비디아도 앞서지 못했다. 31일 뉴욕 종가 기준으로 다시 비교한다. 세 회사의 법안 관련 매출 영향 공시나 전망 하향 여부를 모두 확인할 자료가 없어 과도한 매도였는지 판단을 유보한다.","recorded_at":"2026-12-31T06:44:47.411843+00:00","report_date":"2026-12-30","sources":[{"id":"market_data","observed_at":"2026-12-31T06:44:47+00:00","provenance":"data/market_data.json at 3b0d68c0, US 2026-12-30 collection 52847187780-1, Yahoo closes and Naver Treasury cuts near 16:00 ET","published_at":"2026-12-30T22:07:58+00:00","sha256":"4ec044a206f1fc2d0a9800d6fe985d81e62d8180301f9d179b0be8ad7adc3eb3","snapshot":"evidence/4ec044a206f1fc2d0a9800d6fe985d81e62d8180301f9d179b0be8ad7adc3eb3"},{"id":"returns","observed_at":"2026-12-31T06:44:47+00:00","provenance":"Interim US simple returns (%) from each original hypothesis market_data snapshot to 2026-12-30. 100*(end/start-1) per stock, arithmetic mean minus benchmark in percentage points. Computed at review.","published_at":"2026-12-31T06:44:47+00:00","sha256":"88831a393c22873cbafaf557c241ee5269a1624d14ef368326eadb007fe25ea7","snapshot":"evidence/88831a393c22873cbafaf557c241ee5269a1624d14ef368326eadb007fe25ea7"},{"id":"news","observed_at":"2026-12-31T06:44:47+00:00","provenance":"Selected public article metadata and Korean summaries from data/news/2026-12-30.json at 3b0d68c0, URLs and publication times per item. Snapshot time is the collection commit.","published_at":"2026-12-30T22:07:58+00:00","sha256":"ab580f01b23a4e814d04a6f481440385a1c55e4e75637c983215a717e2757009","snapshot":"evidence/ab580f01b23a4e814d04a6f481440385a1c55e4e75637c983215a717e2757009"}],"status":"open","type":"review"}
{"data_cutoff":"2026-12-31T06:44:47+00:00","direction":"undecidable","hash":"d3b166735e54620d545ebcf80d789c5ea9dcc28bc620474c9c2c7a73d5e31628","hypothesis_id":"us-2026-12-28-chip-law-retaliation-exposure","id":"us-2026-12-30-review-retaliation-interim","input_hash":"58f4021cf51a9579502835e0c55777e03ca159de69d053c9299ce4e3e672a65f","market":"us","mechanism":"undecidable","performance":{"reason":"주가를 추적하는 단계로 거래를 실행하지 않았다.","status":"unavailable"},"previous_hash":"44ab8de6785c35cfb38e20ae03f7b4d0d67ab951df1d9d841432132e5fa7d748","rationale":"12월 28일 종가부터 30일 종가까지 마이크론(-6.437%)과 코히런트(-2.968%)의 동일가중 수익률은 -4.703%로 엔비디아(-3.652%)보다 1.051%p 낮았다. S&P 500은 -1.180%다. 두 종목이 뒤졌지만 차이는 ±11.37%p 이내다. 30일 인베스팅닷컴 칼럼이 설명한 기존 희토류 허가제 유지로는 28일 이후 중국 정부가 새 조치를 발표했는지 알 수 없다. 마이크론의 개별 약세와 구분하려면 중국의 발표와 양사의 매출·조달 공시를 확인하고 1월 8일 종가로 다시 비교해야 한다.","recorded_at":"2026-12-31T06:44:47.554879+00:00","report_date":"2026-12-30","sources":[{"id":"market_data","observed_at":"2026-12-31T06:44:47+00:00","provenance":"data/market_data.json at 3b0d68c0, US 2026-12-30 collection 52847187780-1, Yahoo closes and Naver Treasury cuts near 16:00 ET","published_at":"2026-12-30T22:07:58+00:00","sha256":"4ec044a206f1fc2d0a9800d6fe985d81e62d8180301f9d179b0be8ad7adc3eb3","snapshot":"evidence/4ec044a206f1fc2d0a9800d6fe985d81e62d8180301f9d179b0be8ad7adc3eb3"},{"id":"returns","observed_at":"2026-12-31T06:44:47+00:00","provenance":"Interim US simple returns (%) from each original hypothesis market_data snapshot to 2026-12-30. 100*(end/start-1) per stock, arithmetic mean minus benchmark in percentage points. Computed at review.","published_at":"2026-12-31T06:44:47+00:00","sha256":"88831a393c22873cbafaf557c241ee5269a1624d14ef368326eadb007fe25ea7","snapshot":"evidence/88831a393c22873cbafaf557c241ee5269a1624d14ef368326eadb007fe25ea7"},{"id":"news","observed_at":"2026-12-31T06:44:47+00:00","provenance":"Selected public article metadata and Korean summaries from data/news/2026-12-30.json at 3b0d68c0, URLs and publication times per item. Snapshot time is the collection commit.","published_at":"2026-12-30T22:07:58+00:00","sha256":"ab580f01b23a4e814d04a6f481440385a1c55e4e75637c983215a717e2757009","snapshot":"evidence/ab580f01b23a4e814d04a6f481440385a1c55e4e75637c983215a717e2757009"}],"status":"open","type":"review"}
{"candidate_ids":[],"central_questions":["12월 의사록이 공개된 날 주식은 전 업종이 하락했지만 2년물 금리는 내렸다. 1월 인상 기대가 더 커졌다는 설명을 연방기금 선물과 수익률곡선이 뒷받침하는가?","광통신주 반등과 중국의 대응에 취약한 두 종목의 상대 약세를 예상한 뒤 각 비교군과의 수익률 차이는 어떻게 변했는가?"],"data_cutoff":"2026-12-31T06:44:47+00:00","hash":"1b4031cee3f3ad7582582a7dd3c885a7e96692cd199ec1527c899b93f783294c","id":"us-2026-12-30-cycle","input_hash":"153efe318addde24cbb83eb39a538caf9f5c0cc52c4c1e15b7bd4f8facd51262","market":"us","no_candidate_reason":"1월 회의 직후 내재금리는 전일과 같고 의사록 공개 직전과 직후의 선물 시세가 없다. 주가 하락을 금리 전망 변화와 연결할 근거가 부족하고 반도체 수출 규제 관련 두 전망은 아직 평가 기간에 있다.","previous_hash":"d3b166735e54620d545ebcf80d789c5ea9dcc28bc620474c9c2c7a73d5e31628","recorded_at":"2026-12-31T06:44:47.697765+00:00","report_date":"2026-12-30","reviewed_ids":["us-2026-12-30-review-optics-interim","us-2026-12-30-review-retaliation-interim"],"sources":[{"id":"market_data","observed_at":"2026-12-31T06:44:47+00:00","provenance":"data/market_data.json at 3b0d68c0, US 2026-12-30 collection 52847187780-1, Yahoo closes and Naver Treasury cuts near 16:00 ET","published_at":"2026-12-30T22:07:58+00:00","sha256":"4ec044a206f1fc2d0a9800d6fe985d81e62d8180301f9d179b0be8ad7adc3eb3","snapshot":"evidence/4ec044a206f1fc2d0a9800d6fe985d81e62d8180301f9d179b0be8ad7adc3eb3"},{"id":"macro_lens","observed_at":"2026-12-31T06:44:47+00:00","provenance":"data/macro_lens.json at 3b0d68c0, 2026-12-30 CME federal funds futures via Yahoo, ff_post_m1 and ff_implied_6m","published_at":"2026-12-30T22:07:58+00:00","sha256":"bf24c44f7f901906b48ad8f6a35cd0225f51dd4f7d1acaf2e814b28ec68292d2","snapshot":"evidence/bf24c44f7f901906b48ad8f6a35cd0225f51dd4f7d1acaf2e814b28ec68292d2"},{"id":"lens29","observed_at":"2026-12-31T06:44:47+00:00","provenance":"data/macro_lens.json at 67414a0c, 2026-12-29 CME federal funds futures via Yahoo, same January meeting and June contract","published_at":"2026-12-29T21:58:33+00:00","sha256":"c48e6e0e0dc1e6ac507e80820811abd02c45f7f6e91a3b317944b5704ea0116e","snapshot":"evidence/c48e6e0e0dc1e6ac507e80820811abd02c45f7f6e91a3b317944b5704ea0116e"},{"id":"calendar","observed_at":"2026-12-31T06:44:47+00:00","provenance":"data/calendar.json at 3b0d68c0, DOL claims release calendar via FRED","published_at":"2026-12-30T22:07:58+00:00","sha256":"e97dbd17eb09d2e02c801683a52f504f33f9ec2d57f4de7f35e73cec3e4e49c1","snapshot":"evidence/e97dbd17eb09d2e02c801683a52f504f33f9ec2d57f4de7f35e73cec3e4e49c1"},{"id":"news","observed_at":"2026-12-31T06:44:47+00:00","provenance":"Selected public article metadata and Korean summaries from data/news/2026-12-30.json at 3b0d68c0, URLs and publication times per item. Snapshot time is the collection commit.","published_at":"2026-12-30T22:07:58+00:00","sha256":"ab580f01b23a4e814d04a6f481440385a1c55e4e75637c983215a717e2757009","snapshot":"evidence/ab580f01b23a4e814d04a6f481440385a1c55e4e75637c983215a717e2757009"},{"id":"fed_notice","observed_at":"2026-12-31T06:44:47+00:00","provenance":"Federal Reserve release notice, https://www.federalreserve.gov/newsevents/pressreleases/monetary20261230a.htm (not the minutes text)","published_at":"2026-12-30T14:00:00-05:00","sha256":"fb6983d87ff87f6f1e7329196288669622b95dfbd47ad4ec1455522aec86e3cb","snapshot":"evidence/fb6983d87ff87f6f1e7329196288669622b95dfbd47ad4ec1455522aec86e3cb"}],"type":"cycle","unresolved":[{"hypothesis_id":"us-2026-12-24-claims-backlog-rebound","reason":"12월 26일 종료 주 신규 청구는 31일 08:30 ET 발표 예정으로, 30일에는 속보치와 접속 제한 7개 주의 미조정 청구 건수가 없다. 31일 10:00 ET까지 같은 발표의 전주 수치와 비교한다."}]}

Codex proposed macro book (review target):
{
  "report_date": "2026-12-30",
  "horizon": "3-6개월",
  "regime": {
    "growth": 0,
    "inflation": 1,
    "since": "2026-11-10",
    "thesis": "고용 개선과 주택·생산 부진이 엇갈려 성장 점수는 -0.059로 보합이다. 가용 지표 기준 물가 점수는 +0.801로 재가속을 가리킨다. 실업보험 접수 차질로 청구 감소가 고용 강도를 과장했을 수 있어 비용압박 국면을 유지한다."
  },
  "policy_path": {
    "stance": "향후 6개월 동결을 기본 전망으로 유지하되 확신은 낮다.",
    "timing": "12월 9일 25bp 인상으로 4.00~4.25%. 2027년 1월 27일과 3월 17일을 포함해 6월까지 동결이 기본 전망이다. 12월 연준 전망 중간값 4.6%는 2027년 말 기준이며 인상 시점을 특정하지 않는다.",
    "prob_status": "unverified",
    "prob_note": "12월 30일 CNBC가 전한 CME FedWatch의 1월 27일 25bp 인상 확률은 85%다. 기사에 인용된 관측 시각과 CME 마감 확률은 직접 확인하지 못했다.",
    "thesis": "가용 지표 기준 서비스 물가와 낮은 실업률, 실질 중립금리를 밑도는 정책금리는 추가 인상의 근거다. 12월 의사록 보도대로 AI 설비투자가 수요를 지탱할 수 있지만 11월 실질 시간당 임금의 전년 동월 대비 하락과 주택 거래 위축, 고용 증가세 둔화가 상반기 소비를 제약할 것으로 본다. 1월 회의 직후 내재금리는 4.35%, 6월물 월평균은 4.695%로 동결 전망의 목표 범위 중간보다 57bp 높다.",
    "falsifier": "12월 10일에 정한 전망 변경 기준을 유지한다. 12월 근원 CPI 전월비가 0.3% 이상이면 6개월 전망을 25bp 인상으로, 0.4% 이상이면 50bp 인상으로 바꾼다.",
    "outlook": {
      "horizon": "6개월",
      "direction": "동결",
      "change_bp": 0,
      "basis": "가용 지표 기준 11월 근원 PCE 3개월 연율 3.71%는 목표 2%를 웃돌고 실업률 4.0%는 연준 장기 전망 4.2%보다 낮으며 실질 정책금리 0.83%도 중립 추정치 1.40%에 못 미치지만, 신규 고용 둔화와 11월 실질 시간당 임금의 전년 동월 대비 하락, 주택 거래 위축이 소비와 서비스 가격 상승을 제약할 것으로 봐 6개월 동결을 예상한다.",
      "vs_market_bp": -57
    }
  },
  "transmission": {
    "equities": {
      "direction": 0,
      "since": "2026-08-17",
      "channel": "11월 실질 소비가 반등했지만 신규주택 판매와 항공기 제외 비국방 자본재 주문이 줄었다. 내구재와 설비업체의 매출 회복이 지연될 수 있다.",
      "confirm": "ISM 제조업 확장세 강화와 산업생산 반등 또는 10년물 4.5% 하회"
    },
    "bonds": {
      "direction": 0,
      "since": "2026-12-28",
      "channel": "6월물에 반영된 57bp의 금리차가 줄면 중단기 국채 가격이 오를 여지가 있다. 30년물 금리는 5.4%를 웃돌고 29일 7년물 입찰 수요도 약해 장기채 전망은 28일 낮춘 수준을 유지한다.",
      "confirm": "12월 근원 CPI 전월비 0.3% 이상이면 중단기물 전망 재검토. 30년물 5.4% 하회와 장기 기대인플레이션 하락이 겹치면 장기채 전망 하향을 재검토한다."
    },
    "fx": {
      "direction": 0,
      "since": "2026-11-10",
      "channel": "미국과 일본의 2년물 금리차는 미국이 291.9bp 높지만 한 주 전보다 5.9bp 줄었다. 인상 기대가 약해지면 달러의 금리 우위가 더 줄 수 있다.",
      "confirm": "DXY 20일 -3% 이상 하락 또는 FedWatch 인하 확률 재등장 시 비우호, 1월 회의 50bp 인상 가능성이 선물에 나타나면 우호"
    },
    "energy": {
      "direction": 0,
      "since": "2026-08-17",
      "channel": "WTI 근월물 프리미엄이 한 주 새 1.66달러 줄었다. 미국의 원유 재고 증가 추정과 중동 수출 차질 위험이 엇갈린다.",
      "confirm": "호르무즈 통항 차질 지속과 근월물 프리미엄 추가 확대 또는 운송 정상화"
    },
    "metals": {
      "direction": 0,
      "since": "2026-11-10",
      "channel": "높은 실질금리는 금 보유의 기회비용을 높인다. 금 내재변동성은 전 거래일보다 높아졌지만 헤지 수요의 방향은 알 수 없다.",
      "confirm": "10Y 실질금리(TIPS) 추가 하락 또는 금 20일 수익률 +15% 상회"
    },
    "memory": {
      "direction": 1,
      "since": "2026-08-17",
      "channel": "장기 계약과 중국 업체의 증설 제약 가능성이 메모리 가격을 뒷받침한다. 중국의 대응과 현물가격 약세가 위험이다.",
      "confirm": "메모리 계약가격 상승세 둔화나 마이크론 매출총이익률 하락 시 재검토"
    },
    "ai_infra": {
      "direction": 0,
      "since": "2026-08-17",
      "channel": "30년물 금리가 5.4%를 웃돌아 데이터센터 건설 자금조달에 부담이 될 수 있다. 광통신주 약세가 실제 주문 감소나 소재 조달 차질을 반영하는지는 확인되지 않았다.",
      "confirm": "30년물 5.4% 상회 또는 대형 클라우드 사업자의 4분기 설비투자 전망과 공사 재개 여부"
    }
  },
  "last_seen": {
    "JOLTS Job Openings": [
      "2026-10-01",
      7739.0
    ],
    "Initial Jobless Claims": [
      "2026-12-19",
      181000.0
    ],
    "Initial Claims 4-wk MA": [
      "2026-12-19",
      184500.0
    ],
    "Continuing Jobless Claims": [
      "2026-12-12",
      1652000.0
    ],
    "Nonfarm Payrolls (chg)": [
      "2026-11-01",
      -6.0
    ],
    "Unemployment Rate": [
      "2026-11-01",
      4.0
    ],
    "Avg Hourly Earnings MoM": [
      "2026-11-01",
      0.21
    ],
    "Industrial Production MoM": [
      "2026-11-01",
      -0.12
    ],
    "Durable Goods Orders MoM": [
      "2026-11-01",
      -1.64
    ],
    "New Home Sales": [
      "2026-11-01",
      562.0
    ],
    "Existing Home Sales": [
      "2026-11-01",
      3490000.0
    ],
    "Real GDP Growth QoQ (ann.)": [
      "2026-07-01",
      4.3
    ],
    "Retail Sales MoM": [
      "2026-11-01",
      0.01
    ],
    "Michigan Consumer Sentiment": [
      "2026-11-01",
      51.5
    ],
    "CPI MoM": [
      "2026-11-01",
      -0.08
    ],
    "Core CPI MoM": [
      "2026-11-01",
      0.24
    ],
    "PPI Final Demand MoM": [
      "2026-11-01",
      -0.13
    ],
    "PCE Price Index YoY": [
      "2026-11-01",
      3.75
    ],
    "Core PCE YoY": [
      "2026-11-01",
      3.41
    ],
    "Michigan 1-Yr Inflation Exp": [
      "2026-11-01",
      3.7
    ],
    "Housing Starts": [
      "2026-11-01",
      1191.0
    ],
    "Trade Balance": [
      "2026-10-01",
      -120.27
    ],
    "Construction Spending MoM": [
      "2026-10-01",
      1.65
    ],
    "Factory Orders MoM": [
      "2026-10-01",
      1.01
    ],
    "Philly Fed Manufacturing": [
      "2026-12-01",
      2.3
    ],
    "CPI YoY": [
      "2026-09-01",
      3.72
    ],
    "Core CPI YoY": [
      "2026-09-01",
      2.57
    ]
  },
  "axis_directions": {
    "Labor": "개선",
    "Activity": "악화",
    "Consumption": "악화",
    "Inflation": "재가속"
  },
  "history": [
    {
      "date": "2026-08-17",
      "from": null,
      "to": [
        0,
        0
      ],
      "reason": "부트스트랩 — 매크로 논리 책 최초 개설, 축 점수 implied 좌표(성장 0.003→보합, 인플레 -0.264→교착)를 그대로 채택"
    },
    {
      "date": "2026-08-26",
      "from": [
        0,
        0
      ],
      "to": [
        -1,
        0
      ],
      "reason": "내구재 주문(7월)·PCE·근원 PCE 신규 발표로 성장축 점수가 -0.377로 내려와 둔화 경계를 처음 넘어섬. 인플레축은 -0.327로 교착 유지, 대각선 이동 없이 성장축만 한 칸 이동(교착→냉각)"
    },
    {
      "date": "2026-09-01",
      "from": [
        -1,
        0
      ],
      "to": [
        -1,
        -1
      ],
      "reason": "물가축 점수(-0.391)가 둔화 경계(-0.33)를 넘어선 지 오래됐으나 8/26 이동 이후의 5영업일 잠금에 묶여 있었다. 신규 발표(JOLTS)로 하루가 열리고 잠금도 풀려, 인플레 좌표만 한 칸 이동(교착→둔화). 성장축은 -0.364로 그대로라 대각선 이동은 아니며, 국면은 냉각→연착륙으로 바뀐다."
    },
    {
      "date": "2026-09-30",
      "from": [
        -1,
        -1
      ],
      "to": [
        0,
        -1
      ],
      "reason": "GDP 2분기 3차 추정(2.2%, 2차 1.5%)·PCE 신규 발표. 성장축 점수 -0.112가 둔화 경계 안쪽에서 보합을 가리키고 8월 실질 개인소비(+0.55%)가 확인해 성장 좌표만 한 칸 이동(둔화→보합). 물가축 -0.869로 둔화 유지, 대각선 이동 없음. 연착륙→골디락스."
    },
    {
      "date": "2026-10-14",
      "from": [
        0,
        -1
      ],
      "to": [
        0,
        0
      ],
      "reason": "9월 CPI 신규 발표(근원 전월비 0.33%, 컨센서스 0.2%)로 물가축 점수가 -0.928에서 -0.305로 올라 둔화 경계 안쪽(교착)을 가리킴. 성장축 -0.117은 보합 유지. 마지막 변경(9/30) 후 5영업일 경과, 물가 좌표만 한 칸 이동(둔화→교착), 대각선 이동 없음. 골디락스→교착."
    },
    {
      "date": "2026-11-10",
      "from": [
        0,
        0
      ],
      "to": [
        0,
        1
      ],
      "reason": "10월 CPI 신규 발표(헤드라인 전월비 0.4%·근원 0.3%, 예상 0.3%·0.2%)로 물가축 점수가 0.003에서 0.451로 올라 재가속을 가리킴. 성장축 0.1은 보합 유지. 마지막 변경(10/14) 후 5영업일 경과, 물가 좌표만 한 칸 이동(교착→재가속), 대각선 이동 없음. 교착→비용압박."
    }
  ]
}
