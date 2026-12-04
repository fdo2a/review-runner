# research_notes — US 2026-12-04 (금) · 11월 고용보고서 발표일

- 수집·검증 담당 작성. 웹 조사 관측 시각: 2026-12-04 21:58Z~22:20Z (17:00~17:20 ET). 검색 엔진(WebSearch) 결과 요약에만 기댄다 — 이 세션에서는 cnbc.com·finance.yahoo.com·foxbusiness.com 의 WebFetch 가 모두 DNS 차단(ENOTFOUND)이라 **기사 본문을 직접 열지 못했다.** 아래 웹 출처 수치는 검색 결과가 그 기사에서 옮긴 값이고, 일부는 2차 매체(재전재)다. 작성 시 「~로 보도됐다」로 쓴다.
- 정본 시세: `market_data.json`(report_date 2026-12-04, complete=true, missing=[], collection_run 47432596812-1, generated 2026-12-05 06:54 KST, 커밋 50389327). 국채는 16:00 ET 컷(naver, stamp 15:59 ET, basis cut_1600_et), FX·원자재는 16:00 ET 컷. 주식 종가는 Yahoo 일봉.
- 장중: `intraday.json`(30분봉, ET). 선물 갭·참여도·종가 위치는 `market_data.session`.
- 웹에서 다시 찾지 않은 값: 지표 Actual/Previous(econ_indicators.json·FRED), §9 자산 방향 값(macro_lens.json), 고용보고서 원문(releases/employment.txt, BLS, 검증 ok).
- 연준 tier-1 이벤트: `fed/events.json` events=[] (empty: confirmed_none) → ⑨절 없음.
- 수익률 커브 차트: `yield_curve.png` 는 Actions 가 만든 파일 그대로(재생성 안 함). 1주 전 기준 2026-11-27(채권시장 조기 폐장일, 14:00 ET 무렵 값 — yields_caption).

---

## ① 시황 동인 (장중 스윙 포함)

**결론.** 이날 하락은 지수 전체가 아니라 AI 하드웨어·AI 수요 연관주에 집중됐다. 엔비디아 10-Q 제출 지연 보도와 OpenAI 매출 부진 보도(WSJ)가 같은 날 겹쳤고, 고용보고서는 약했지만 주식 쪽 주된 재료로 보도되지 않았다. 헬스케어·필수소비재·부동산이 오르며 방어 업종으로 회전했다.

정본 수치(market_data.json):
- 지수: 나스닥 24,186.78(-2.366%), S&P 500 7,297.07(-1.471%), 다우 50,760.79(-0.774%), 러셀 2000 2,772.90(-0.209%). 성장(IVW) -2.670% 대 가치(IVE) -0.146%.
- 섹터: 기술(XLK) 160.81(-3.758%)이 최하위. 헬스케어 +1.567%, 부동산 +1.071%, 필수소비재 +1.003%, 소재 +0.747%, 에너지 +0.127%. 산업재 -0.958%, 경기소비재 -0.679%, 커뮤니케이션 -0.552%, 유틸리티 -0.538%, 금융 -0.265%.
- `price_context.moves`: S&P 500 -1.471%(배수 -1.15, 보통), 나스닥 -2.366%(-1.32, 보통), 러셀 미미, VIX +3.21pt(보통). → 규칙 6 상 `data-cause` 대상(큼·매우 큼) 자산은 이 목록에 없다. 개별 종목 급변은 movers 에서 다룬다.
- VIX 21.67(전일 18.46, 2년 백분위 82.7; macro_lens vix).
- 참여도(session.participation): 동일가중이 SPY 보다 1.43%p 덜 내림(SPY -1.5%), band 「소수가 끌어내림」. 종가 위치: S&P 500 27·나스닥 28(중단 마감), 러셀 23(저점권 마감).
- 해외: 닛케이 -2.7%, 항셍 -1.17%, 상해 -1.24%(아시아 「이어감」); DAX +0.4%, FTSE +0.46%, 유로스톡스50 -0.31%(유럽 「엇갈림」).

장중 궤적(intraday.json, 30분봉 ET; session.futures):
- 선물 갭: S&P 500 -0.73%, 나스닥 -1.57%, 러셀 +0.07%(「하락 출발」). 즉 나스닥 하락(-2.366%)의 약 2/3 는 개장 전에 났다.
- 정규장: 나스닥 시가 24,384.95 → 종가 24,192.29(-0.79%), 고점 09:30 봉(+0.60%), 저점 15:00 봉(-1.32%). S&P 500 시가 7,351.69 → 7,297.07(-0.74%), 고점 09:30 봉, 저점 15:00 봉(-1.12%). 반등 없이 오후까지 밀린 단조 하락에 가깝다. (계산: (종가/시가−1)×100, python, 입력 intraday.json open/close.)
- 엔비디아: 시가 140.05, 09:30 봉 고점 141.18, 10:00 봉 저점 136.51(시가 대비 -2.53%), 종가 138.63(30분봉) / 일봉 종가 138.81(-7.81%). 하락 대부분이 개장 전 갭.
- 금: 30분봉 시가 3,696.5 → 15:30 봉 고점 3,814.8(+3.20%), 16:00 ET 컷 3,811.2(+1.168%). 고용보고서(08:30) 이후 상승.

