# research_notes — US 2026-12-17 (목) 정규장

작성: 2026-12-18 06:20~06:45 UTC. 시세·금리·장중 수치는 워크스페이스의 커밋된 파일(market_data.json report_date 2026-12-17 complete=true, intraday.json, macro_lens.json, movers.json)이 정본이다. 아래 웹 근거는 검색 결과 요약이며 원문은 열지 못했다(finance.yahoo.com·www.cnbc.com WebFetch가 세션 네트워크에서 해석 불가). 검색 요약·근거 사본: `.research-drafts/us/2026-12-17/web_search.md`.

데이터 기준일: 주식·섹터·종목 2026-12-17 Yahoo 일간 종가 / 국채 2026-12-17 16:00 ET 컷(naver, stamp 15:59, 전일·1주 전 같은 규칙) / FX·원자재 2026-12-17 16:00 ET 컷(close_1600_et). yield_curve.png는 Actions가 만든 파일을 그대로 쓴다(재생성 안 함).

---

## ① 시황 동인 (장중 스윙 포함)

- **결론**: 반도체가 이끈 광범위한 위험선호 회복. S&P 500 7,196.60(+3.19%), 나스닥 24,420.18(+4.14%), 다우 48,973.79(+2.21%), 러셀 2000 2,667.86(+2.34%). 성장(IVW +4.57%) > 가치(IVE +1.90%). 기술(XLK) +5.71%가 최고, 필수소비재 +0.34%가 최저 — 11개 섹터 모두 상승.
- **참여 폭**: price_context.participation 은 동일가중-시총가중 격차 -1.57%p, band 「소수가 끌어올림」(SPY +3.3%). 지수 상승의 상당 부분이 대형 반도체·인터넷주 몫이다. VIX 20.38(1주 -5.85pt).
- **장중 궤적(intraday.json, 30분봉)**: 선물 갭 상승(S&P +1.17%, 나스닥 +1.84% 갭, price_context.futures) 뒤 S&P 500은 09:30 시가가 저점, 15:30 고점(시가 대비 +2.02%)으로 하루 내내 올랐고 종가 위치 100(고점권 마감). 나스닥 15:00 고점(+2.28%). 엔비디아 09:30 저점(-0.39%) → 15:00 고점(+4.82%). 반전형 스윙은 없었다 — 읽기를 바꾸는 전환점이 없는 일방향 상승.
- **촉매(검색 요약, 원문 미열람)**:
  1. **앤트로픽-엔비디아 칩 금융**: 블룸버그가 12/16 보도 — 앤트로픽이 엔비디아 칩 구매용 약 170억 달러 차입을 대주단(아폴로·블랙스톤·골드만삭스)과 협상 중, 엔비디아가 칩 미래가치의 약 25%를 받치는 구조, 엔비디아가 올해 발표한 5,000억 달러 금융 플랫폼의 첫 거래, 미체결(business-standard, disruptionbanking, zerohedge 요약). 12/17 반도체 랠리의 주재료로 보도(Yahoo 라이브 블로그 제목 「Nasdaq soars 4% … as Nvidia leads tech rally」).
  2. **대중 칩 수출**: 트럼프가 시진핑에게 칩 수출 확대 의향을 밝혔다는 중국 측 발표(백악관 미확인, 검색 요약) — 12/16부터 이어진 재료.
  3. **루트닉 상무장관 상원 은행위 청문회**: 엔비디아 칩 밀반출 단속 지연 책임 공방(Axios, news 요약). 텔레그램(FastStockNewsUSA)은 황 CEO의 2028년 전 사임 가능성 예측시장 확률이 55%→41%로 내려갔다고 전함 — 단일 출처, 미확인.
  4. 반도체 ETF(SOXX·SMH) 각 +8% 이상, 11/23 이후 최고의 날(검색 요약).
- **장 마감 뒤**: 마이크론 실적 후 시간외 하락, CNBC 라이브 헤드라인 「Nasdaq-100 futures slide, dragged lower by Micron's post-earnings slump」. 나이키는 매출·EPS 모두 예상 하회, 북미 -8%, 중국 -29%(CNBC, news 요약).
- **해외**: 닛케이 +2.99%, DAX +1.42%, 유로스톡스50 +1.72%, 항셍 -0.38%(price_context.global_close).
- 출처: Yahoo Finance 라이브 블로그, CNBC, Reuters via investing.com, Bloomberg(business-standard 등 재인용), Axios, 텔레그램 공개 채널.

## ② 채권·금리 맥락

- **결론**: 위험선호 회복·유가 상승과 함께 전 구간이 10bp 안팎 올랐다. 2년물 4.817%(+11.1bp), 5년물 4.831%(+11.5bp), 10년물 4.995%(+10.6bp), 30년물 5.379%(+8.8bp). 2s10s 17.8bp(12/16 18.3bp, 동일 기준일), 5s30s 54.8bp. 1주 전(12/10) 대비 2년물 +4.8bp, 10년물 +7.6bp.
- **정책 기대(macro_lens, 연방기금 선물)**: 1월 회의(2027-01-27) 뒤 내재금리 4.36%(12/16 4.34%, 1주 +3bp), 3월 회의 뒤 4.537%, 6개월 4.67%(12/16 4.63%). 정책금리 4.00~4.25%, EFFR 4.14%(12/16). → 2년물 +11.1bp 가운데 정책 경로가 설명하는 몫은 작다. 2년물−6개월 내재금리 차이는 14.7bp로 12/14~16의 6.6~7.6bp에서 12/3~12/11 범위(12.1~18.3bp)로 복귀(계산은 학습·복기).
- **보도된 해석**: CNBC 「Treasury yields rise for a second day as stocks recover and oil climbs」 — 안전자산 수요 후퇴와 유가 상승(검색 요약). Newsquawk 「Stocks rally in tech led rebound, weighing on bonds」.
- **같은 날 물가·연준 재료**: 11월 수입물가 +0.8% m/m(다우존스 예상 -0.2%, 텔레그램은 예상 -0.4%로 전해 출처마다 다름), 전년 대비 +9.7%, 석유 제외 +6.7%(보도). 하맥 클리블랜드 연은 총재가 내년 「몇 차례 더」 인상이 필요하다고 말했다는 보도가 있으나 원문·날짜 미확인(⑦).
- **FedWatch**: 12/17 값 미확보. 12/14 무렵 1월 인상 확률 80% 초반(코인페이퍼), 12/11 71.2%(Jin10 via gate.com) — 방법·시점이 달라 직접 비교 불가.
- **글로벌**: ECB 2.50%→2.75% 인상, 영란은행은 예상(인상 80% 이상 반영)과 달리 4% 동결(5대 4)(CNBC). 미-독 2년물 금리차 173.6bp(1주 +1.6bp), 미-영 2년물 11.3bp(1주 +19.1bp — 영란은행 동결과의 연결은 추정이라 원인으로 쓰지 않는다).
- **수요·변동성**: MOVE 87.84(1주 +1.75). 직전 입찰 12/10 30년물 재발행(응찰배율 2.57, 수요 강함). 다음: 12/22 20년물, 12/23 5년 TIPS(auctions.json).
- 출처: CNBC, Newsquawk via zerohedge, Babypips, Coinpaper, Telegram.

## ③ 메모리/DRAM (뉴스·산업 브리프 재료)

- 정규장: 마이크론 859.81달러 +7.24%, 웨스턴디지털 +9.27%, 시게이트 +11.14%, 삼성전자 +2.87%, SK하이닉스 +4.08%(서울 12/17 종가).
- **마이크론 FQ1 2027(9~11월, 12/17 장 마감 뒤)** — CNBC·StockAnalysis·텔레그램 요약, 원문 미열람:
  - 매출 636.1억 달러(전년 136.4억, +366%), 9/30 회사 가이던스 615억±15억 상단 초과, 예상 약 621억~622억. 조정 EPS 39.93달러(예상 약 38.3~38.4). GAAP 순이익 472억 달러(주당 41.19).
  - 다음 분기 가이던스 매출 680억±15억 달러, EPS 약 43.15달러(LSEG 676.4억·42.33 소폭 상회). 일부는 700억 달러 이상을 기대(텔레그램).
  - 총이익률 86.7%(CNBC; StockAnalysis 표 약 87%), 전 분기 대비 정체라는 지적(단일 출처). 1/1 계약가 재설정 뒤에도 HBM 수익성이 범용 DRAM보다 낮다는 경영진 언급이 투자자에게 부담(단일 출처).
  - 회사: AI 수요로 2027·2028년에도 수급 빠듯, 고객 장기계약 2031년까지(CNBC). 자사주 매입 360억 달러 추가, 분기 배당 0.15달러.
  - 시간외: -4.3%(16:15 ET, StockAnalysis), -6%(Seeking Alpha), -8.16%·789.63달러(다른 보도) — 측정 시점이 달라 범위로만 쓴다.
- 기타: 삼성전자 텍사스 투자 최대 1,331억 달러로 확대·팹 3곳 추가(텔레그램 d_ticker). 브로드컴 10-Q: 한 고객에 AI 랙 구매 담보대출 최대 157억 달러, 서버 임대 2건 잔존가치 보증 85%·72.5%(텔레그램 d_ticker, 원문 미열람). 중국 빅테크가 삼성·SK하이닉스에 장기계약 물량 축소·가격 인하를 요구한다는 텔레그램 요약은 검색으로 확인되지 않음(10월에는 반대로 10년 장기계약 요청 보도) — ⑦.

## ④ AI 인프라 (뉴스·산업 브리프 재료)

- 정규장: 마벨 +11.02%, 코히런트 +10.96%, 루멘텀 +10.94%, GE 버노바 +4.97%, 버티브 +5.08%. 광학·네트워킹이 전력설비의 두 배 넘게 올랐다.
- 재료: 앤트로픽 170억 달러 엔비디아 칩 금융(①), 브로드컴 벤더 금융 공시(③), 대중 칩 수출 보도. 전력설비 고유 재료는 확인되지 않음.
- 엔비디아가 해외 클라우드에 서버를 팔지 않고 소유권을 유지하며 GPU 시간당 수익을 나누는 모델을 제안 중이라는 보도(텔레그램 FastStockNewsUSA, 원문 미확인).
- 오픈AI 스마트 스피커 출시 2027년 2월→3~4월 이후로 지연(디 인포메이션 via Ars Technica).

## ⑤ 당일 경제지표 발표 (scheduled_releases: claims, housing-starts, philly-fed)

| 발표 | 기준 | 실제 | 직전 | 컨센서스(확인 범위) | 발표 |
|---|---|---|---|---|---|
| 신규 실업수당 청구(SA) | 12/12주 | 181,000 | 195,000(수정, 원래 193,000) | 190,000~195,000(출처마다 다름, 원문 미열람) | 12/17 08:30 ET, DOL |
| 4주 평균 | 12/12주 | 187,000 | 192,250 | — | 〃 |
| 계속청구(SA) | 12/5주 | 1,683,000 | 1,653,000(수정) | 미확인 | 〃 |
| 주택착공(SAAR) | 11월 | 1,191,000 | 1,282,000(10월 수정) | 미확인(검색 실패) | 12/17 08:30 ET, Census |
| 건축허가(SAAR) | 11월 | 1,191,000 | 1,297,000(10월 수정) | 미확인 | 〃 |
| 필라델피아 연은 제조업 | 12월 | 2.3 | 6.3 | 12.3(finobird) / 12.0(fxbrokertrust) | 12/17 08:30 ET, 필라델피아 연은 |

- 실제·직전치는 econ_indicators.json / macro_metrics.json(FRED). 건축허가는 macro_lens permits 행(released_at 2026-12-17).
- 수입물가(+0.8% m/m)는 수집 파일에 없는 지표로 보도로만 확인 — 수치 인용 시 출처 표기 필수(②).
- 30년 모기지 금리 7.15%(macro_lens mortgage30, 12/17).

## ⑥ 시장 해석·FedWatch