장중 촉매(웹, 관측 2026-12-04 22:0xZ):
1. **엔비디아 10-Q 지연 보도(개장 전).** Semafor(Rohan Goswami)가 엔비디아가 10-Q 제출을 늦출 것이라고 보도했다. X 게시물 https://x.com/rogoswami/status/2128851526462349652 — 게시 시각은 트윗 ID 스노플레이크로 역산한 **2026-12-04 13:58:50Z(08:58:50 ET)**(계산: `(id >> 22) + 1288834974657` ms, python). 개장 전 갭과 시점이 맞는다. Investing.com: https://ca.investing.com/news/stock-market-news/nvidia-shares-slide-as-semafor-reports-company-expected-to-delay-10q-filing-4996201 , Benzinga 「Nvidia Slides 7.7% on Filing Delay Report」 https://www.benzinga.com/markets/equities/26/12/63884869/stock-market-today-nvidia-10q-filing-delay-health-care-jobs-report .
   - 장 마감 뒤 회사 확인(CNBC, news/2026-12-04.json 요약, 21:54Z): 엔비디아가 10-Q 기한을 넘긴다고 밝혔고, 이사회의 황 CEO–메가스피드 관계 조사(11/8 착수)가 진행 중이며 **재무보고 내부통제의 중대한 취약점(material weakness)** 을 확인했다고 했다. 2006년 9월 이후 첫 정기보고서 지연. 시간외 -1% 추가. 11월 한 달 -25%(2022년 이후 최악). CFO 크레스는 10-Q 가 거의 마무리됐다고 말했다. https://www.cnbc.com/2026/12/04/nvidia-says-quarterly-earnings-filing-will-be-delayed.html
   - CBS(news 요약, 21:15Z): 황 CEO 상원 청문회에서 일부 첨단 칩의 중국 밀반입을 인정, 상원 위원회가 이사회 소환 가능성 시사, 11/6 이후 시가총액 1.2조 달러 감소. 트럼프 대통령은 황 CEO가 떠날 이유가 없다고 말했다. https://www.cbsnews.com/news/jensen-huang-senate-hearing-nvidia-china-megaspeed/
   - 연장 규칙(참고, 1차 규정): Rule 12b-25 는 10-Q 기한 경과 시 Form 12b-25(NT 10-Q) 제출로 5역일 연장을 준다(17 CFR 240.12b-25(b)) — https://www.ecfr.gov/current/title-17/section-240.12b-25 . 엔비디아가 NT 10-Q 를 냈는지, 새 제출 예정일은 **확인하지 못했다**(미확정).