- 청구: 「사이버 공격으로 일부 주의 보고가 불완전했을 수 있다」는 분석가 지적(검색 요약). NELP 에버모어는 12/10~11 AP 인터뷰에서 「다음 주 청구 수치에 영향을 줄 것」, 인위적으로 낮게 나올 수 있다고 말했다.
- 필라델피아 연은: 예상 크게 하회, 4개월 연속 하락, 고용 5월 이후 최저, 6개월 전망 1월 이후 최저(Trading Economics, 보도). 12/9 연준 인상 뒤 첫 필라델피아 조사.
- 정책 경로: 1월 내재금리 4.36%(+2bp)·6개월 4.67%(+4bp)로 인상 기대는 소폭 강화. FedWatch 12/17 값 미확보(12/14 무렵 80% 초반 보도). 블룸버그 이코노믹스는 1월·3월 각 25bp 인상 뒤 11월 인하를 예상한다고 전해짐(텔레그램 lim_econ, 원문 미열람). 보우먼 부의장: 인플레 억제 최우선·노동시장 취약 진단(같은 출처).
- FedWatch와 선물 내재금리는 다른 척도 — 같은 시점·같은 회의끼리만 비교.

## ⑦ 미확정 항목

1. FedWatch 1월 인상 확률 12/17 값 — 미확보(검색 결과 12/14 이전 값뿐).
2. 하맥 총재 12/17 발언 — 날짜·문구 원문 미확인. 쓰지 않거나 「보도」로만.
3. 주택착공·건축허가 컨센서스 — 검색 실패. 쓰지 않는다.
4. 수입물가 컨센서스 — -0.2%(다우존스, CNBC 요약) vs -0.4%(텔레그램). 원문 미열람.
5. 마이크론 시간외 하락폭 — 보도마다 -4.3%~-8.16%(시점 차이). 총이익률 정체·HBM 수익성 언급은 단일 출처.
6. 중국 빅테크의 메모리 장기계약 축소 요구 — 텔레그램 단일 출처, 검색으로 미확인.
7. 황 CEO 사임 확률 55%→41% — 텔레그램 단일 출처.
8. 다음 청구 발표일 — 12/24(목) 08:30 ET가 유력(DOL 원칙·제3자 캘린더), dol.gov 미확인.
9. 움직인 종목 g2~g5 원인 — 확인된 재료 없음(아래).
10. 미-영 2년물 금리차 1주 +19.1bp의 원인 — 영란은행 동결과 연결은 추정. 쓰지 않는다.

## 움직인 종목의 이유 (movers.json)

- **g1 반도체(상승; NVDA +11.75%, MU +7.24%, AVGO +7.87%, AMD +11.6%, INTC +9.21%, MRVL +11.02%, TXN +6.45%, QCOM +6.87%, MPWR +11.38%, ADI +6.96%)**: 앤트로픽의 약 170억 달러 엔비디아 칩 구매 금융 협상(엔비디아 약 25% 잔존가치 보증, 블룸버그 12/16 보도)과 트럼프의 대중 칩 수출 확대 의향 보도, 루트닉 청문회가 겹친 반도체 랠리 — 반도체 ETF +8% 이상(Yahoo 라이브 블로그·business-standard·disruptionbanking 검색 요약). 마이크론은 실적 기대가 더해짐.
- **g2 인터랙티브 미디어(상승; GOOGL +5.23%, GOOG +5.09%)**: 확인된 재료 없음(검색 결과 12/17 보도 없음).
- **g3 제약(하락; LLY -0.46%)**: 확인된 재료 없음.
- **g4 IT 컨설팅(하락; ACN -3.13%)**: 확인된 재료 없음(12/17 실적 발표 여부 확인 못 함 — 검색은 6월·9월 실적만 반환).
- **g5 바이오(상승; MRNA +9.61%)**: 확인된 재료 없음.

## ⑧ 신규 발표 해부 (headline_releases 3건)

### ⑧-1 신규 실업수당 청구 — DOL, https://www.dol.gov/ui/data.pdf (releases/claims.txt, index ok:true, verified)
- 12/12주 계절조정 신규청구 181,000(전주 대비 -14,000). 원문: 「The previous week's level was revised up by 2,000 from 193,000 to 195,000.」 4주 평균 187,000(-5,250), 전주 평균 191,750→192,250 수정.
- 계속청구(12/5주) 1,683,000(+30,000), 전주 1,661,000→1,653,000 하향 수정. 보험실업률 1.1% 보합.
- 비계절조정: 원문 「totaled 208,581 … a decrease of 58,093 (or -21.8 percent) … The seasonal factors had expected a decrease of 42,496 (or -15.9 percent)」 — 계절 요인 예상보다 5.9%p 더 줄었다. 전년 같은 주 255,177.
- **특이 요인**: 주별 표에서 코네티컷·메릴랜드·뉴저지는 「*Denotes state estimate」, 캔자스·메인·미시시피는 「**Denotes DOL estimate」로 표시 — 6개 주 값이 실제 집계가 아닌 추정치다. CNBC(12/17)는 노동부 감찰관실이 주 실업보험 시스템 사이버 공격을 수사 중이며 최소 17개 주가 피해, CT·KS·ME·MD·MS·MO·TX가 온라인 접속을 제한했고 코네티컷 시스템은 12/22 재가동 예정이라고 전했다.
- 주별 비계절조정 속보: 텍사스 7,309(전주 15,707), 캘리포니아 40,062(50,590), 뉴욕 13,876(22,525), 펜실베이니아 10,972(16,422), 미주리 1,576(2,881). 접속 제한 7개 주 합계 -35.1% vs 나머지 -20.2%(계산은 학습·복기).
- 전주(12/5주) 최대 증가 주: 캘리포니아 +15,831, 뉴욕 +9,858, 텍사스 +6,288(원문, 거주지 기준).
- 연방 공무원 신규청구(UCFE) 840(+319, 12/5주).
- **의미**: 헤드라인 181,000은 해고가 낮다는 신호로 읽히기 쉽지만, 6개 주 추정치와 접속 제한 주의 이례적 감소가 섞여 노동시장 강세를 과장했을 가능성이 있다. 연준 관점에서는 한 주 값보다 다음 주 반등·수정 여부가 판단 근거다. 계속청구는 오히려 늘었다.
- 구성 항목(components): 없음(anatomy components_short) — 원문 서술로만 다뤘다.

### ⑧-2 주택착공·건축허가 11월 — Census/HUD, https://www.census.gov/construction/nrc/pdf/newresconst.pdf (releases/housing-starts.txt, ok:true, verified)
- 착공 1,191,000(SAAR), 원문 「7.1 percent (±12.6 percent)* below the revised October estimate of 1,282,000」 — 90% 신뢰구간이 0을 포함해 통계적으로 유의하지 않다. 전년 대비 -9.7%(±11.9%, 역시 비유의).
- 단독주택 착공 786,000(10월 수정 841,000 대비 -6.5%, ±10.2% 비유의), 5가구 이상 389,000. 완공 1,109,000(-12.4%, ±9.1% — 유의), 단독 완공 741,000(-17.7%).
- 건축허가 1,191,000(10월 수정 1,297,000 대비 -8.2%, 전년 대비 -15.8%), 단독 허가 743,000(-4.4%).
- 지역(표 3a): 남부 착공 561,000(-22.7%, ±20.3%), 서부 278,000(+24.7%), 북동부 155,000(+44.9%) — 남부가 감소를 주도.
- 6개월 궤적(착공 SAAR, 천 호): 6월 1,439 → 7월 1,369 → 8월 1,280 → 9월(r) 1,197 → 10월(r) 1,282 → 11월(p) 1,191. 연초 대비 누계 -1.9%.
- 수정: 9월·10월 모두 수정(r) 표기, 원래 10월 발표치는 원문에 없음.
- 공지: 2027년 1월분(2/18 발표)부터 표본 재설계, 비허가 지역 추정 중단.
- 구성 항목 components: 단독주택 착공 786,000, 완공 1,109,000(FRED·원문 일치).
- **의미**: 허가가 착공과 같은 수준까지 내려와 선행 지표도 약하다. 모기지 7.15%(macro_lens)와 함께 금리 민감 부문의 둔화를 보여 주지만, 착공 월간 변화는 통계적으로 유의하지 않아 한 달 값으로 성장 판단을 바꾸기 어렵다. 주택건설 유닛(fund_board 3개월 상대 +5.76%, 8위)의 가격 근거에는 약화 쪽 재료.

### ⑧-3 필라델피아 연은 제조업 12월 — Philadelphia Fed
- **원문 없음 — releases/index.json 행 ok:true·verified이나 path 없음(published:false, note impersonate=safari).** 검증된 사본이 커밋되지 않아 원문을 읽지 않았다.
- FRED·원문이 일치 확인한 구성 항목(components): 헤드라인 2.3(11월 6.3), 신규주문 21.5, 출하 26.7, 고용 5.3, 지불가격 51.3, 6개월 뒤 전망 26.4.
- 수취가격은 FRED에 있으나 원문 대조 실패(not_in_text) — 쓰지 않는다. 보도는 「절반 넘게 하락」(Trading Economics 류)이라고만 전한다.
- **의미**: 헤드라인은 예상(12.0~12.3 보도)을 크게 밑돌았지만 신규주문·출하는 플러스를 유지해 헤드라인과 세부가 엇갈린다. 지불가격 51.3은 투입 비용 압력이 남아 있음을 보여 준다 — 성장 둔화와 비용 압력이 함께 있는 구성.

## ⑨ 연준 이벤트 반응

- fed/events.json의 tier 1 이벤트(12/9 FOMC 성명·SEP)는 fresh:false → 이 절 생략.

## ⑩ 민간 설문 발표

- scheduled_releases에 ISM·S&P Global·컨퍼런스보드·ADP·뉴욕 연은이 없고, macro_lens에서 released_at 2026-12-17인 설문 행도 없다 → 해당 없음. (S&P Global 12월 속보는 12/16 발표분으로 12/16 노트에서 다뤘다.)

---

## 운용 판단 브리핑

**오늘의 범위와 공백**: 반도체 주도 +3.19% 랠리, 금리 전 구간 +9~12bp, 달러 약세(달러지수 -0.52%, 원/달러 -1.12%, 엔/달러 -0.41%), 유로 +0.57%(ECB 인상·영란은행 동결), 브렌트 87.42달러(+2.82%, 이란의 하루 최다 유조선 공격 보도 — Al Jazeera/로이터), 천연가스 -7.26%(원인 미확인), 금 +1.27%. 공백: FedWatch 12/17 값, 하맥 발언 원문, 주택착공 컨센서스, 마이크론 원문, g2~g5 원인.

### 핵심 질문 1 — 금리: 2년물 +11bp는 정책 재평가인가, 안전자산 수요 후퇴인가
- 관측: 2년물 4.817%(+11.1bp)이나 1월 회의 뒤 내재금리 4.36%(+2bp), 6개월 4.67%(+4bp). 2년물−6개월 내재금리 차이 7.6bp → 14.7bp, 12/3~12/11 범위(12.1~18.3bp) 복귀.
- 기대(시장 가격): 1월 인상을 대부분 반영(내재금리 4.36% vs 정책 상단 4.25%; FedWatch 12/14 무렵 80% 초반 보도). 12/12주 청구 설문 예상 190,000~195,000.
- 해석(우리): 오늘 상승의 대부분은 12/14~16 안전자산 수요가 풀린 결과. 청구 181,000은 사이버 공격 주의 접수 차질로 눌린 값이라 노동시장 강세 근거로 약하다.
- 대안: 수입물가 +0.8%(예상 -0.2%~-0.4%를 크게 상회, 보도)·낮은 청구·하맥 매파 발언(미확인)이 실제로 인상 기대를 키웠고, 선물보다 2년물이 먼저 움직였을 뿐.
- 구분 관측: 12/24(예정) 12/19주 청구 — 188,000 이상이고 접속 제한 주가 더 크게 반등하면 우리 해석 지지, 174,000 이하이면 대안. 12/23 PCE·GDP 뒤 1월 내재금리.
- 촉매·기한: 12/23 08:30 ET PCE·GDP(직전 글 기준), 12/24 08:30 ET 청구(제3자 캘린더). 12/22 20년물, 12/23 5년 TIPS 입찰.
- 투자 활용(조건부): 직전 글의 기본 전망(향후 6개월 동결, 선물은 두 차례 인상 반영 → 중단기 국채 가격 상승 여지, 확신 낮음)은 유지. 오늘은 그 전망에 불리한 지표(수입물가)와 신뢰도가 낮은 지표(청구)가 섞여 판단을 바꾸지 않는다. 새 상품 제안 없음 — 청구 반등 확인 전 2년물 방향 판단을 서두를 이유가 없다.
- 연결: 가설 us-2026-12-17-claims-cyber-distortion(신규). 입력: market_data.yields.*, macro_lens.rows.ff_post_m1 / ff_implied_6m / ff_gap_6m, releases/claims.txt.

### 핵심 질문 2 — AI 반도체: 벤더 금융·보증은 위험인가 수요 확인인가, 메모리 고점론은 어디로 옮겨 갔나
- 관측: 엔비디아 +11.75%, 공급망 전반 급등, 광학 > 전력설비. 엔비디아가 약 25%를 받치는 앤트로픽 금융이 호재로 읽혔다. 장 마감 뒤 마이크론은 매출·가이던스 모두 예상 상회에도 시간외 4~8% 하락.
- 기대: 마이크론 가이던스 LSEG 676.4억 달러, 일부 700억 달러 이상 기대(보도). 엔비디아·전력설비 상대수익 기대는 미측정(기대 격차 모름).
- 해석: 12/14 「보증 부담이 엔비디아에 집중」 가설은 방향상 크게 약화 중(지수 대비 +8.41%p, 약화 문턱 +4.78%p 초과, 결론 12/18). 시장은 보증을 자금조달 가능성 확대로 읽었다. 메모리는 실적이 아니라 마진 정체·HBM 수익성이 쟁점(단일 출처).
- 대안: 오늘 칩 급등은 수출 규제 완화 기대·청문회 불확실성 해소·분기 만기 전 포지션의 합이라 금융 보도 하나로 귀속할 수 없다.
- 촉매·기한: 12/18 정규장(마이크론 시험 창 12/17 종가→12/18 종가, 엔비디아·전력설비 비교 결론), 12/18 분기 만기.
- 투자 활용: 반도체·AI 하드웨어 유닛은 fund_board 3개월 상대 -12.69%p(25개 중 24위)로 여전히 하위 — 하루 급등이 3개월 가격 근거를 뒤집지 않았다. 마이크론 시간외 반응이 정규장에서 유지되는지가 메모리 쪽 판단의 다음 관측. 추천·비중 제안 없음.
- 연결: 리뷰 us-2026-12-17-review-nvidia-guarantor-interim, us-2026-12-17-review-micron-print-pre, us-2026-12-17-review-ai-buildout-interim.

### 기존 판단 변화
- 유로(12/16): ECB 인상 전제 충족, 12/17 컷 1.0731로 약화 문턱(1.0711) 초과 — 금리차 불변·브렌트 상승에도 유로가 올라 성장·에너지 설명과 반대. 결론 12/18 컷. 리뷰 us-2026-12-17-review-euro-interim.
- 전력설비 vs 광학(12/11): 12/11→12/17 -3.553%p로 견해 쪽으로 돌아섰지만 문턱 -6.55%p 미달, 격차를 만든 재료는 칩 고유 재료(가설 경로 아님).
- 금리 전략적 시사점(12/16 글): 유지. 실행 제약·독자 보유 정보 없음.

### 실행상 한계
- 장중 시세는 30분봉(intraday.json)만 — 지표 발표(08:30 ET) 직후 반응은 정규장 전이라 측정 불가. 국채는 16:00 ET 컷, 독일은 현지 마감이라 금리차는 시각이 섞인 값.

---

## 학습·복기

### 1. 직전 질문
- 직전 글: posts/2026-12-16.html(prev_post.html 요약 파일, commit d2a813d2), 날짜 2026-12-16, `data-research-cycle="us-2026-12-16-daily-cycle"`.
- 시험 조건·출발 값·기한은 연구 원장(research/us) 기록에서 옮김:

| ID | 출발 값 | 지지 | 약화 | 기한 | 12/17 상태 |
|---|---|---|---|---|---|
| us-2026-12-11-ai-buildout-vs-chips-split | 12/11 종가, 전력 2종 vs 광학 3종 같은 비중 | 12/11→12/18 차이 ≤ -6.55%p | ≥ +6.55%p | 12/18 21:00Z | -3.553%p, 판정 범위 안(중간 리뷰) |
| us-2026-12-14-nvidia-guarantor-financing-risk | 12/14 종가 NVDA 123.62, S&P 6,984.58 | 차이 ≤ -4.78%p + 공급망 8종 > NVDA | ≥ +4.78%p | 12/18 21:00Z | +8.411%p, 약화 문턱 초과(중간) |
| us-2026-12-15-micron-print-vs-memory-peak | 12/17 종가 859.81(시험 기점) | 12/17→12/18 MU−S&P ≥ +3.95%p + 가이던스 > 직전 분기 실적 또는 가격 상승 지속 | ≤ -3.95%p | 12/18 21:00Z | 시험 전, 가이던스 680억 > 실적 636.1억 |
| us-2026-12-16-euro-growth-energy-vs-rate-gap | 12/16 16:00 ET 컷 1.0670 | 12/18 컷 ≤ 1.0630 + 금리차 ≤ 173.6bp + 브렌트 ≥ 85.02 | ≥ 1.0711 | 12/18 21:00Z | 1.0731, 약화 문턱 초과(중간) |

- 12/10 가설(us-2026-12-10-ppi-retail-vs-front-loaded-path)은 12/16 리뷰에서 종료.

### 2. 오늘의 질문(신규 가설)
- us-2026-12-17-claims-cyber-distortion — 관측·해석·대안·구분 증거는 운용 판단 브리핑 질문 1 참조. 기대 종류: market_price(1월 내재금리 4.36%) + 설문(12/12주 청구 190,000~195,000, 보도).
- 시험: 12/19주 계절조정 신규청구 속보 ≥ 188,000 지지 / ≤ 174,000 약화, 그 사이 판정 불가. 메커니즘: 접속 제한 7개 주 비계절조정 증가율 > 나머지 주, 또는 12/12주 181,000 상향 수정. test_start 2026-12-23T13:30Z(수요일 조기 발표 가능성 포함), deadline 2026-12-24T15:00Z.
- 주가 비교가 아니므로 us_comparison_v1 파일은 만들지 않음.

### 3. 계산 (재현 가능)
스크립트·출력: `.research-drafts/us/2026-12-17/` (calc.py → calc_out.txt, claims_calc.py → claims_out.txt, ffhist.py → ffhist_out.txt). 입력: data/history/market.jsonl(12/17 행 포함), data/history/macro_series.json ICSA, DOL 원문 주별 표, git 이력의 data/macro_lens.json.

- (a) 2년물 하루 변화: market_data.yields.2Y.bp = 11.1bp (4.817−4.706)×100, 둘 다 16:00 ET naver 컷. 기존 필드 재사용.
- (b) 2년물 − 6개월 내재금리: (4.817 − 4.67)×100 = 14.7bp (12/17); (4.706 − 4.63)×100 = 7.6bp (12/16). 12/3~12/11: 18.3, 17.4, 16.1, 16.6, 12.6, 13.9, 12.1bp. 주의: ff_implied_6m의 관측 시각은 날짜만 있음(16:00 ET 컷과 정확히 같은 시각인지 미확인), 표본 11일.
- (c) 접속 제한 7개 주(CT·KS·ME·MD·MS·MO·TX) 비계절조정 속보 청구: 18,374 vs 전주 28,295 → (18374/28295−1)×100 = -35.1%. 나머지: 190,207 vs 238,379 → -20.2%. 계절 요인 예상 -15.9%(원문). 7개 주는 전주의 10.6%, 감소분의 17.1%. 주 목록은 CNBC 12/17 보도 기준.
- (d) 계절조정 신규청구 주간 변화 절댓값 평균(2025-12-13~2026-12-12, 52주): 7,135(중앙값 6,000) → 문턱 181,000 ± 7,000.
- (e) 중간 리뷰 수치(calc_out.txt): 전력 2종 12/11→12/17 +14.015%, 광학 3종 +17.568%, 차이 -3.553%p, S&P +1.846%. 엔비디아 12/14→12/17 +11.446%, S&P +3.036%, 차이 +8.411%p, 공급망 8종 +17.269%, XLK +8.023%. 유로/달러 1.067008 → 1.073076(+0.569%), 브렌트 85.02 → 87.42, 달러지수 106.588 → 106.039.
- 실행 명령: `python3 calc.py /home/user/fdo2a.github.io/data/history/market.jsonl`, `python3 claims_calc.py`, `python3 ffhist.py` (draft 디렉터리에서).

### 4. 다음 시험
- 12/18 16:00 ET: 유로 컷·엔비디아·전력설비 비교 결론, 마이크론 첫 시험 창 종료(종가 대 종가, 시간외 미반영).
- 12/24 08:30 ET(제3자 캘린더 기준, 12/23 가능성 포함): 12/19주 청구 — 신규 가설 판정.
- 12/23 08:30 ET: PCE·GDP — 직전 글의 전략적 시사점(1월 내재금리가 12/16 4.34%보다 낮아지는지) 점검.

### 원장 기록
- CYCLE_ID: us-2026-12-17-daily-cycle — research/us 에 2026-12-18 06:26Z append 완료, validate valid (records 269). 신규 가설 prospective=true. 커밋하지 않음
- 신규 가설: us-2026-12-17-claims-cyber-distortion
- 리뷰: us-2026-12-17-review-ai-buildout-interim, us-2026-12-17-review-nvidia-guarantor-interim, us-2026-12-17-review-micron-print-pre, us-2026-12-17-review-euro-interim (모두 open)
- unresolved: 없음(열린 가설 4건 모두 오늘 리뷰 있음)


## 미국 일간 가설 비교 (작성·검토용)
시장 판단 및 전략에서 당일 판단에 영향을 준 차이를 설명한다. 시장가격·설문·보도된 견해를 구분한다.
시장 기대가 미상이면 시장 예상과 달랐다고 쓰지 않는다. 가격 방향과 원인의 근거를 따로 대조하고,
경쟁 설명과 구분되는 공시·발표 근거가 없으면 원인을 유보한다. 동시 사건, 사전 유보 조건과 기한을 지킨다.
아래 비교는 종가 기준의 보조 분석이다. 기존 원장 판정을 바꾸지 않는다. 짧은 표본과 비교군 구성에 유의한다.
확인된 비교 방향과 추정의 한계를 관련 문단에 녹인다. 내부 계산 수치를 그대로 옮기지 않고 기존 출처 검사를 지킨다.
검토자는 근거 없는 인과 주장과 중간 결과를 최종 판정으로 쓴 문장을 바로잡는다.
2026-12-11~2026-12-17 미국 종가, 복수 종목은 동일가중. 전력설비 2종목의 수익률은 S&P 500 대비 우위, 광학·네트워킹 3종목 대비 열위. 20거래일 시장 베타 조정 후 우위, 일간 등락률 절댓값이 가장 큰 날(2026-11-23)을 추정에서 빼면 우위. 40거래일 시장 베타 조정 후 우위, 일간 등락률 절댓값이 가장 큰 날(2026-11-04)을 추정에서 빼면 우위.
2026-12-14~2026-12-17 미국 종가, 복수 종목은 동일가중. 엔비디아의 수익률은 S&P 500 대비 우위, 기술 업종 대비 우위. 기술 업종 ETF에 대상 종목이 포함될 수 있다. 20거래일 시장 베타 조정 후 열위, 일간 등락률 절댓값이 가장 큰 날(2026-11-23)을 추정에서 빼면 우위. 40거래일 시장 베타 조정 후 우위, 일간 등락률 절댓값이 가장 큰 날(2026-11-23)을 추정에서 빼면 우위. 추정 방식에 따라 부호가 바뀌어 종목 고유 요인으로 단정하기 어렵다.
2026-12-14~2026-12-17 미국 종가, 복수 종목은 동일가중. 엔비디아의 수익률은 S&P 500 대비 우위, 엔비디아 제외 공급망 8종목 대비 열위. 20거래일 시장 베타 조정 후 열위, 일간 등락률 절댓값이 가장 큰 날(2026-11-23)을 추정에서 빼면 우위. 40거래일 시장 베타 조정 후 우위, 일간 등락률 절댓값이 가장 큰 날(2026-11-23)을 추정에서 빼면 우위. 추정 방식에 따라 부호가 바뀌어 종목 고유 요인으로 단정하기 어렵다.