2. **OpenAI 매출 부진 보도(WSJ).** OpenAI 가 11월 말 연환산 매출 약 500억 달러로 두 달간 거의 제자리, 내부 4분기 목표보다 약 20% 낮다는 WSJ 보도가 AI 인프라·수요 연관주를 끌어내렸다고 보도됐다(WSJ 원문 미확인, 2차 보도). 오라클 -8.8%~-10%, 코어위브 -11.4%, 테라울프 -11.3%(Investing.com·TipRanks 요약). Yahoo Finance 라이브: https://finance.yahoo.com/markets/live/stock-market-today-friday-december-4-dow-sp-500-nasdaq-openai-november-jobs-report-140951828.html , TipRanks: https://www.tipranks.com/news/nasdaq-falls-as-nvidias-filing-delay-and-openais-sales-rattle-wall-street . 보도 시각은 확인하지 못했다(미확정). GPT-6.2 반응 부진·앤스로픽 경쟁을 원인으로 든 매체도 있다(Blockonomi, https://blockonomi.com/todays-market-movers-nvidia-oracle-microsoft-slide-on-openai-sales-miss-as-sentinelone-surges/ — 2차 해석).
   - 참고: 2026년 4월 말에도 WSJ 의 「OpenAI 내부 목표 미달」 보도로 오라클·코어위브가 급락한 전례가 있다(검색 결과, thestar.com.my 2026-04-28 https://www.thestar.com.my/tech/tech-news/2026/04/28/oracle-coreweave-shares-drop-after-report-flags-openai-growth-worries ). 같은 유형의 재료가 두 번째다.
3. **고용보고서(08:30 ET).** 비농업 -6천 명(예상 +8.6만~+9만). 주식 쪽 보도는 「약한 고용이 추가 인상 우려를 덜었다」는 해석과 「경기 둔화」 해석이 엇갈렸다(freemalaysiatoday 전재 AFP 계열 https://www.freemalaysiatoday.com/category/business/2026/12/05/wall-street-records-sharp-drop-as-nvidia-sparks-fresh-ai-worries ). 가치·소형주가 거의 보합이어서 지표 자체가 지수 하락의 주 원인이라는 근거는 약하다.
4. 기타: 필라델피아 반도체지수 -6.4%(한 보도, 정본 아님). 비트코인이 NSA 양자내성암호 경고 속 5만 달러 아래(CNBC, news 요약 https://www.cnbc.com/2026/12/04/bitcoin-faces-a-race-against-time-to-prepare-for-quantum-threat.html ). OECD 가 AI 주도 증시 급락을 하방 위험으로 경고(Guardian, https://www.theguardian.com/business/2026/dec/04/world-economy-ai-stock-market-middle-east-oecd ). 정부 셧다운 가능성(1주 내 예산 미통과 시) — CNBC https://www.cnbc.com/2026/12/04/government-shutdown-holiday-travel.html . TSMC 애리조나 1,000억 달러 추가 투자 발표(CNBC https://www.cnbc.com/2026/12/04/tsmc-arizona-groundbreaking-trump-su.html ).

## ② 채권·금리 맥락

**결론.** 고용보고서가 예상을 크게 밑돌고 기술주가 급락하자 전 만기 금리가 내렸다. 5년물이 가장 많이 내려 중간 만기 주도의 강세이고, 2s10s 는 그대로, 5s30s 는 가팔라졌다. 선물은 12월 9일 인상을 그대로 두고 그 이후 경로를 조금 덜어 냈다.

정본(market_data.yields, 16:00 ET 컷, naver, 15:59 ET; 전일 12/3 같은 규칙):
| 만기 | 12/4 | 1일 bp | 1주 전(11/27) |
|---|---|---|---|
| 2Y | 4.804% | -6.9 | 4.708% |
| 5Y | 4.853% | -8.1 | 4.746% |
| 10Y | 5.016% | -6.9 | 4.936% |
| 30Y | 5.373% | -4.8 | 5.325% |
- 2s10s 21.2bp(spread_2s10s_bp, 동일 기준일) — 12/3 21.2bp 와 같다(계산 (5.085−4.873)×100). 5s30s 52.0bp — 12/3 48.7bp 에서 +3.3bp. (python, 입력 market_data.yields 와 커밋 450b5d4b 의 12/3 yields.)
- 연방기금 선물(macro_lens, CME·야후, observed 2026-12-04; 12/3 값은 커밋 450b5d4b): 12/9 회의 뒤 내재 4.1436%(12/3 4.1507%, -0.71bp; 목표 중간 대비 +26.86bp), 1/27 회의 뒤 4.31%(12/3 4.34%, -3.0bp; +43.5bp), 2027년 6월물 4.63%(12/3 4.69%, -6.0bp; +75.5bp). 회의별 확률 역산이 아니라 월물 평균의 단순 차이다.
- MOVE 90.43(전일 92.72). 2Y − 실효금리 91.4bp. 실효금리 3.89%, 목표 범위 3.75~4.00%.
- FRED 대조(T-1, 12/3): 실질 10년 2.95%(+4bp), 10년 BEI 2.13%(-3bp) — 12/3 창이라 오늘 충격 설명에 쓰지 않는다.
- FedWatch(CME, 웹 2차): 12/9 25bp 인상 확률 — 보도마다 다르다. 92.6%(50bp 7.4%; BigGo https://finance.biggo.com/news/e60e64ba-c58e-4480-8130-5d2047c02df8 ), 「거의 95%」(검색 요약), 88%(AOL), 91.5%(ABC), 93%(Yahoo), 96.9%(Fox), CBS 95%(news 요약). 관측 시각이 모두 다르고 원 페이지를 직접 보지 못했다 → 수치 하나를 정본처럼 쓰지 말고 「90% 안팎으로 인상 전망 유지」 수준으로만 쓴다. 발표 전 비교값은 전일 보고서가 인용한 93.5%(Fox, 12/3, 관측 시각 미확인) — 같은 원천·같은 시각의 전후 비교가 아니므로 변화폭을 만들지 않는다.
- 해석 보도: 로저 퍼거슨 전 연준 부의장 — 이번 보고서로 50bp 인상 근거는 약해졌고 계절조정이 감소에 기여했을 수 있다(StockTwits, https://stocktwits.com/news-articles/markets/equity/surprise-jobs-report-won-t-change-december-fed-rate-outlook-says-former-fed-vice-chair-roger-ferguson/cN54CPlR9s5 ). 한 전략가는 「안전자산 도피」로 묘사(CNBC 국채 기사 검색 요약, https://www.cnbc.com/2026/12/04/treasury-yields-bonds-fed.html ). 1월 추가 인상 확률 「약 3분의 2」 보도가 있으나 발표 전 수치가 없어 축소 여부는 확인 불가(검색 요약, 출처 특정 불가 → 쓰지 않는다). RSM 브루수엘라스는 1월 인상 확률을 낮출 것이라 했다. 골드만삭스 자산운용 로스너는 1월 또는 3월 추가 인상을 예상(CBS·Fox).
- 국채 입찰: auctions.json 확인하지 않음(오늘 쟁점 아님).

## ③ 메모리/DRAM 뉴스 (둘째 글 재료)

- 정본: 마이크론 727.08(-4.470%), 웨스턴디지털 315.64(-4.288%), 시게이트 543.12(-6.631%), 엔비디아 138.81(-7.810%). 삼성전자 188,800원(-6.070%), SK하이닉스 1,253,000원(-6.283%) — 한국 12/4 세션(미국 12/4 장보다 먼저 끝남). MLCC: 무라타 -4.97%, 삼성전기 -8.96%, 다이요유덴 -7.02%.
- 메모리 고유 재료(가격·공급·고객 주문)는 **찾지 못했다** — 12/4 일자 메모리 기사 검색(관측 22:05Z) 결과는 모두 이전 날짜였다. 반도체 전반 매도(①의 두 재료)에 동반된 것으로만 기술한다. 한국 반도체 -6% 대의 원인 기사도 찾지 못했다(한국 세션은 엔비디아 10-Q 보도 이전에 마감 — 12/3 미국 장 마감 뒤 황 CEO 상원 청문회 보도와 아시아 기술주 약세(닛케이 -2.7%)가 시간상 선행하지만 인과 미확인).
- 12/3 은 마이크론 +5.78% — 이틀 사이 방향이 뒤집혔다.

## ④ AI 인프라 뉴스 (둘째 글 재료)

- 정본: 마벨 151.91(-5.909%), 코히어런트 244.30(-9.532%), 루멘텀 577.87(-5.675%), GE 버노바 785.17(-6.682%), 버티브 191.54(-6.811%).
- 원인: 종목별 고유 기사는 찾지 못했다. 같은 날 OpenAI 매출 부진 보도로 「AI 인프라·데이터센터 연관주」 전반이 내렸다는 보도(①-2)가 가장 가까운 설명이다(2차 보도). 광학·전력 개별 재료 없음.
- TSMC 애리조나 5공장 기공, 1,000억 달러 추가(누적 2,650억 달러+), 웨이 CEO 「웨이퍼가 모자란다」 발언(CNBC 위 URL) — 공급 제약 신호이지만 이날 가격과의 연결 근거는 없다.
- 11/23 원장 가설이 다룰 재료로 적은 「12/4 AI 인프라 관세 발효」는 **확인하지 못했다**: 검색(22:10Z)에서는 2026년 1월 15일 발효 Section 232 반도체 관세(포고문 11002, 25%) 외에 12/4 발효 조치가 나오지 않았다(https://www.federalregister.gov/documents/2026/01/20/2026-01052/adjusting-imports-of-semiconductors-semiconductor-manufacturing-equipment-and-their-derivative ). 존재 여부 미확정 — 본문에 쓰지 않는다.

## ④-b 움직인 종목의 이유 (movers.json — 등락률은 파일 값이 정본)

- **g1 반도체(하락; NVDA -7.81%, AMD -8.01%, AVGO -7.82%, INTC -7.22%, MRVL -5.91%, NXPI -6.35%)**: 엔비디아는 10-Q 지연 보도(Semafor, 08:58 ET)와 장 마감 뒤 회사의 지연·중대한 취약점 확인(CNBC). 나머지는 같은 날 WSJ 의 OpenAI 매출 목표 미달 보도로 AI 연관 반도체가 함께 내렸다고 보도됐다(Yahoo 라이브·TipRanks, ①-2 URL). AMD·AVGO·INTC 고유 재료는 찾지 못했다.
- **g2 시스템 소프트웨어(하락; MSFT -3.66%)**: OpenAI 매출 부진 보도 — 마이크로소프트의 OpenAI 지분(약 27%, 약 1,350억 달러)과 2,500억 달러 Azure 구매 약정이 걸려 있다는 해석(GuruFocus https://www.gurufocus.com/news/9240307/microsoft-stocks-fall-29-as-openai-revenue-report-clouds-its-27-stake , El Fondo https://www.el-fondo.com/en/news/microsoft-shares-drop-29-on-openai-revenue-report ). 기사별 장중 하락률은 시점이 달라 쓰지 않는다.
- **g3 제약(상승; LLY +2.38%)**: Guggenheim·UBS 목표주가 상향, 12/7(월) Innovation Day 앞둔 매수, 무디스 신용등급 Aa2 상향 — Investing.com https://uk.investing.com/news/stock-market-news/why-is-eli-lilly-stock-climbing-today-93CH-5019313 (검색 요약; 날짜는 12/4 로 보도됐으나 원문 미열람).
- **g4 복합지주(상승; BRK.B +1.30%)**: 확인된 재료 없음(검색 22:15Z). 기술주 매도 속 가치·방어 회전과 시점이 겹칠 뿐 인과 근거는 없다.
- **g5 반도체 장비(하락; AMAT -6.53%, LRCX -6.85%, KLAC -5.60%)**: OpenAI 매출 정체 보도 여파로 장비주가 함께 내렸다는 보도 — Yahoo Finance 「Applied Materials Sinks 6%, Lam Research Down 7% as OpenAI Revenue Shortfall Hits Chip Stocks」 https://finance.yahoo.com/markets/stocks/articles/applied-materials-sinks-6-lam-150854431.html (검색 요약). 하루 전(12/3) 어플라이드가 2027년 장비 시장 전망을 크게 제시했다는 24/7 Wall St 보도(https://247wallst.com/investing/2026/12/03/chip-equipment-stocks-just-got-a-big-2027-forecast-from-applied-materials/ ) — 이날 하락과의 관계는 미확인.

## ⑤ 경제지표 4축 표

Actual/Previous = econ_indicators.json(FRED). Forecast·발표일은 최근 발표분만 웹. 오래된 기준월은 Forecast 공란, 발표일은 기준월로 갈음.

| 지표 | Actual | Forecast | Previous | 발표일·기준 |
|---|---|---|---|---|
| Nonfarm Payrolls (chg) | -6K | +90K (LSEG via Fox, 12/3; FactSet +90K; DJ/WSJ +86K; 범위 +86K~+92K) | +144K (10월 수정치; 첫 발표 +165K) | 2026-12-04 08:30 ET · 11월 |
| Unemployment Rate | 4.0% | 4.1% | 4.1% | 2026-12-04 · 11월 |
| Avg Hourly Earnings MoM | 0.21% (BLS 문장 0.2%, $38.10) | 0.3% (전년비 예상 3.0%) | 0.37% | 2026-12-04 · 11월 |
| Initial Jobless Claims | 181,000 | 195,000 (LSEG via Fox) | 191,000 (수정) | 2026-12-03 · 11/28 주 |
| Initial Claims 4-wk MA | 194,000 | — | 196,500 | 2026-12-03 · 11/28 주 |
| Continuing Jobless Claims | 1,730,000 | — | 1,686,000 | 2026-12-03 · 11/21 주 |
| JOLTS Job Openings | 7,739K | — | 7,525K | 10월 |
| Philly Fed Manufacturing | 6.3 | — | 20.9 | 11월 |
| Industrial Production MoM | -0.43% | — | 0.6% | 10월 |
| Durable Goods Orders MoM | 0.24% | — | 2.02% | 10월 |
| Factory Orders MoM | 1.01% | — | 2.05% | 10월 |
| Construction Spending MoM | 1.65% | — | -1.24% | 10월 |
| New Home Sales | 701K | — | 614K | 10월 |
| Existing Home Sales | 3.75M | — | 3.97M | 10월 |
| Housing Starts | 1,309K | — | 1,191K | 10월 |
| Real GDP Growth QoQ (ann.) | 4.3% | — | 2.2% | 3분기 |
| Trade Balance | -$105.05B | — | -$105.74B | 9월 |
| Retail Sales MoM | 0.21% | — | 0.83% | 10월 |
| Michigan Consumer Sentiment | 48.0 | — | 48.1 | 10월 |
| CPI MoM | 0.35% | — | 0.65% | 10월 |
| Core CPI MoM | 0.30% | — | 0.33% | 10월 |
| CPI YoY · Core CPI YoY | 없음 | — | — | 10월 — 2025-10 CPI 미발표로 전년비 계산 불가(releases/index missing_ref) |
| PPI Final Demand MoM | 0.35% | — | 1.41% | 10월 |
| PCE Price Index YoY | 3.84% | — | 3.67% | 10월 |
| Core PCE YoY | 3.26% | — | 3.14% | 10월 |
| Michigan 1-Yr Inflation Exp | 4.7% | — | 4.6% | 10월 |

비FRED(최근 7일 발표분만, 표 한 줄씩):
| 지표 | Actual | Forecast | Previous | 발표일 | 출처 |
|---|---|---|---|---|---|
| ISM Services PMI (11월) | 55.8 | 54.7 (WSJ 설문) 또는 54.5 — 보도 엇갈림 | 54.5 | 2026-12-03 10:00 ET | AOL 전재 ISM 보도자료 https://www.aol.com/articles/services-pmi-55-8-november-150000000.html ; TMGM https://www.tmgm.com/eng/analysis/market-news/article/us-ism-services-pmi-rose-to-558-in-november-202612031505 |
| ISM Manufacturing PMI (11월) | 55.4 | — | 55.5 | 2026-12-01 10:00 ET | releases/manual/2026-12-01_ism_manufacturing_pmi.json(사용자 제공) |
| ADP 민간고용 (11월) | +76K | +75K (Dow Jones, CNBC 인용 「컨센서스보다 1천 명 많다」에서 역산 — 원문 미확인) | +67K (10월 수정; 첫 발표 +86K) | 2026-12-02 08:15 ET | PR Newswire https://www.prnewswire.com/news-releases/adp-national-employment-report-private-sector-employment-increased-by-76-000-jobs-in-november-302955374.html ; UPI |
| S&P Global Flash PMI (11월) | 종합 54.6 | — | 55.9 | 2026-11-23 | releases/manual(사용자 제공) — 7일 밖 |
| CB 소비자신뢰 (11월) | 103.3 | — | 91.9 | 2026-11-24 | releases/manual — 7일 밖 |

- ISM 서비스 세부(보도): 신규주문 61.9(전월 55.9, 2021년 12월 이후 최고), 사업활동 59.4. 고용지수는 48.9 와 49.8 로 보도가 엇갈려 **미확정**, 가격지수 68.5(한 보도). 원문 미열람 → 헤드라인 외 세부는 쓰지 않는 것이 안전하다(2026-11-08 규칙: 비FRED 는 표 한 줄).
- 주의: ADP 컨센서스 +75K 는 역산값이라 쓰려면 「컨센서스를 소폭 웃돌았다고 보도됐다」로만.

## ⑥ 시장 해석·FedWatch

- 해석 1(정책): 약한 고용에도 12/9 인상 전망은 거의 그대로 — FedWatch 25bp 인상 확률 90% 안팎(보도마다 88~96.9%), 50bp 확률은 사실상 소멸(BigGo 7.4%). 선물 정본으로는 12/9 회의 뒤 내재 금리 -0.71bp, 1/27 -3.0bp, 2027년 6월물 -6.0bp → 「12월은 남기고 이후 경로를 조금 덜었다」. CBS 는 인플레이션이 목표를 웃돌아 인상 가능성이 여전히 크다고 정리(news 요약 https://www.cbsnews.com/news/november-jobs-report-us-hiring-unemployment-rate/ ).
- 해석 2(지표 품질): 퍼거슨 — 계절조정 영향 가능성. 원문(⑧)에서 택배·배달(couriers and messengers) -2.2만 명이 10월 +1.8만 명 뒤에 나왔고, 실업률 하락은 노동시장 밖 구직희망자 감소와 함께 나왔다. CBS 는 실업률 하락이 경제활동인구 감소 때문이라는 분석을 전했다. 프랭클린템플턴 슐츠 — 한 달로 추세를 말할 수 없다(검색 요약).
- 해석 3(위험회피): 기술주 급락 속 안전자산 도피(CNBC 국채 기사 인용 전략가). 금 +1.168%(16:00 ET 컷), 정규장 중 +3.2% 상승은 이 해석과 맞는다.
- 해석의 경계: 2년물 -6.9bp 중 지표 몫과 위험회피 몫을 가를 장중 국채 자료가 없다(일간 16:00 ET 컷만 있음). 08:30 직후 반응을 수치로 쓰지 않는다.

## ⑦ 미확정 항목

1. 엔비디아 NT 10-Q(Form 12b-25) 제출 여부와 새 제출 예정일 — 미확인.
2. WSJ OpenAI 보도의 게시 시각과 원문 수치 — 2차 보도로만 확인(연환산 약 500억 달러, 목표 대비 약 20% 미달).
3. FedWatch 수치: 원 페이지 미열람, 보도별 88~96.9% — 한 숫자를 단정하지 않는다. 발표 전후 동일 원천 비교 불가.
4. 1월 회의 인상 확률의 발표 전후 변화 — 발표 전 값 없음.
5. ISM 서비스 고용지수(48.9 vs 49.8), 컨센서스(54.7 vs 54.5) — 보도 엇갈림.
6. ADP 컨센서스 +75K — 역산값.
7. 12/4 「AI 인프라 관세 발효」 — 존재 확인 못함.
8. 메모리·광학·전력 종목 고유 재료, 버크셔 상승 원인 — 확인된 재료 없음.
9. 한국 반도체(12/4 세션) 급락 원인 — 미확인.
10. WebFetch 차단 호스트: cnbc.com, finance.yahoo.com, foxbusiness.com — 세션 네트워크 설정에서 허용돼야 원문 확인 가능.

## ⑧ 신규 발표 해부

### 고용상황(Employment Situation), 2026년 11월 — BLS
- 원문: https://www.bls.gov/news.release/empsit.nr0.htm — `releases/employment.txt`(index.json: report_date 2026-12-04, status complete, ok:true, verified, impersonate=safari, 수집 2026-12-05 06:54 KST). **원문 도달함.**
- 헤드라인(원문·FRED 일치): 비농업 -6,000(「essentially unchanged」), 실업률 4.0%(「changed little」), 시간당 임금 +8센트·+0.2% → $38.10, 12개월 +3.0%.
- 컨센서스 대비: 비농업 예상 +9만(LSEG via Fox 12/3; FactSet +9만, DJ/WSJ +8.6만) → 약 9.6만 명 하회(계산 −6 − 90 = −96K, 컨센서스 +90K 기준). 실업률 예상 4.1% → 0.1%p 낮음. 시간당 임금 예상 +0.3% → 0.1%p 낮음, 전년비 3.0% 는 예상과 같음(검색 요약 — StockTitan https://www.stocktitan.net/articles/november-2026-jobs-report , Haver https://www.haver.com/articles/u-s-nonfarm-payrolls-unexpectedly-fell-in-november , CBS 위 URL).
- **전월 수정(원문 인용):** "The change in total nonfarm payroll employment for September was revised down by 57,000, from +60,000 to +3,000, and the change for October was revised down by 21,000, from +165,000 to +144,000. With these revisions, employment in September and October combined is 78,000 lower than previously reported." → 9~11월 3개월 평균 +4.7만 명(계산 (3+144−6)/3 = 47.0K, CBS 보도와 일치). 「following an average monthly gain of 67,000 over the prior 12 months」.
- 구성 항목 — `headline_releases.components` 에 든(FRED·원문 일치 확인된) 값: 경제활동참가율 61.8%(「changed little」), 민간 주당 노동시간 34.4시간(「remained at」).
- 원문 서술로만 다룰 세부(anatomy 후보는 FRED 값이 원문 문장과 일치 확인되지 않음 = reason not_in_text 이라 **표 수치로 옮기지 말고 원문 서술 인용으로만** 쓴다):
  - 산업: "Employment in all major industries showed little or no change over the month." 헬스케어 "continued to trend up in November (+17,000) but at a slower pace than the average monthly gain over the prior 12 months (+30,000)". 제조업 "continued to trend up in November (+13,000) and has increased by 117,000 since a recent low in December 2025" — 반도체·전자부품 제조 +3,000. 운수·창고 "little changed in November (-13,000). Couriers and messengers lost 22,000 jobs, following an increase of 18,000 in October." 소매 -6,000, 금융활동 -5,000(2025년 5월 정점 이후 -129,000).
  - 가계조사: 실업자 690만 명. 비자발적 시간제 "decreased by 384,000 to 4.5 million in November, more than offsetting an increase in the prior month". 노동시장 밖 구직희망자 "decreased by 547,000 to 5.5 million". 구직단념자 -120,000 → 328,000. 고용률 59.3% 불변. 5주 미만 실업자 -253,000 → 190만 명; 장기실업 190만 명(실업자의 28.0%).
  - 노동시간: 제조업 40.5시간 불변, 초과근무 +0.1 → 3.2시간.
  - macro_lens(BLS via FRED): U6 7.5%(전월 7.9%), 핵심연령 참가율 83.5%(83.7%), 핵심연령 고용률 80.7% 불변, 비농업 3개월 합 +141K(전월 +333K).
  - 특이 요인: 원문은 수정 사유로 "additional reports ... and ... the recalculation of seasonal factors" 를 든다(일반 문구). 12월분(2027-01-08 08:30 ET 발표)에 가계조사 계절조정 연례 개정 예정(원문 박스). 택배·배달의 10월 +1.8만 → 11월 -2.2만 은 연말 성수기 계절 채용 시점의 어긋남과 맞는 모양이지만 원문은 원인을 밝히지 않는다 — 해석으로만.
- 시장·연준 관점: 사업체 조사(고용 정체, 2개월 -7.8만 하향, 임금 둔화)는 약하고, 가계조사(실업률 4.0%, U6 7.5%, 비자발적 시간제 감소)는 오히려 개선이다. 실업률 하락은 노동시장 밖 구직희망자 감소와 함께 나와 노동공급 축소 몫이 섞였을 수 있다. 인플레이션(근원 PCE 전년비 3.26%, 3개월 연율 3.63%)이 높은 상태에서 임금 둔화는 「임금발 물가」 우려를 덜지만, 실업률이 CBO 자연실업률(4.39%) 아래라 연준의 12/9 인상 근거를 뒤집을 정도는 아니라는 시장 해석(FedWatch 90% 안팎 유지)과 맞는다.
- 해부 건수 1건, 원문 도달 1/1.

## ⑨ 연준 이벤트 반응

해당 없음 — fed/events.json events=[](confirmed_none).

---

## 운용 판단 브리핑

### 전체 커버리지·자료 공백
- 하루 요지: AI 하드웨어·AI 수요 연관주 급락(XLK -3.758%, 반도체 6~8%), 방어 업종 상승, 고용 쇼크(-6K, 2개월 -78K 하향)와 금리 하락(2Y -6.9bp, 5Y -8.1bp), 금 상승, 유가 하락(WTI 83.25 -1.152%, 브렌트 91.69 -1.207%), 달러 약보합(DXY 104.92 -0.156%, 달러/원 1,317.39 -0.123%, 달러/엔 160.68 -0.122%).
- 공백: 장중 국채·OIS 없음(08:30 반응 수치 불가), FedWatch 원 페이지 미열람, WSJ·Semafor 원문 미열람, 엔비디아 NT 10-Q 미확인.
- fund_board: 시장 국면 「단기 약세」(11/16 이후 14세션). 반도체·AI 하드웨어(SMH) 3개월 상대 -17.03%(5일 전 -15.34%, -1.69%p), 순위 24위 그대로. 소프트웨어 13위(5일 전 19위, 상대 +7.58%p), 전력망 19위(22위→), 필수소비재 1위, 헬스케어 2위.

### 질문 A — AI 하드웨어 급락: 엔비디아 고유 지배구조 위험인가, AI 수요(최종 수요자 매출) 의심의 확산인가
- 관측: 12/3 은 엔비디아만 내리고(-0.758%) AMD·마이크론·마벨이 강했다. 12/4 는 엔비디아 -7.81%와 함께 AMD -8.01%, AVGO -7.82%, INTC -7.22%, 장비 AMAT -6.53%·LRCX -6.85%·KLAC -5.60%, 메모리(마이크론 -4.47%, 시게이트 -6.63%), 광학·전력(코히어런트 -9.53%, 버티브 -6.81%, GE 버노바 -6.68%), 마이크로소프트 -3.66% 가 함께 내렸다. 나스닥 하락의 약 2/3 가 개장 전 갭.
- 기대 근거(날짜 있는 것): 측정된 가격 기대(옵션 내재변동성·업종 상대 선물) 없음 → 기대 격차는 **unknown**. 보도 서술(12/4): 「엔비디아 10-Q 지연이 새 AI 우려를 촉발」(freemalaysiatoday, AFP 계열), 「OpenAI 매출 정체가 AI 지출 의심을 되살렸다」(IBTimes·Yahoo).
- 해석: 하락 범위가 엔비디아 공급망을 넘어 장비·광학·전력·하이퍼스케일러까지 퍼졌다는 점에서, 이날은 엔비디아 고유 위험만으로는 설명이 부족하고 OpenAI 매출 보도가 건드린 「AI 투자 회수 가능성」 의심이 같이 작동했다고 본다.
- 대안: 이날 넓은 하락은 엔비디아(지수 비중 최대) 충격이 상관관계 높은 AI 바스켓 전체로 기계적으로 번진 것(같은 ETF·테마 바스켓 매도)일 뿐, 수요 의심은 부수적이다. 이 경우 엔비디아 10-Q 가 제출되고 중대한 취약점 범위가 좁게 확인되면 바스켓 전체가 되돌린다.
- 구분 관측: (1) 엔비디아 10-Q 제출 시 비엔비디아 AI 바스켓(AMD·AVGO·장비)과 엔비디아의 상대 성과 — 엔비디아만 되돌리면 고유 위험, 바스켓 전체가 되돌리면 전염. (2) OpenAI 관련 후속 보도·오라클 실적(일정 미확인)에 하이퍼스케일러·오라클이 반응하는지.
- 촉매·기간: 엔비디아 10-Q(Rule 12b-25 연장 시 5역일 — 실제 제출일 미확인), 12/9 FOMC, 다음 주 반도체 실적(브로드컴·오라클 일정은 미확인 — 쓰려면 확인 필요).
- 반증: 엔비디아 10-Q 가 제출되고 다음 세션에 엔비디아만 되돌리고 AMD·AVGO·장비가 계속 약하면 「전염」 대안이 약해지고 수요 의심 쪽이 강해진다. 반대로 바스켓 전체가 함께 회복하면 수요 의심 해석은 약해진다.
- 투자 관련성: 반도체·AI 하드웨어 유닛(SMH) 가격 근거는 약해졌다(3개월 상대 -17.03%, 24위). 소프트웨어 유닛 순위 상승(19→13위)은 5일 창 측정이고 이날 마이크로소프트 하락과 엇갈린다. 새 아이디어 근거 없음 — 관찰. 독자 보유·한도 미제공.

### 질문 B — 고용 쇼크에도 12월 인상 가격은 그대로: 약한 고용이 바꾼 것은 12월 이후 경로뿐인가
- 관측: 비농업 -6K(예상 +9만), 2개월 -7.8만 하향, 임금 +0.2%(예상 +0.3%), 실업률 4.0%(예상 4.1%). 2Y -6.9bp, 5Y -8.1bp, 10Y -6.9bp, 30Y -4.8bp. 선물 12/9 회의 뒤 -0.71bp, 1/27 -3.0bp, 2027년 6월물 -6.0bp. 5s30s +3.3bp, 2s10s 불변.
- 기대 근거: 12/9 인상은 선물이 목표 중간 대비 +26.86bp 로 전부 반영(12/4), FedWatch 25bp 90% 안팎(보도별). 설문 기대는 위 ⑤.
- 해석: 시장은 이 보고서를 「12월 인상을 막을 정도는 아니지만 인상 경로의 끝을 당기는 자료」로 읽었다. 하락이 2Y 보다 5Y 에서 컸던 것은 1~2년 뒤 정책금리 경로의 하향과 맞는다.
- 대안: 금리 하락 상당 부분이 기술주 급락에 따른 안전자산 수요다(같은 날 금 +1.17%, VIX +3.21pt). 장중 국채 자료가 없어 지표 몫과 위험회피 몫을 가를 수 없다.
- 구분 관측: 12/9 FOMC 성명·점도표 이후 1/27 회의 뒤 내재 금리(ff_post_m2)와 2년물이 고용 이전 수준(12/3 4.34%, 4.873%)으로 돌아가는지. 주식이 안정된 날에도 2년물이 낮게 머물면 지표 해석, 주식 반등과 함께 되돌리면 위험회피 해석.
- 촉매·기간: 12/9 FOMC(2026-12-09, macro_lens fomc), 12월 고용보고서 2027-01-08 08:30 ET(BLS 원문).
- 반증: FOMC 이후 ff_post_m2 가 4.34% 이상으로 돌아가면 「경로 단축」 해석은 약해진다.
- 투자 관련성: 원화 현금·단기채 쪽 기준점 2년물 4.804%. 금리·FX 상품의 비용·체결 자료 없음 — 아이디어 없음.

### 원장·입력 연결
- 오늘 마감되는 원장 가설 2건: `us-2026-11-23-ai-rebound-positioning-unwind-vs-uncertainty-removal`, `us-2026-12-03-front-end-claims-nonreaction-vs-hawkish-saturation` — 아래 학습·복기 계산으로 둘 다 사전 기준상 **판정 불가**(H1 차이 -1.795%p 구간 안, H2 비농업 ≤ +9만). 이 밖의 열린 가설 없음(ledger deadline ≥ 12-04 는 이 2건뿐).
- 정본 입력: market_data.json(sectors.Technology.last, indices.S&P 500.last, yields.*), macro_lens.json(rows.ff_post_m1/m2, ff_implied_6m), releases/employment.txt, movers.json, news/2026-12-04.json, fund_board.json(units semis/software).
- 새 가설 후보(등록 여부는 작성·오케스트레이터 판단): 질문 A(엔비디아 10-Q 제출 후 세션에서 NVDA 대 비엔비디아 AI 바스켓 상대 성과), 질문 B(12/9 FOMC 이후 ff_post_m2 대 12/3 4.34%). 임계값은 기준 분포 근거가 있을 때만 정한다 — 오늘 자료로 새 임계값을 만들지 않았다.

---

## 학습·복기

### 직전 질문 (직전 글 요약 파일 prev_post.html)
- 경로·날짜: posts/2026-12-03.html, 2026-12-03(commit 50389327, blob d77a8800).
- 학습 질문 1: 실업수당 1969년 이후 최저에도 2년물 무반응 — 연휴 계절조정 할인·고용보고서 대기(가설) 대 인상 경로 포화(대안). 시험: 12/3 16:00 ET 2Y 4.873% 대비 12/4 16:00 ET 변화; 비농업 > +9만 & ≥ +5.5bp 지지, > +9만 & ≤ 0bp 약화, 0~5.5bp·비농업 ≤ +9만·실업률 > 4.1%·미발표 시 보류; ff_post_m2 가 12/3 4.34% 보다 오르지 않으면 메커니즘 판단 안 함. 기한 2026-12-04 16:00 ET.
- 학습 질문 2: 11/23 AI 하드웨어 급반등 — 포지션 되감기(가설) 대 불확실성 제거(대안). 시험: 11/23 종가 대비 12/4 종가 (XLK 누적 − S&P 500 누적) ≤ -3.44%p 지지, ≥ +3.44%p 약화, 사이 보류; 같은 기간 16:00 ET 10년물 누적 ≥ +20bp 이면 메커니즘 보류. 기한 2026-12-04 16:00 ET. 12/3 현재 +0.568%p.
- 11/25 장기물 보험성 매수 가설은 12/3 종결(재판정 없음).

### 판정 계산 1 — us-2026-11-23-ai-rebound-positioning-unwind-vs-uncertainty-removal
- 입력: 시작 11/23 종가 XLK 162.38, S&P 500 7,237.17, 10Y 4.924%(16:00 ET 컷) — 원장 hypothesis observation·직전 글 계산 근거(이 클론은 얕은 클론이라 11/23 market_data 커밋을 다시 열지 못함, 원장 값 사용). 끝 12/4: market_data.json `sectors.Technology.last` 160.80999755859375, `indices["S&P 500"].last` 7297.06982421875, `yields.10Y.level` 5.016(basis cut_1600_et, stamp 15:59 ET).
- 공식: 누적 = (끝/시작 − 1) × 100; 차이 = XLK 누적 − S&P 500 누적; 10Y 누적 = (끝 − 시작) × 100 bp.
- 명령: `python3 -c "x=(160.80999755859375/162.38-1)*100; s=(7297.06982421875/7237.17-1)*100; print(round(x,3),round(s,3),round(x-s,3),round((5.016-4.924)*100,1))"`
- 결과: XLK -0.967%, S&P 500 +0.828%, **차이 -1.795%p** → -3.44%p 와 +3.44%p 사이 → **방향 판정 불가**. 10Y 누적 **+9.2bp**(< +20bp, 메커니즘 보류 조건에는 해당 안 됨 — 다만 방향이 판정 불가라 메커니즘도 판정 대상 아님).
- 경과: 12/2 -1.227%p → 12/3 +0.568%p → 12/4 -1.795%p. 12/4 하루 XLK -3.758% vs S&P 500 -1.471%(차이 -2.287%p 하루치)로 되감기 쪽으로 움직였지만 기준에 닿지 않았다. 원 기준이 「판정 불가 사유로 삼지 않는다」고 적은 12/4 엔비디아 10-Q 는 실제로 지연됐고, 그 사건이 이날 하락의 주 재료(①)라는 점을 기록한다. 질문 A 가 보여 주듯 12/4 하락은 「포지션 되감기 소진」보다 새 재료(10-Q 지연·중대한 취약점·OpenAI 보도)에 대한 반응이라, 방향이 기준에 닿았더라도 메커니즘(되감기) 확인으로 읽기는 어려웠다.
- 성과: 실행 포지션 없음(execution_status watch) → 성과 측정 불가.

### 판정 계산 2 — us-2026-12-03-front-end-claims-nonreaction-vs-hawkish-saturation
- 입력: 2Y 12/3 4.873%(커밋 450b5d4b market_data yields.2Y.level, cut_1600_et, stamp 15:59) → 12/4 4.804%(market_data yields.2Y.level, cut_1600_et, stamp 15:59; 파일 bp -6.9). 비농업 첫 발표 -6,000, 실업률 4.0%(BLS 원문 releases/employment.txt 첫 문단; econ_indicators 와 일치). 고용보고서 12/4 발표 확인. ff_post_m2 12/3 4.34%(커밋 450b5d4b macro_lens rows.ff_post_m2, observed 2026-12-03) → 12/4 4.31%(macro_lens rows.ff_post_m2, observed 2026-12-04).
- 공식: 2Y 변화 = (4.804 − 4.873) × 100; ff 변화 = (4.31 − 4.34) × 100.
- 명령: `python3 -c "print(round((4.804-4.873)*100,1), round((4.31-4.34)*100,1))"`
- 결과: 2Y **-6.9bp**, ff_post_m2 **-3.0bp**. 비농업 -6K ≤ +90K → 사전 기준상 **판정 불가**(「비농업이 +90K 이하이면 두 설명 모두 2년물 하락을 예상」). 실업률 4.0% 는 4.1% 초과 조건 아님. ff_post_m2 가 오르지 않아 메커니즘도 판정 불가.
- 기록할 점: 강한 지표 시험이 성립하지 않았다(약한 지표가 나옴). 약한 지표에 2Y 가 -6.9bp 로 평소 하루 변동 기준(5.5bp)보다 크게 반응한 것은 대안(포화 상태 = 약한 지표에만 크게 반응하는 비대칭)이 예상한 그림과 모순되지 않지만, 기준은 이 경우를 판정 불가로 정했다 — 사후에 지지로 바꾸지 않는다. 또 같은 날 기술주 급락에 따른 위험회피가 겹쳐 2Y 하락을 지표에만 귀속할 수 없다(장중 국채 자료 없음).
- 성과: 실행 포지션 없음 → 측정 불가.

### 오늘의 질문(다음 시험 후보)
- 관측·가설·대안은 운용 판단 브리핑 질문 A·B. 다음 시험: (A) 엔비디아 10-Q 제출 다음 세션의 NVDA 대 AMD·AVGO·SMH 상대 성과(제출일 출처 필요), (B) 12/9 FOMC(2026-12-09, macro_lens fomc 일정; 성명 시각 ET 는 연준 일정 확인 필요) 이후 ff_post_m2 대 12/3 4.34%·2Y 대 4.873%.
- 날짜·임계값을 원장에 등록할 때는 `recorded_at < test_start_at <= deadline` 규칙과 기준 분포 근거를 지킨다.

### 출처 목록(관측 시각 2026-12-04 21:58Z~22:20Z, WebSearch 결과 요약 경유)
- Semafor/X: https://x.com/rogoswami/status/2128851526462349652 (게시 13:58:50Z, 스노플레이크 역산)
- Investing.com: https://ca.investing.com/news/stock-market-news/nvidia-shares-slide-as-semafor-reports-company-expected-to-delay-10q-filing-4996201
- Benzinga: https://www.benzinga.com/markets/equities/26/12/63884869/stock-market-today-nvidia-10q-filing-delay-health-care-jobs-report
- CNBC(뉴스 수집 요약): https://www.cnbc.com/2026/12/04/nvidia-says-quarterly-earnings-filing-will-be-delayed.html
- CBS(뉴스 수집 요약): https://www.cbsnews.com/news/jensen-huang-senate-hearing-nvidia-china-megaspeed/ , https://www.cbsnews.com/news/november-jobs-report-us-hiring-unemployment-rate/
- Yahoo Finance 라이브: https://finance.yahoo.com/markets/live/stock-market-today-friday-december-4-dow-sp-500-nasdaq-openai-november-jobs-report-140951828.html
- TipRanks: https://www.tipranks.com/news/nasdaq-falls-as-nvidias-filing-delay-and-openais-sales-rattle-wall-street
- FMT(AFP 계열): https://www.freemalaysiatoday.com/category/business/2026/12/05/wall-street-records-sharp-drop-as-nvidia-sparks-fresh-ai-worries
- CNBC 국채: https://www.cnbc.com/2026/12/04/treasury-yields-bonds-fed.html
- BigGo(FedWatch 92.6%/7.4%): https://finance.biggo.com/news/e60e64ba-c58e-4480-8130-5d2047c02df8
- StockTwits(퍼거슨): https://stocktwits.com/news-articles/markets/equity/surprise-jobs-report-won-t-change-december-fed-rate-outlook-says-former-fed-vice-chair-roger-ferguson/cN54CPlR9s5
- StockTitan(컨센서스): https://www.stocktitan.net/articles/november-2026-jobs-report ; Haver: https://www.haver.com/articles/u-s-nonfarm-payrolls-unexpectedly-fell-in-november
- GuruFocus(MSFT): https://www.gurufocus.com/news/9240307/microsoft-stocks-fall-29-as-openai-revenue-report-clouds-its-27-stake
- Investing.com(LLY): https://uk.investing.com/news/stock-market-news/why-is-eli-lilly-stock-climbing-today-93CH-5019313
- Yahoo(AMAT·LRCX): https://finance.yahoo.com/markets/stocks/articles/applied-materials-sinks-6-lam-150854431.html
- ISM 서비스(AOL 전재): https://www.aol.com/articles/services-pmi-55-8-november-150000000.html
- ADP(PR Newswire): https://www.prnewswire.com/news-releases/adp-national-employment-report-private-sector-employment-increased-by-76-000-jobs-in-november-302955374.html
- eCFR Rule 12b-25: https://www.ecfr.gov/current/title-17/section-240.12b-25
- Federal Register(1월 반도체 관세): https://www.federalregister.gov/documents/2026/01/20/2026-01052/adjusting-imports-of-semiconductors-semiconductor-manufacturing-equipment-and-their-derivative
- BLS 원문: https://www.bls.gov/news.release/empsit.nr0.htm (releases/employment.txt)