## 미국 일간 근거 자료 (이전 거래일과 당일 구분)
과거 자료는 당시 보도와 전망의 근거다. 당일 발생한 일이나 지시로 취급하지 않는다.
당일 발표 세부 항목 원문: data/releases/housing-starts.txt

당일 발표 세부 항목 원문: data/releases/claims.txt

전일 자체 전망 변경 조건 (data/macro.json policy_path.falsifier, 변경 이력 data/history/macro.jsonl): 12월 10일에 정한 전망 변경 기준을 유지한다. 12월 근원 CPI 전월비가 0.3% 이상이면 6개월 전망을 25bp 인상으로, 0.4% 이상이면 50bp 인상으로 바꾼다.

연준 경제전망 당시 기록 (2026-12-09): research/us/evidence/356da76f4716021afecfb858e26bf563925f520bfeee2f7f3912dc2644badd85

이전 거래일 2026-12-16 검색 요약 (원문 아님, research/us/evidence/d17dcdf2a3f840782f32f75e7ca14733b64e570de2df63f8608bf09255c96b17)
# Web search result summaries for the 2026-12-16 US session (observed 2026-12-16 22:20-22:45 UTC)
Originals not opened: WebFetch to fxstreet, sedaily, iux24, newsquawk, pmi.spglobal.com failed (host not resolvable from this environment). Text below is the search tool's summary of result snippets.

## Session
- fxstreet "Dow Jones Industrial Average snaps losing streak on a chip rebound" (2026-12-16); sedaily "Chip Stocks Rebound on Micron-Apple Deal, China Hopes; Nasdaq Jumps" (2026-12-17); world-today-news "U.S. Stocks End Losing Streak as Chipmakers Surge on Micron-Apple Deal, TSMC Plan": Micron ~+8% on $8.5bn contract to supply US-made memory to Apple; Philadelphia Semiconductor Index ~+6%; AMD +9.3%, Qualcomm +7.7%, Intel +4.5%, Broadcom +3.1%; chips also rose after Beijing (Xinhua) said Trump told Xi he is willing to export more chips to China at the Doral dinner; first day since Dec 3 all three main indexes closed higher; a $22.6bn TSMC Texas fab plan cited by one report (via Milanofinanza, single source).
- bnnbloomberg/AP "AI chip stocks lead the way for best day in weeks": Dow +202 pts (+0.4%), Nasdaq +1.5%, a day after both erased YTD gains; Dow ended 5-day losing streak.
- invezz "Nasdaq closes 1.4% higher as chipmakers rally": stocks closed higher recovering from early volatility; economic data reinforced expectations of another Fed hike in January.
- Yahoo live blog: Dow turned lower in first minutes of trading; premarket Micron, AMD, Broadcom, Nvidia up.
- CNBC (news file) Options Action: CoreWeave +7%, VIX fell to 24.
- Apple: Apple slipped <1% (yahoo/fool summaries); Apple committed ~$8.5bn to buy memory from Micron's Manassas, Virginia plant for in-house 5G modems, production from 2028; Micron adding >$1bn capacity there.
- 24/7 Wall St (2026-12-16): Sandisk +12% alongside Micron's Apple deal, read as tight memory supply though Sandisk not party; WDC and STX each ~+11%. Yahoo: Western Digital +7% intraday on Trump-Xi chip cooperation headline.
- GE Vernova: doubled quarterly dividend to $1.00 and expanded buyback to $20bn (announced Dec 15; gurufocus/seekingalpha); fool.com +8.63% at 4pm; cryptobriefing attributes to Jabil results ($12.5bn revenue, raised AI guidance) easing AI-infrastructure slowdown fears; Vertiv, Bloom Energy also up (no figure). Jabil results not confirmed by a second source.
- Eli Lilly: no dated report found for Dec 16. Dell: no Dec 16 report found.

## Rates / Fed
- CNBC "10-year Treasury yield rises as investors weigh retail sales data" (2026-12-16) via summaries: 10Y ~4.89% early afternoon +~5.2bp, 30Y similar; report briefly pulled yields lower before they recovered and rose.
- spokesman/AP, financefeeds, fxbrokertrust, e8markets: November retail sales 0.0% ($748.7bn), in line; control group +0.7% vs 0.4% expected, 4th straight monthly gain; gas stations -5.3%. Futures pricing ~80-81.5% chance of January hike, little changed from morning (fxstreet 81.5%, finimize 80.4% CME FedWatch); Kalshi/Polymarket ~78% (defirate, Dec 16). BMO's Scott Anderson: report keeps Fed focused on inflation, raises odds of a January hike.
- Pre-release consensus (Dec 14 preview journalarta): headline 0.0%, ex-autos -0.1%.

## FX
- financialmarkets.com "The Dollar Hit a 21-Month High as the Euro and Sterling Sank to 2026 Lows, Hours Before Three Central Banks Decide"; marketscreener/Reuters "Dollar scales new highs on hawkish Fed projections, fresh US data": DXY highest since March 2025; euro -0.9% to ~$1.0665, 2026 low; eurozone flash composite PMI 51.3 (Nov 51.9, exp 52.0), services 50.9 six-month low, Germany/France weak; ECB hike expected Thursday; one analyst cited French political/fiscal risk.
- ECB previews (morningstar, rankiapro, tiomarkets): ECB decision Thu 2026-12-17, all 73 Reuters-poll economists expect deposit rate 2.50->2.75%; derivatives imply 99.1% probability; debate is March 2027 (ING: last hike for a while). BoE decision same Thursday (one preview, unverified).

## Oil
- Anadolu via ua.news: Brent +3.8% to $86.30 after IRGC said four tankers hit by explosions/fires near Hormuz, recovering from a four-month low earlier in the day; US CENTCOM said no ships were targeted. IEA/banks forecast 2027 glut; Brent $83.80 on Dec 15.

## Flash PMI (S&P Global, Dec 16)
- stockanalysis/kitco/newsquawk/thecompanychronicle/mlq.ai: composite 53.7->51.3 (9-month low), services 51.7 (exp 54.5, prev 53.8), manufacturing 52.2; factory output shrank (thestreet headline). Williamson: "further marked cooling"; input cost inflation accelerated in December as lower oil/gas offset by other cost increases; competitive forces limited pass-through to selling prices; consistent with ~1.0% annualized GDP, Q4 1.9%. No new-orders or employment figures found. Final readings Jan 4 (mfg) / Jan 6 (services).

## Nvidia / policy
- PBS/AP (news file): NY AG investigating Nvidia (civil, early stage) re CEO conduct; CA AG subpoena last month.
- benzinga/bytewire: Lutnick testifies Thursday (Dec 17) before Senate Banking on Nvidia chips reaching China; four senators asked Commerce to suspend Nvidia China licenses.
- No Nscale financing close or Nvidia guarantee agreement report found.

## Micron
- Earnings Thursday Dec 17 after close (CNBC news file "ahead of Thursday earnings"); Sept 30 guidance FQ1 revenue $61.5bn +-1.5bn, GM ~86.25% (cryptobriefing/finviz). Consensus figures in search results inconsistent/undated; not used.


이전 거래일 2026-12-15 검색 요약 (원문 아님, research/us/evidence/f7c51cae36b2982a28669cdf67dd7361443989aaae82fac1192e7bc5f641f8ff)
Web search result summaries collected 2026-12-15 session (observed 2026-12-16 ~00:30-01:00 UTC). Originals NOT opened: WebFetch blocked by network policy (fool.com, qz.com, upi.com fail to resolve). Summaries are search-engine digests.

[market] fool.com "Stock Market Today, Dec. 15: Oracle's Gains Aren't Enough to Overcome Sticky Inflation Data"; staradvertiser.com "Dow drops 786 points as energy shares weigh despite Oracle rally"; qz.com "Dow falls 640 points as Nvidia stock hits a new low for the year"; upi.com "Dow plunges nearly 800 points, erasing gains for 2026"; newsbeep; stl.news 1:30 pm ET update; chartmill most active (NVIDIA, Oracle, Sandisk).
 - Dow -786.04 (-1.62%) to 47,713.51, S&P 500 -91.12 (-1.30%) to 6,893.46; Dow fifth straight decline, closed negative YTD for first time in 2026; all 11 S&P sectors lower; energy worst sector (-2.4% per Star-Advertiser) as oil settled near 4-month low.
 - Intraday: Dow -1% near 48,040 at 11:18 ET; 47,933.75 (-1.17%) at 13:22 ET; energy -1.7% then.
 - November PPI -0.1% m/m, core +0.4% vs 0.2% expected; January hike odds ~82.7-83% (one recap).
 - Oracle +9.9%, best S&P performer, biggest gain since Nov 23, after results and $42bn new OCI contracts with Google and Meta; OCI revenue +146%.
 - Nvidia ~-3.5% to new 2026 low; one report ties drop to pausing some AI chip shipments to China (Reuters); down 50.2% from early-October record close.
[nvidia] Yahoo Finance "Nvidia reportedly pauses AI chip shipments to China"; benzinga; stocktwits; coinpaper "Nvidia Stock Hits an 18-Month Low as Company Reportedly Halts AI Chip Shipments to China".
 - Reuters (two sources): Nvidia told Chinese buyers it is pausing shipments of four AI chip types still allowed under US rules (L20, RTX Pro 5000, RTX Pro 6000D, RTX Pro 5500); cancelled small December RTX Pro 5500 shipments; earlier Reuters: ByteDance/Alibaba/Tencent ordered >3 million RTX Pro 5500 cards, list price >$35bn. Nvidia gave no public explanation. Four Senate Banking members sought tighter restrictions; Commerce Secretary Lutnick to testify before Senate Banking on Dec 17. NVDA lowest intraday since May 2025.
 - CBS (news file): Strider Technologies report — PLA-linked bodies sought Nvidia equipment in 304 procurements Jun 2023-Sep 2026, 64 export-controlled.
[oracle] CNBC 2026-12-14 "Oracle beats on earnings and guidance as cloud revenue jumps 80%"; phemex; finexus "Oracle's Cloud Surge Propels Stock 9% Higher Amid Funding Clarity and Cash Flow Questions"; fool "Oracle Just Crushed Earnings. So Why Isn't the Stock Higher?"; Oracle 8-K ex99.1 (sec.gov).
 - Revenue $22.1bn vs ~$21.3bn est, adj EPS $2.04 vs $1.89; OCI revenue +146% to $10.0bn; total cloud +80% to $14.3bn; RPO $638bn (+$115bn y/y; sources differ on q/q vs $664bn); $42bn new OCI contracts with Google, Meta and others; FY27 capex still $90-95bn; FCF -$24.4bn.
[rates] Bloomberg 2026-12-15 "Short-Term Treasuries Advance as S&P 500 Slide Spurs Haven Bids": 2-5y yields down ~3bp while S&P fell as much as 0.8%; Treasuries had been under pressure earlier after mixed November PPI; 30y up ~1bp to 5.24% (summary); swaps priced ~22bp of hikes for January and ~40bp across January and March (bloomingbit summary). Bloomberg "Bond Traders Bet Big on December Rally Slashing 10-Year Yields" (headline only). NY Fed Williams: additional increases needed (summary, date not confirmed).
 - fxstreet 2026-12-16 "US Dollar Index gains as hot core inflation reinforces Fed rate hike bets": core PPI y/y 4.9% from revised 4.7%, m/m +0.4% vs 0.2%; FedWatch Jan 27 +25bp ~81.5-82% (various reports; timing varies).
[oil] Reuters via investing.com "Oil prices fall to four-month low as demand worries outweigh shipping threats"; fxstreet; thecircuitry: WTI Jan settled $76.08 (-1.9%), Brent Feb $83.17 (-1.9%), lowest since early August; drivers: expected 2027 inventory build/oversupply, growth/demand worries; Iran ordered forces to target US warships approaching — no attack reported; both benchmarks lost >7% the prior week.
[apple] kotakneo "Apple Stock Falls for Fifth Straight Session..."; marketbeat 2026-12-15; 247wallst 2026-12-15 "Apple Loses at the Supreme Court and Delays Siri Features": Supreme Court declined Apple's challenge to Masimo-patent import ban; Apple held back two Apple Watch AI features; ~-7.5% over five sessions from $354.05 (Dec 8); journalarta cites memory costs and Fed hike as weighing.
[tesla] CNBC (news file): EU member-state vote approving Tesla assisted-driving system; shares ~+4% early.
[memory] 24/7 Wall St 2026-12-14 "Micron Guides $61.5B at 3x Forward Earnings—SanDisk Faces a China NAND Flood"; yahoo "Memory stocks lost their mojo..."; tokenpost "Micron forward P/E below four times"; Micron reports Dec 17; Sandisk/Seagate/WDC -51.7%/-25.6%/-23.6% over three months; Bernstein Dec 7 said memory prices close to peak; YMTC reportedly plans four more Wuhan plants.
[ai infra] neoreports Daily AI Investment Brief 261215; investing.com BofA upgrades Marvell (Buy, $200 PT) and Coherent; Marvell-Lumentum all-stock deal (4.5 MRVL per LITE share, announced Nov 2); GE Vernova Citi upgrade Dec 14 (gas turbine backlog ~ $200bn). No Dec 15 specific Vertiv news found.
[retail sales preview] regardsofwallstreet "Stock Market Week Ahead (Dec 14-18)"; marketintellabs "Week Ahead: PPI, Retail Sales, Micron Test the Fed Path": Nov advance retail sales Wed Dec 16 08:30 ET, consensus flat m/m (Oct +0.2%), control group +0.6% (preview sites, not survey originals); industrial production same day; Micron and Nike Thursday (per one preview; Micron date also cited as Dec 17).
[insight] ING THINK 2026-12-15 "US PPI falls, but sticky core will do little to placate the hawks" (news file): core +0.4% vs 0.2%, October revised to 0%; electronic components +12.3% m/m; core PCE (Dec 23) on 0.2/0.3 boundary; expects January hike, hold in March absent energy rebound.


STEP 1 research ledger (source material):
{"alternative":"181,000은 실제로 낮은 해고를 반영한다. 11/28주에도 같은 181,000이었고 최근 3개월 청구는 181,000~202,000 범위에서 낮게 움직였다. 텍사스 급감은 직전 주(12/5주) 급증(+6,288, 노동부 원문 거주지 기준 표)의 되돌림일 수 있다. 그렇다면 12/19주 청구도 174,000~188,000 범위에 머물고 접속 제한 주의 반등이 나머지 주보다 크지 않다.","data_cutoff":"2026-12-18T06:26:00+00:00","deadline":"2026-12-24T15:00:00+00:00","difference":"시장은 낮은 청구치를 액면대로 읽었는지 모른다 — 1월 내재금리는 2bp만 올랐고 수입물가·유가·위험선호가 같은 날 겹쳐 청구치의 몫을 분리할 수 없다(기대 격차 미측정). 우리 견해는 청구치가 노동시장 강세를 과장했다는 쪽이며, 이 차이는 다음 주 청구 반등 여부로만 드러난다. 청구 반등이 확인돼도 1월 인상 기대가 내려간다는 보장은 없다 — 12/23 PCE·GDP가 같은 주에 나온다.","execution_status":"watch","expectation":{"description":"1월 회의 뒤 연방기금 선물 내재금리(macro_lens ff_post_m1)는 12/17 4.36%로 12/16 4.34%에서 2bp 올랐고, 6개월 내재금리는 4.67%(12/16 4.63%). 연준 정책금리 상단 4.25%. 보도된 CME FedWatch 1월 인상 확률은 12/14 무렵 80% 초반(코인페이퍼, 12/17 값은 미확보). 12/12주 청구 설문 예상은 190,000~195,000(출처마다 다름, 원문 미열람). 12/19주 청구의 설문 예상은 아직 없다. 시장 가격이 이번 청구치를 얼마나 반영했는지는 같은 날 수입물가(+0.8%, 예상 -0.2%·-0.4% 보도)·유가 상승·위험선호 회복과 분리할 수 없다.","horizon":"2027-01-27 FOMC","instrument":"1월 FOMC(2027-01-27) 뒤 연방기금 선물 내재금리","kind":"market_price","source_ids":["macro_lens","web_search"]},"hash":"ba3df709fdf494f502e67ed1d8a60868e8bcaefa5ab68efb0b69bd8a75c645ab","id":"us-2026-12-17-claims-cyber-distortion","input_hash":"8474c3a42a9bb57069235ffa58697d6c8985adc1d574272f01115095eba7791c","invalidation":"같은 속보치가 174,000 이하이면 견해가 약해지고 실제 노동시장 강세 대안이 지지된다. 그 사이는 판정 불가. 발표가 연기되거나 12/24·12/23 중 어느 날에도 나오지 않으면 판정 불가. 방향이 지지돼도 접속 제한 주의 증가율이 나머지 주보다 낮고 12/12주 값이 수정되지 않으면 메커니즘은 판정 불가로 둔다(연말 계절조정 왜곡과 구분 불가). 크리스마스 주 계절조정은 변동이 크고, 노동부 원문이 주 추정·노동부 추정 표시를 다시 붙이면 기록한다. 시장 반응(2년물·1월 내재금리)은 같은 주 12/23 PCE·GDP와 겹쳐 이 가설의 판정에 쓰지 않는다.","market":"us","mechanism":"주 실업보험 포털이 공격으로 닫히거나 접속이 제한되면 신청이 접수되지 않거나 추정치로 대체돼 속보 청구가 줄어든다. 시스템이 복구되면(코네티컷 12/22 재가동 예정, CNBC) 밀린 신청이 들어와 해당 주 청구가 계절 요인 이상으로 늘고, 12/12주 값도 상향 수정될 수 있다. 노동시장이 실제로 강하다면 접속 제한 주와 나머지 주의 청구가 함께 낮게 유지된다.","observation":"12/12주 계절조정 신규청구 181,000(전주 195,000, 전주 수정 +2,000), 4주 평균 187,000, 12/5주 계속청구 1,683,000(+30,000). 비계절조정 신규청구 208,581(-21.8%, 계절 요인 예상 -15.9%). 주별 비계절조정 속보: 텍사스 7,309(전주 15,707, -53.5%), 미주리 1,576(2,881), 접속 제한 7개 주 합계 18,374(28,295, -35.1%) vs 나머지 190,207(238,379, -20.2%); 7개 주는 전주 청구의 10.6%였으나 감소분의 17.1%를 차지. 노동부 원문은 CT·MD·NJ를 주 추정(*), KS·ME·MS를 노동부 추정(**)으로 표시. 같은 날 2년물 4.817%(+11.1bp), 10년물 4.995%(+10.6bp), 1월 회의 뒤 내재금리 4.36%(+2bp), 6개월 4.67%(+4bp). 2년물−6개월 내재금리 차이 14.7bp(12/16 7.6bp, 12/3~12/11 12.1~18.3bp). S&P 500 +3.19%, 브렌트 +2.82%. 최근 52주 계절조정 신규청구 주간 변화 절댓값 평균 7,135(중앙값 6,000). 11/28주(추수감사절 주)에도 181,000이었다.","our_view":"12/12주 181,000은 일부 주의 접수 차질로 눌린 값이다. 12/19주 계절조정 신규청구 속보치는 188,000 이상으로 되오르고, 접속 제한 주의 비계절조정 청구가 나머지 주보다 더 크게 반등한다. 12/17 2년물 상승은 주로 12/14~16 안전자산 수요가 풀린 결과(2년물−6개월 내재금리 차이가 12월 초 범위로 복귀)이고, 청구치가 시사한 노동시장 강세는 1월 인상 기대에 작은 몫만 보탰다.","previous_hash":"f733e834553ead9955cae530a0a4ced08309ef33fd9f62e6b79cc94c5eb03a6a","prospective":true,"question":"12/17 발표 12/12주 신규 실업수당 청구(계절조정 속보)는 181,000으로 예상(보도 190,000~195,000)을 밑돌았고, 같은 날 2년물은 4.817%(+11.1bp)로 올랐다. 그런데 12/10~11 최소 17개 주 실업보험 시스템이 사이버 공격을 받아 7개 주가 온라인 접속을 제한했고(CNBC·AP), 이번 발표에서 코네티컷·메릴랜드·뉴저지는 주 추정치, 캔자스·메인·미시시피는 노동부 추정치로 표시됐다. 접속 제한 7개 주(CT·KS·ME·MD·MS·MO·TX)의 비계절조정 청구는 전주 대비 -35.1%로 나머지 주(-20.2%)와 계절 요인 예상(-15.9%)보다 더 줄었다. 181,000은 노동시장 실제 강세인가, 접수 차질로 눌린 값이라 12/19주에 되오르는가?","recorded_at":"2026-12-18T06:26:19.847796+00:00","report_date":"2026-12-17","sources":[{"id":"market_data","observed_at":"2026-12-17T22:00:00+00:00","provenance":"data/market_data.json collect run 50166206383-1 report_date 2026-12-17, complete=true, commit 6dc17134 (indices/stocks Yahoo daily close; yields naver 16:00 ET cut; FX/commodities close_1600_et)","published_at":"2026-12-17T21:53:41+00:00","sha256":"0eb6cd4dcbaf1a15891176dcc081584dec0caeb5cae831cb83b6cca150132c3e","snapshot":"evidence/0eb6cd4dcbaf1a15891176dcc081584dec0caeb5cae831cb83b6cca150132c3e"},{"id":"macro_lens","observed_at":"2026-12-17T22:00:00+00:00","provenance":"data/macro_lens.json report_date 2026-12-17 (fed funds futures ff_* rows, spread_de_2y; observed_at date only)","published_at":"2026-12-17T21:53:41+00:00","sha256":"dcecb1c075b10d56ed21a881c591cf3977b8a36cf9599e5062d50c612002978d","snapshot":"evidence/dcecb1c075b10d56ed21a881c591cf3977b8a36cf9599e5062d50c612002978d"},{"id":"claims_release","observed_at":"2026-12-17T21:52:00+00:00","provenance":"DOL weekly claims news release https://www.dol.gov/ui/data.pdf (text copy data/releases/claims.txt, verified for report_date 2026-12-17)","published_at":"2026-12-17T13:30:00+00:00","sha256":"a311c952d681ae40924af1de107008bf6196428758a79e4a97f33baa247ec836","snapshot":"evidence/a311c952d681ae40924af1de107008bf6196428758a79e4a97f33baa247ec836"},{"id":"news","observed_at":"2026-12-17T21:59:00+00:00","provenance":"excerpts of data/news/2026-12-17.json (CNBC, Axios, Al Jazeera, Ars Technica; URLs per item)","published_at":"2026-12-17T21:45:45+00:00","sha256":"51120597abbaf8f30d5f0b7137457c00556959fcc6c32c9687161777598f4c72","snapshot":"evidence/51120597abbaf8f30d5f0b7137457c00556959fcc6c32c9687161777598f4c72"},{"id":"web_search","observed_at":"2026-12-18T06:20:00+00:00","provenance":"web search result summaries for 2026-12-17 session (Yahoo live blog, CNBC, Reuters via investing.com, business-standard/Bloomberg report, disruptionbanking, zerohedge/Newsquawk, babypips, coinpaper, AP via wjla, financecalendar, tradingeconomics, finobird, fxbrokertrust, stockanalysis, seekingalpha); originals not opened (fetch blocked)","published_at":"2026-12-17T22:00:00+00:00","sha256":"9a9bedb0d9bd5b8659b8f01b511028152b5b4af59da582e37be99ad9d5a04f73","snapshot":"evidence/9a9bedb0d9bd5b8659b8f01b511028152b5b4af59da582e37be99ad9d5a04f73"},{"id":"claims_script","observed_at":"2026-12-18T06:24:00+00:00","provenance":"arithmetic script; inputs data/history/macro_series.json ICSA rows and DOL release state table","published_at":"2026-12-18T06:24:00+00:00","sha256":"d2c048080d9eef010f53fb895e89602e5ead4ba9e3c7eb83d541ae24997885fa","snapshot":"evidence/d2c048080d9eef010f53fb895e89602e5ead4ba9e3c7eb83d541ae24997885fa"},{"id":"claims_out","observed_at":"2026-12-18T06:24:00+00:00","provenance":"output of claims_calc.py","published_at":"2026-12-18T06:24:00+00:00","sha256":"1d49bdd3729b863c363f4c3f7f6e33161df82ff75e41773ff6c0ebf3198d92b8","snapshot":"evidence/1d49bdd3729b863c363f4c3f7f6e33161df82ff75e41773ff6c0ebf3198d92b8"},{"id":"ffhist_out","observed_at":"2026-12-18T06:24:00+00:00","provenance":"output of ffhist.py (2Y 16:00 ET cut from history vs macro_lens ff_implied_6m from git history of data/macro_lens.json, 2026-12-03..2026-12-17)","published_at":"2026-12-18T06:24:00+00:00","sha256":"6374f98a25c39397a75420f205045da6bad2479531573f67495c4ad21493ceec","snapshot":"evidence/6374f98a25c39397a75420f205045da6bad2479531573f67495c4ad21493ceec"}],"stage":"insight","support":"노동부 12/19주 계절조정 신규청구 속보치가 188,000 이상이면 견해를 지지한다(181,000 + 최근 52주 주간 변화 절댓값 평균 7,135를 천 단위로 반올림한 7,000). 메커니즘 지지에는 같은 발표에서 접속 제한 7개 주(CT·KS·ME·MD·MS·MO·TX) 합계 비계절조정 속보 청구의 전주 대비 증가율이 나머지 주의 증가율보다 높거나, 12/12주 181,000이 상향 수정된다는 확인이 함께 필요하다.","test_start_at":"2026-12-23T13:30:00+00:00","title":"사이버 공격이 낮춘 실업수당 청구 — 12월 19일 주 청구가 되오르는가","type":"hypothesis"}
{"data_cutoff":"2026-12-18T06:26:00+00:00","direction":"undecidable","hash":"0eb9a6d2738b251ef5a3fdc025b668f50f5b5870e846b273e9b933f138ec3fd6","hypothesis_id":"us-2026-12-11-ai-buildout-vs-chips-split","id":"us-2026-12-17-review-ai-buildout-interim","input_hash":"87e455857bb52d86551353d70345033dacaa0e65b74075e7f2e821032137807f","market":"us","mechanism":"undecidable","performance":{"reason":"관찰 단계 가설로 포지션·실현 손익이 없다.","status":"unavailable"},"previous_hash":"ba3df709fdf494f502e67ed1d8a60868e8bcaefa5ab68efb0b69bd8a75c645ab","rationale":"중간 점검(결론일 12/18 종가 유지). 12/11 종가→12/17 종가 누적: 전력 2종 같은 비중 +14.015%(GE 버노바 +17.559%, 버티브 +10.471%), 광학·네트워킹 3종 +17.568%(마벨 +18.692%, 코히런트 +12.328%, 루멘텀 +21.685%), 차이 -3.553%p로 12/16(+2.619%p)에서 견해 쪽으로 돌아섰지만 지지 문턱 -6.55%p에는 못 미친다. 12/17 하루 전력 +5.025% vs 광학 +10.974%(차이 -5.949%p), S&P 500 +3.191%. 그러나 하루의 격차를 만든 재료는 가설의 경로(건설 자금 제약이 전력 설비에 먼저 걸림)가 아니라 칩 고유 재료다: 앤트로픽이 엔비디아 칩 구매를 위해 약 170억 달러 차입을 협상 중이고 엔비디아가 약 25% 잔존가치를 받친다는 블룸버그 보도(12/16, 검색 요약), 트럼프의 대중 칩 수출 확대 의향 보도, 반도체 ETF +8% 이상(검색 요약). 자금조달 개선 소식은 가설대로라면 전력 설비에 더 유리해야 하는데 칩이 더 올랐다. 엔스케일 자금조달 마감·엔비디아 보증 합의 보도는 여전히 없다. S&P 500 12/11 종가 대비 +1.846%로 5% 조건 밖. 12/17 장 마감 뒤 마이크론 실적(시간외 하락 보도)이 12/18 광학 쪽에 섞일 수 있다.","recorded_at":"2026-12-18T06:26:19.991576+00:00","report_date":"2026-12-17","sources":[{"id":"market_data","observed_at":"2026-12-17T22:00:00+00:00","provenance":"data/market_data.json collect run 50166206383-1 report_date 2026-12-17, complete=true, commit 6dc17134 (indices/stocks Yahoo daily close; yields naver 16:00 ET cut; FX/commodities close_1600_et)","published_at":"2026-12-17T21:53:41+00:00","sha256":"0eb6cd4dcbaf1a15891176dcc081584dec0caeb5cae831cb83b6cca150132c3e","snapshot":"evidence/0eb6cd4dcbaf1a15891176dcc081584dec0caeb5cae831cb83b6cca150132c3e"},{"id":"history","observed_at":"2026-12-17T22:00:00+00:00","provenance":"data/history/market.jsonl daily rows through 2026-12-17 (commit 6dc17134)","published_at":"2026-12-17T21:53:41+00:00","sha256":"2d63158819ee81bbc9e61cfbd4d202586c88e071628241ff260888a5a89f2fcb","snapshot":"evidence/2d63158819ee81bbc9e61cfbd4d202586c88e071628241ff260888a5a89f2fcb"},{"id":"web_search","observed_at":"2026-12-18T06:20:00+00:00","provenance":"web search result summaries for 2026-12-17 session (Yahoo live blog, CNBC, Reuters via investing.com, business-standard/Bloomberg report, disruptionbanking, zerohedge/Newsquawk, babypips, coinpaper, AP via wjla, financecalendar, tradingeconomics, finobird, fxbrokertrust, stockanalysis, seekingalpha); originals not opened (fetch blocked)","published_at":"2026-12-17T22:00:00+00:00","sha256":"9a9bedb0d9bd5b8659b8f01b511028152b5b4af59da582e37be99ad9d5a04f73","snapshot":"evidence/9a9bedb0d9bd5b8659b8f01b511028152b5b4af59da582e37be99ad9d5a04f73"},{"id":"telegram","observed_at":"2026-12-17T21:59:00+00:00","provenance":"excerpts of data/telegram/2026-12-17.json (public t.me posts, URLs per item)","published_at":"2026-12-17T21:30:00+00:00","sha256":"d900dd88d5a82a22bbb41c10092347cfcf63df0bb1ad8f625c9cc40b44c2c9dd","snapshot":"evidence/d900dd88d5a82a22bbb41c10092347cfcf63df0bb1ad8f625c9cc40b44c2c9dd"},{"id":"calc_script","observed_at":"2026-12-18T06:24:00+00:00","provenance":"arithmetic script; input data/history/market.jsonl incl. 2026-12-17 row","published_at":"2026-12-18T06:24:00+00:00","sha256":"74fdd4e2a9a7385209f57a9389b93f2e9ba8d060a9b2d188b2938f4583610603","snapshot":"evidence/74fdd4e2a9a7385209f57a9389b93f2e9ba8d060a9b2d188b2938f4583610603"},{"id":"calc_out","observed_at":"2026-12-18T06:24:00+00:00","provenance":"output of calc.py","published_at":"2026-12-18T06:24:00+00:00","sha256":"3c368acc52a4c9f2ae826e2a8b01cff364c0d8685f8237335f33f41876a4f5fd","snapshot":"evidence/3c368acc52a4c9f2ae826e2a8b01cff364c0d8685f8237335f33f41876a4f5fd"}],"status":"open","type":"review"}
{"data_cutoff":"2026-12-18T06:26:00+00:00","direction":"undecidable","hash":"bd07ceb49e933720da957fd5b0023afa3dac0b274d519c5ef69baee1a69e201c","hypothesis_id":"us-2026-12-14-nvidia-guarantor-financing-risk","id":"us-2026-12-17-review-nvidia-guarantor-interim","input_hash":"87c18cbcd04a6c9c5f7653cc820e3aa742cf595892dc4ee7cb0c0ae091abe14c","market":"us","mechanism":"undecidable","performance":{"reason":"관찰 단계 가설로 포지션·실현 손익이 없다.","status":"unavailable"},"previous_hash":"0eb9a6d2738b251ef5a3fdc025b668f50f5b5870e846b273e9b933f138ec3fd6","rationale":"중간 점검(결론일 12/18 종가 유지). 12/14 종가 123.62→12/17 종가 137.77달러: 엔비디아 +11.446%, S&P 500 +3.036%(6,984.58→7,196.60), 차이 +8.411%p로 약화 문턱 +4.78%p를 넘었다 — 12/18 종가에도 유지되면 방향은 약화로 끝난다. 12/17 하루 엔비디아 +11.754% vs S&P 500 +3.191%. 공급망 8종 같은 비중 12/14→12/17 +17.269%로 엔비디아보다 높아 집중 조건 자체는 충족 중이지만 방향이 반대다. 12/17 엔비디아 재료는 가설이 말하는 보증 경로 그 자체다: 앤트로픽 약 170억 달러 차입 협상에서 엔비디아가 칩 미래가치의 약 25%를 받친다는 보도(블룸버그 12/16, 엔비디아 5,000억 달러 금융 플랫폼의 첫 거래, 미체결). 시장은 이 보증을 부담이 아니라 수요 확보로 읽었다. 함께 겹친 재료: 루트닉 상무장관 상원 청문회(Axios), 황 CEO의 2028년 전 사임 가능성 예측시장 55%→41% 보도(텔레그램 단일 출처, 미확인), 대중 칩 수출 확대 보도. 기술 섹터(XLK) 12/14→12/17 +8.023%. S&P 500 누적 +3.036%로 5% 조건 밖. 12/18 분기 만기와 마이크론 시간외 하락이 남았다.","recorded_at":"2026-12-18T06:26:20.139467+00:00","report_date":"2026-12-17","sources":[{"id":"market_data","observed_at":"2026-12-17T22:00:00+00:00","provenance":"data/market_data.json collect run 50166206383-1 report_date 2026-12-17, complete=true, commit 6dc17134 (indices/stocks Yahoo daily close; yields naver 16:00 ET cut; FX/commodities close_1600_et)","published_at":"2026-12-17T21:53:41+00:00","sha256":"0eb6cd4dcbaf1a15891176dcc081584dec0caeb5cae831cb83b6cca150132c3e","snapshot":"evidence/0eb6cd4dcbaf1a15891176dcc081584dec0caeb5cae831cb83b6cca150132c3e"},{"id":"history","observed_at":"2026-12-17T22:00:00+00:00","provenance":"data/history/market.jsonl daily rows through 2026-12-17 (commit 6dc17134)","published_at":"2026-12-17T21:53:41+00:00","sha256":"2d63158819ee81bbc9e61cfbd4d202586c88e071628241ff260888a5a89f2fcb","snapshot":"evidence/2d63158819ee81bbc9e61cfbd4d202586c88e071628241ff260888a5a89f2fcb"},{"id":"movers","observed_at":"2026-12-17T22:00:00+00:00","provenance":"data/movers.json report_date 2026-12-17 (S&P 500 top-60 dollar volume, Yahoo)","published_at":"2026-12-17T21:53:37+00:00","sha256":"467f68a2577bcb4cc6f83052b55ebe3fd16f4ad51e308de928a7efb12d9a2fd9","snapshot":"evidence/467f68a2577bcb4cc6f83052b55ebe3fd16f4ad51e308de928a7efb12d9a2fd9"},{"id":"web_search","observed_at":"2026-12-18T06:20:00+00:00","provenance":"web search result summaries for 2026-12-17 session (Yahoo live blog, CNBC, Reuters via investing.com, business-standard/Bloomberg report, disruptionbanking, zerohedge/Newsquawk, babypips, coinpaper, AP via wjla, financecalendar, tradingeconomics, finobird, fxbrokertrust, stockanalysis, seekingalpha); originals not opened (fetch blocked)","published_at":"2026-12-17T22:00:00+00:00","sha256":"9a9bedb0d9bd5b8659b8f01b511028152b5b4af59da582e37be99ad9d5a04f73","snapshot":"evidence/9a9bedb0d9bd5b8659b8f01b511028152b5b4af59da582e37be99ad9d5a04f73"},{"id":"telegram","observed_at":"2026-12-17T21:59:00+00:00","provenance":"excerpts of data/telegram/2026-12-17.json (public t.me posts, URLs per item)","published_at":"2026-12-17T21:30:00+00:00","sha256":"d900dd88d5a82a22bbb41c10092347cfcf63df0bb1ad8f625c9cc40b44c2c9dd","snapshot":"evidence/d900dd88d5a82a22bbb41c10092347cfcf63df0bb1ad8f625c9cc40b44c2c9dd"},{"id":"news","observed_at":"2026-12-17T21:59:00+00:00","provenance":"excerpts of data/news/2026-12-17.json (CNBC, Axios, Al Jazeera, Ars Technica; URLs per item)","published_at":"2026-12-17T21:45:45+00:00","sha256":"51120597abbaf8f30d5f0b7137457c00556959fcc6c32c9687161777598f4c72","snapshot":"evidence/51120597abbaf8f30d5f0b7137457c00556959fcc6c32c9687161777598f4c72"},{"id":"calc_script","observed_at":"2026-12-18T06:24:00+00:00","provenance":"arithmetic script; input data/history/market.jsonl incl. 2026-12-17 row","published_at":"2026-12-18T06:24:00+00:00","sha256":"74fdd4e2a9a7385209f57a9389b93f2e9ba8d060a9b2d188b2938f4583610603","snapshot":"evidence/74fdd4e2a9a7385209f57a9389b93f2e9ba8d060a9b2d188b2938f4583610603"},{"id":"calc_out","observed_at":"2026-12-18T06:24:00+00:00","provenance":"output of calc.py","published_at":"2026-12-18T06:24:00+00:00","sha256":"3c368acc52a4c9f2ae826e2a8b01cff364c0d8685f8237335f33f41876a4f5fd","snapshot":"evidence/3c368acc52a4c9f2ae826e2a8b01cff364c0d8685f8237335f33f41876a4f5fd"}],"status":"open","type":"review"}
{"data_cutoff":"2026-12-18T06:26:00+00:00","direction":"undecidable","hash":"e8b34909596111827bfa14c8c24c1ebf7d7fa3de30c2d84b877d4112b1af094b","hypothesis_id":"us-2026-12-15-micron-print-vs-memory-peak","id":"us-2026-12-17-review-micron-print-pre","input_hash":"970ca9f01886b11df03612e01976a881f9788270595bccf061a7894e1732b97a","market":"us","mechanism":"undecidable","performance":{"reason":"관찰 단계 가설로 포지션·실현 손익이 없다.","status":"unavailable"},"previous_hash":"bd07ceb49e933720da957fd5b0023afa3dac0b274d519c5ef69baee1a69e201c","rationale":"시험 창 직전 기록(시험은 12/17 종가 859.81달러 → 12/18 종가, 기준 ±3.95%p, 결론일 12/18 유지). 실적은 예정대로 12/17 장 마감 뒤 발표됐다(CNBC 21:29Z). 12/17 정규장 마이크론 +7.236%(S&P 500 +3.191%)로 시험 기점이 더 높아졌다. 발표(검색·CNBC 요약, 원문 미열람): 매출 636.1억 달러(9/30 회사 가이던스 615억±15억 상단 초과, 예상 약 621억), 조정 EPS 39.93달러(예상 약 38.3~38.4), 다음 분기 매출 가이던스 680억±15억 달러(LSEG 예상 676.4억 소폭 상회, 일부 700억 달러 이상 기대에는 못 미침 보도), EPS 가이던스 약 43.15달러. 가이던스가 직전 분기 실적(636.1억)보다 높아 메커니즘의 첫 조건은 발표문 기준 충족 쪽이다. 회사는 2027~2028년에도 수급이 빠듯하다고 밝혔다(CNBC). 반대 재료: 총이익률 전 분기 대비 정체(단일 출처), 1/1 계약가 재설정 뒤에도 HBM 수익성이 범용 DRAM보다 낮다는 경영진 언급(단일 출처), 중국 빅테크의 장기계약 물량·가격 재협상 요구 보도(텔레그램, 검색으로 미확인). 시간외 -4.3%(16:15 ET, StockAnalysis)~-8.16%(789.63달러) 보도 — 시간외 값은 시험에 쓰지 않는다. 가설이 지지되려면 12/18 정규장에서 시간외 하락을 되돌려 지수를 3.95%p 이상 앞서야 한다.","recorded_at":"2026-12-18T06:26:20.276794+00:00","report_date":"2026-12-17","sources":[{"id":"market_data","observed_at":"2026-12-17T22:00:00+00:00","provenance":"data/market_data.json collect run 50166206383-1 report_date 2026-12-17, complete=true, commit 6dc17134 (indices/stocks Yahoo daily close; yields naver 16:00 ET cut; FX/commodities close_1600_et)","published_at":"2026-12-17T21:53:41+00:00","sha256":"0eb6cd4dcbaf1a15891176dcc081584dec0caeb5cae831cb83b6cca150132c3e","snapshot":"evidence/0eb6cd4dcbaf1a15891176dcc081584dec0caeb5cae831cb83b6cca150132c3e"},{"id":"history","observed_at":"2026-12-17T22:00:00+00:00","provenance":"data/history/market.jsonl daily rows through 2026-12-17 (commit 6dc17134)","published_at":"2026-12-17T21:53:41+00:00","sha256":"2d63158819ee81bbc9e61cfbd4d202586c88e071628241ff260888a5a89f2fcb","snapshot":"evidence/2d63158819ee81bbc9e61cfbd4d202586c88e071628241ff260888a5a89f2fcb"},{"id":"movers","observed_at":"2026-12-17T22:00:00+00:00","provenance":"data/movers.json report_date 2026-12-17 (S&P 500 top-60 dollar volume, Yahoo)","published_at":"2026-12-17T21:53:37+00:00","sha256":"467f68a2577bcb4cc6f83052b55ebe3fd16f4ad51e308de928a7efb12d9a2fd9","snapshot":"evidence/467f68a2577bcb4cc6f83052b55ebe3fd16f4ad51e308de928a7efb12d9a2fd9"},{"id":"web_search","observed_at":"2026-12-18T06:20:00+00:00","provenance":"web search result summaries for 2026-12-17 session (Yahoo live blog, CNBC, Reuters via investing.com, business-standard/Bloomberg report, disruptionbanking, zerohedge/Newsquawk, babypips, coinpaper, AP via wjla, financecalendar, tradingeconomics, finobird, fxbrokertrust, stockanalysis, seekingalpha); originals not opened (fetch blocked)","published_at":"2026-12-17T22:00:00+00:00","sha256":"9a9bedb0d9bd5b8659b8f01b511028152b5b4af59da582e37be99ad9d5a04f73","snapshot":"evidence/9a9bedb0d9bd5b8659b8f01b511028152b5b4af59da582e37be99ad9d5a04f73"},{"id":"telegram","observed_at":"2026-12-17T21:59:00+00:00","provenance":"excerpts of data/telegram/2026-12-17.json (public t.me posts, URLs per item)","published_at":"2026-12-17T21:30:00+00:00","sha256":"d900dd88d5a82a22bbb41c10092347cfcf63df0bb1ad8f625c9cc40b44c2c9dd","snapshot":"evidence/d900dd88d5a82a22bbb41c10092347cfcf63df0bb1ad8f625c9cc40b44c2c9dd"},{"id":"news","observed_at":"2026-12-17T21:59:00+00:00","provenance":"excerpts of data/news/2026-12-17.json (CNBC, Axios, Al Jazeera, Ars Technica; URLs per item)","published_at":"2026-12-17T21:45:45+00:00","sha256":"51120597abbaf8f30d5f0b7137457c00556959fcc6c32c9687161777598f4c72","snapshot":"evidence/51120597abbaf8f30d5f0b7137457c00556959fcc6c32c9687161777598f4c72"}],"status":"open","type":"review"}
{"data_cutoff":"2026-12-18T06:26:00+00:00","direction":"undecidable","hash":"965dde5375b141c7f15fbd24c702ba5090333d09362f9a7184fa8bd6956a88fb","hypothesis_id":"us-2026-12-16-euro-growth-energy-vs-rate-gap","id":"us-2026-12-17-review-euro-interim","input_hash":"1c7fd6e10b2676d07ecd67d6863771f881ea0a426a0bf9648f4ec8ce3f57dae8","market":"us","mechanism":"undecidable","performance":{"reason":"관찰 단계 가설로 포지션·실현 손익이 없다.","status":"unavailable"},"previous_hash":"e8b34909596111827bfa14c8c24c1ebf7d7fa3de30c2d84b877d4112b1af094b","rationale":"중간 점검(결론일 12/18 16:00 ET 컷 유지). 전제 충족: ECB가 12/17 예금금리를 2.50%→2.75%로 올렸다(CNBC). 같은 날 영란은행은 시장 예상(인상 80% 이상 반영)과 달리 4% 동결(5대 4). 12/17 16:00 ET 컷 유로/달러 1.0731(+0.569%, 12/16 컷 1.0670 대비)로 약화 문턱 1.0711을 이미 넘었다 — 12/18 컷이 1.0711 이상이면 방향은 약화로 끝난다. 메커니즘 조건은 오늘 기준 견해 쪽: 미국-독일 2년물 금리차 173.6bp(12/16 173.6bp, 벌어지지 않음), 브렌트 87.42달러(12/16 85.02 이상, 이란의 하루 최다 유조선 공격 보도·Al Jazeera/로이터). 즉 금리차가 그대로이고 유가가 더 올랐는데도 유로가 올랐다 — 성장·에너지 교역조건 경로가 유로를 누른다는 설명과 반대 방향이다. 같은 날 달러지수 -0.515%, 원/달러 -1.123%, 엔/달러 -0.408%로 달러 전반 약세라 유로 고유 요인보다 달러 쪽 되돌림(위험선호 회복) 대안과 맞는다. 다만 유로/달러는 하루 관측이며 결론은 12/18 컷.","recorded_at":"2026-12-18T06:26:20.415790+00:00","report_date":"2026-12-17","sources":[{"id":"market_data","observed_at":"2026-12-17T22:00:00+00:00","provenance":"data/market_data.json collect run 50166206383-1 report_date 2026-12-17, complete=true, commit 6dc17134 (indices/stocks Yahoo daily close; yields naver 16:00 ET cut; FX/commodities close_1600_et)","published_at":"2026-12-17T21:53:41+00:00","sha256":"0eb6cd4dcbaf1a15891176dcc081584dec0caeb5cae831cb83b6cca150132c3e","snapshot":"evidence/0eb6cd4dcbaf1a15891176dcc081584dec0caeb5cae831cb83b6cca150132c3e"},{"id":"history","observed_at":"2026-12-17T22:00:00+00:00","provenance":"data/history/market.jsonl daily rows through 2026-12-17 (commit 6dc17134)","published_at":"2026-12-17T21:53:41+00:00","sha256":"2d63158819ee81bbc9e61cfbd4d202586c88e071628241ff260888a5a89f2fcb","snapshot":"evidence/2d63158819ee81bbc9e61cfbd4d202586c88e071628241ff260888a5a89f2fcb"},{"id":"macro_lens","observed_at":"2026-12-17T22:00:00+00:00","provenance":"data/macro_lens.json report_date 2026-12-17 (fed funds futures ff_* rows, spread_de_2y; observed_at date only)","published_at":"2026-12-17T21:53:41+00:00","sha256":"dcecb1c075b10d56ed21a881c591cf3977b8a36cf9599e5062d50c612002978d","snapshot":"evidence/dcecb1c075b10d56ed21a881c591cf3977b8a36cf9599e5062d50c612002978d"},{"id":"news","observed_at":"2026-12-17T21:59:00+00:00","provenance":"excerpts of data/news/2026-12-17.json (CNBC, Axios, Al Jazeera, Ars Technica; URLs per item)","published_at":"2026-12-17T21:45:45+00:00","sha256":"51120597abbaf8f30d5f0b7137457c00556959fcc6c32c9687161777598f4c72","snapshot":"evidence/51120597abbaf8f30d5f0b7137457c00556959fcc6c32c9687161777598f4c72"},{"id":"telegram","observed_at":"2026-12-17T21:59:00+00:00","provenance":"excerpts of data/telegram/2026-12-17.json (public t.me posts, URLs per item)","published_at":"2026-12-17T21:30:00+00:00","sha256":"d900dd88d5a82a22bbb41c10092347cfcf63df0bb1ad8f625c9cc40b44c2c9dd","snapshot":"evidence/d900dd88d5a82a22bbb41c10092347cfcf63df0bb1ad8f625c9cc40b44c2c9dd"},{"id":"calc_script","observed_at":"2026-12-18T06:24:00+00:00","provenance":"arithmetic script; input data/history/market.jsonl incl. 2026-12-17 row","published_at":"2026-12-18T06:24:00+00:00","sha256":"74fdd4e2a9a7385209f57a9389b93f2e9ba8d060a9b2d188b2938f4583610603","snapshot":"evidence/74fdd4e2a9a7385209f57a9389b93f2e9ba8d060a9b2d188b2938f4583610603"},{"id":"calc_out","observed_at":"2026-12-18T06:24:00+00:00","provenance":"output of calc.py","published_at":"2026-12-18T06:24:00+00:00","sha256":"3c368acc52a4c9f2ae826e2a8b01cff364c0d8685f8237335f33f41876a4f5fd","snapshot":"evidence/3c368acc52a4c9f2ae826e2a8b01cff364c0d8685f8237335f33f41876a4f5fd"}],"status":"open","type":"review"}
{"candidate_ids":["us-2026-12-17-claims-cyber-distortion"],"central_questions":["12/17 2년물이 4.817%(+11.1bp)로 12/10 수준(4.769%)을 넘어섰지만 1월 회의 뒤 내재금리는 4.36%로 2bp만 올랐다. 2년물−6개월 내재금리 차이는 12/14~16 안전자산 수요 구간의 7bp 안팎에서 14.7bp로 12월 초 범위에 돌아왔다. 같은 날 신규 실업수당 청구 181,000(예상 190,000~195,000 보도)은 사이버 공격으로 접수가 막힌 주에서 유독 크게 줄었다. 정책 기대는 지표로 움직였는가, 위험선호 회복과 유가로 움직였는가 — 12/24 청구 반등과 12/23 PCE·GDP가 1월 인상 기대(4.36%)를 바꾸는가","앤트로픽의 약 170억 달러 엔비디아 칩 차입 협상(엔비디아가 약 25% 잔존가치 보증)과 대중 칩 수출 확대 보도에 엔비디아 +11.75%, 반도체 ETF +8% 이상으로 S&P 500 +3.19%·나스닥 +4.14%였고, 장 마감 뒤 마이크론은 예상을 넘는 실적·가이던스에도 시간외 4~8% 하락했다. 벤더 금융·보증이 AI 칩 수요의 확인으로 읽히는 구간에서, 메모리 가격 고점 우려는 실적이 아니라 다음 분기 마진·HBM 수익성으로 옮겨 갔는가 — 12/18 정규장 마이크론과 엔비디아의 상대 성과"],"data_cutoff":"2026-12-18T06:26:00+00:00","hash":"33a0ec895c50afda5ee89995c61b8e79dd6f2d3623f8346c2f0822b85abf4371","id":"us-2026-12-17-daily-cycle","input_hash":"b5339b00bf302731d87201507d1e2ab23ea36841bba37ea583472f1365058a14","market":"us","no_candidate_reason":"","previous_hash":"965dde5375b141c7f15fbd24c702ba5090333d09362f9a7184fa8bd6956a88fb","recorded_at":"2026-12-18T06:26:20.553410+00:00","report_date":"2026-12-17","reviewed_ids":["us-2026-12-17-review-ai-buildout-interim","us-2026-12-17-review-nvidia-guarantor-interim","us-2026-12-17-review-micron-print-pre","us-2026-12-17-review-euro-interim"],"sources":[{"id":"market_data","observed_at":"2026-12-17T22:00:00+00:00","provenance":"data/market_data.json collect run 50166206383-1 report_date 2026-12-17, complete=true, commit 6dc17134 (indices/stocks Yahoo daily close; yields naver 16:00 ET cut; FX/commodities close_1600_et)","published_at":"2026-12-17T21:53:41+00:00","sha256":"0eb6cd4dcbaf1a15891176dcc081584dec0caeb5cae831cb83b6cca150132c3e","snapshot":"evidence/0eb6cd4dcbaf1a15891176dcc081584dec0caeb5cae831cb83b6cca150132c3e"},{"id":"macro_lens","observed_at":"2026-12-17T22:00:00+00:00","provenance":"data/macro_lens.json report_date 2026-12-17 (fed funds futures ff_* rows, spread_de_2y; observed_at date only)","published_at":"2026-12-17T21:53:41+00:00","sha256":"dcecb1c075b10d56ed21a881c591cf3977b8a36cf9599e5062d50c612002978d","snapshot":"evidence/dcecb1c075b10d56ed21a881c591cf3977b8a36cf9599e5062d50c612002978d"},{"id":"web_search","observed_at":"2026-12-18T06:20:00+00:00","provenance":"web search result summaries for 2026-12-17 session (Yahoo live blog, CNBC, Reuters via investing.com, business-standard/Bloomberg report, disruptionbanking, zerohedge/Newsquawk, babypips, coinpaper, AP via wjla, financecalendar, tradingeconomics, finobird, fxbrokertrust, stockanalysis, seekingalpha); originals not opened (fetch blocked)","published_at":"2026-12-17T22:00:00+00:00","sha256":"9a9bedb0d9bd5b8659b8f01b511028152b5b4af59da582e37be99ad9d5a04f73","snapshot":"evidence/9a9bedb0d9bd5b8659b8f01b511028152b5b4af59da582e37be99ad9d5a04f73"},{"id":"claims_release","observed_at":"2026-12-17T21:52:00+00:00","provenance":"DOL weekly claims news release https://www.dol.gov/ui/data.pdf (text copy data/releases/claims.txt, verified for report_date 2026-12-17)","published_at":"2026-12-17T13:30:00+00:00","sha256":"a311c952d681ae40924af1de107008bf6196428758a79e4a97f33baa247ec836","snapshot":"evidence/a311c952d681ae40924af1de107008bf6196428758a79e4a97f33baa247ec836"}],"type":"cycle","unresolved":[]}

Codex proposed macro book (review target):
{
  "report_date": "2026-12-17",
  "horizon": "3-6개월",
  "regime": {
    "growth": 0,
    "inflation": 1,
    "since": "2026-11-10",
    "thesis": "성장 점수는 +0.052로 보합이다. 실업수당 청구 추세는 개선됐으나 일부 주의 온라인 접속 제한이 청구 건수에 미친 영향은 불분명하고 주택착공과 허가는 함께 감소했다. 가용 지표 기준 물가 점수는 +0.60으로 재가속을 가리켜 비용압박 국면을 유지한다."
  },
  "policy_path": {
    "stance": "향후 6개월 동결을 기본 전망으로 유지하되 확신은 낮다.",
    "timing": "12월 9일 25bp 인상으로 4.00~4.25%. 2027년 1월 27일과 3월 17일을 포함해 6월까지 동결이 기본 전망이다. 12월 연준 전망 중간값 4.6%는 2027년 말 기준이며 인상 시점을 특정하지 않는다.",
    "prob_status": "unverified",
    "prob_note": "12월 17일의 1월 27일 인상 확률은 CME FedWatch에서 직접 확인하지 못했다. 12월 16일 자료에서 Finimize가 인용한 FedWatch 수치는 80.4%, FXStreet 보도는 81.5%였다. 집계 시각이 같은지 알 수 없어 비교에 주의한다.",
    "thesis": "12월 10일 근원 CPI 전월비 둔화로 동결 전망으로 바꿨다. 11월 수입물가 상승과 주간 청구 감소는 인상 쪽 근거지만 일부 주의 추정치가 섞인 신규 청구에 온라인 접속 제한이 얼마나 영향을 미쳤는지는 불분명하다. 한 주 앞선 계속 청구는 전주보다 늘었다. 가용 지표 기준 물가 압력이 높아도 비농업 일자리 증가세와 서비스업 확장세 둔화, 주택 허가 감소가 상반기 지출과 기업의 비용 전가를 제약할 것으로 본다. 12월 23일 실질 소비와 근원 PCE가 함께 강하면 동결 근거가 약해진다.",
    "falsifier": "12월 10일에 정한 전망 변경 기준을 유지한다. 12월 근원 CPI 전월비가 0.3% 이상이면 6개월 전망을 25bp 인상으로, 0.4% 이상이면 50bp 인상으로 바꾼다.",
    "outlook": {
      "horizon": "6개월",
      "direction": "동결",
      "change_bp": 0,
      "basis": "가용 지표 기준 근원 PCE 3개월 연율 3.63%가 목표 2%를 웃돌고 실업률 4.0%는 연준 장기 전망 4.2%보다 낮으며 실질 정책금리 0.83%도 중립 추정치 1.40%보다 낮지만, 비농업 일자리 증가세 둔화와 주택투자 위축, 저신용 기업의 차환 부담이 수요와 가격 전가를 제약할 것으로 봐 향후 6개월 동결을 예상한다.",
      "vs_market_bp": -55
    }
  },
  "transmission": {
    "equities": {
      "direction": 0,
      "since": "2026-08-17",
      "channel": "소매판매 통제그룹은 견조하지만 주택 공급과 산업생산이 줄어 경기민감 기업의 매출 회복이 고르지 않다.",
      "confirm": "ISM 제조업 확장세 강화와 산업생산 반등 또는 10년물 4.5% 하회"
    },
    "bonds": {
      "direction": 1,
      "since": "2026-12-10",
      "channel": "가용 지표 기준 물가 재가속으로 확신은 낮지만 상반기 동결 시 6월물과 현행 목표 범위 중간값 간 54.5bp 격차가 줄며 중단기 국채 가격이 오를 여지가 있다.",
      "confirm": "12월 근원 CPI가 전월비 0.3% 이상이면 재검토하고 30년물이 5.4%를 넘어 5거래일 머물면 장기채 전망을 낮춘다."
    },
    "fx": {
      "direction": 0,
      "since": "2026-11-10",
      "channel": "미국과 독일·일본의 2년물 금리차가 한 주간 확대됐다. 미국의 인상 기대가 약해지면 달러의 금리 매력도 줄 수 있다.",
      "confirm": "DXY 20일 -3% 이상 하락 또는 FedWatch 인하 확률 재등장 시 비우호, 1월 회의 50bp 인상 가능성이 선물에 나타나면 우호"
    },
    "energy": {
      "direction": 0,
      "since": "2026-08-17",
      "channel": "해상 운송 차질 위험이 커졌고 WTI 근월물 프리미엄은 한 주 전보다 커졌지만 한 달 전보다 작다.",
      "confirm": "호르무즈 통항 차질 지속과 근월물 프리미엄 추가 확대 또는 운송 정상화"
    },
    "metals": {
      "direction": 0,
      "since": "2026-11-10",
      "channel": "실질금리가 하락하면 금 보유의 기회비용이 줄지만 물가에 대응한 연준의 추가 인상은 부담이다.",
      "confirm": "10Y 실질금리(TIPS) 추가 하락 또는 금 20일 수익률 +15% 상회"
    },
    "memory": {
      "direction": 1,
      "since": "2026-08-17",
      "channel": "마이크론의 다음 분기 매출 전망이 9~11월 실적을 웃돌고 공급 제약이 이어질 전망이다. 매출총이익률 개선 여부는 불확실하다.",
      "confirm": "메모리 계약가격 상승세 둔화나 마이크론 매출총이익률 하락 시 재검토"
    },
    "ai_infra": {
      "direction": 0,
      "since": "2026-08-17",
      "channel": "반도체 구매 금융은 주문을 뒷받침할 수 있지만 건설 자금 확보와 전력설비 발주 시점은 별개다.",
      "confirm": "30년물 5.4% 상회 또는 대형 클라우드 사업자의 4분기 설비투자 전망과 공사 재개 여부"
    }
  },
  "last_seen": {
    "JOLTS Job Openings": [
      "2026-10-01",
      7739.0
    ],
    "Initial Jobless Claims": [
      "2026-12-12",
      181000.0
    ],
    "Initial Claims 4-wk MA": [
      "2026-12-12",
      187000.0
    ],
    "Continuing Jobless Claims": [
      "2026-12-05",
      1683000.0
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
      "2026-10-01",
      0.24
    ],
    "New Home Sales": [
      "2026-10-01",
      701.0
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
      "2026-10-01",
      48.0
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
      "2026-10-01",
      3.84
    ],
    "Core PCE YoY": [
      "2026-10-01",
      3.26
    ],
    "Michigan 1-Yr Inflation Exp": [
      "2026-10-01",
      4.7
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
    "Consumption": "보합",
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
