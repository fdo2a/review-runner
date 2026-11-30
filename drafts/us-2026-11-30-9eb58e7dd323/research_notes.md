# research_notes — US 모닝브리프 2026-11-30(월) 세션

데이터 기준: 주식·ETF·지수 종가 2026-11-30(Yahoo, `market_data.json`), 국채 16:00 ET 컷 2026-11-30 15:59 ET(naver, `yields.*`, 전일 11/27 값은 채권 조기 마감 13:59 ET), FX·원자재 16:00 ET 컷(전일 선물·DXY는 13:00 ET 컷), FRED 실질금리·기대인플레·스프레드는 2026-11-27까지(`yield_drivers`), 기간프리미엄 11/20. 커밋된 수집본(Actions run 46521102554-1, commit 560008c, complete=true, missing=[])을 그대로 썼고 시세를 다시 긁지 않았다. `yield_curve.png`는 수집본에 포함(오늘 vs 1주 전 11/20, 전 만기 week_ago 있음).

웹 리서치 한계: 2026-11-30 당일 시황·개별 종목 기사가 검색 색인에 없었다(10회 검색, 21:58–22:05 UTC). 시황 동인은 수집 잡의 뉴스 요약(`data/news/2026-11-30.json`)과 공개 텔레그램 요약(`data/telegram/2026-11-30.json`)이 주된 근거다. 개별 종목의 「왜」는 대부분 확인되지 않았다 — 추측으로 채우지 않는다.

---

## ① 시황 동인 (장중 스윙 포함)

**종가**: 나스닥 24,479.21(+1.45%), S&P 500 7,344.73(+0.65%), 다우 50,823.73(+0.10%), 러셀2000 2,751.26(+0.03%). S&P 500 성장(IVW) +1.35% 대 가치(IVE) -0.23%. VIX 21.96(-1.85pt, 2년 분위 84.1 「높음」). 지수 움직임 크기(`price_context.moves`)는 S&P 500 0.51배·나스닥 0.82배로 「보통」, 러셀 「미미」 — 이 표에서 「큼」 이상은 없다(→ 지수에 `data-cause` 대상 없음).

**섹터(SPDR)**: 커뮤니케이션 +1.66%, 기술 +1.06%, 에너지 +0.89%, 산업재 +0.84%, 경기소비재 +0.27% / 필수소비재 -1.59%, 부동산 -1.02%, 소재 -0.59%, 금융 -0.51%, 헬스케어 -0.49%, 유틸리티 -0.39%. 성장·하드웨어로 쏠리고 방어주가 빠진 하루.

**참여**: `session.participation` band 「소수가 끌어올림」, gap -0.94%p(SPY +0.63% 대비 동일가중 열세). 지수 기여 상위는 알파벳(GOOGL +7.35%, GOOG +7.10%), 하위는 애플(-1.27%)·마이크로소프트(-1.15%) (`movers.json`). 상승의 폭이 좁았다는 점이 이날의 핵심 단서다.

**장중 궤적(30분봉, `intraday.json`, ET)**: 선물은 「상승 출발」(갭 S&P 500 +0.42%, 나스닥 +0.60%, 러셀 +0.21%; ES 고점 03:00 ET). 개장 뒤 10:30 봉에서 세 지수 모두 저점(S&P 500 시가 대비 -0.32%, 나스닥 -0.14%, 러셀 -0.64%) → 오후 15:30 봉에서 S&P 500·나스닥 고점(시가 대비 +0.61%, +1.23%) 뒤 마지막 30분 반납해 종가 위치는 「중단 마감」(S&P 500 49, 나스닥 67). 러셀은 09:30 봉이 고점이고 이후 상승분을 지키지 못했다. 엔비디아는 09:30 봉 저점(시가 대비 -0.93%) 뒤 15:30 고점(+3.20%), 종가 +1.37%. 10:30 저점·오후 반등의 촉매를 지목한 보도는 찾지 못했다(확인된 재료 없음).

**시장 바깥 동인(출처)**:
- 연준: Axios는 경기 과열·높은 물가로 「다음 주 금리 인상이 유력」하며, 증시가 흔들려도 물가가 목표를 크게 웃돌아 '연준 풋' 여지가 좁다고 분석했다. SGH 매크로 팀 듀이는 1월·3월 인상을 막으려면 금융시장 하락이 훨씬 심각해야 한다고 봤다(Axios, 2026-11-30 16:55 UTC). 공개 텔레그램(insidertracking)은 FOMC를 12월 9일로 적었다. 웹 검색 요약도 FOMC 12월 8–9일, 11월 CPI 12월 10일 일정을 제시한다(날짜 출처는 2차 요약이므로 작성 시 FOMC 일자는 연준 캘린더로 표기 권장).
- 엔비디아·수출통제: 황 CEO가 화요일(12/1) 하원 외교위·중국위 비공개 질의, 목요일(12/3) 상원 은행위 공개 증언(CBS, 2026-11-30). 엔비디아는 해외 네오클라우드에 GPU 위치 확인(플릿 인텔리전스) 도구 의무화, 출하 후 현장 점검, 보안 고위직 신설 등 수출통제 준수 조치를 발표했다(공개 텔레그램 aethersemiconductor/27342, insidertracking/70592; CBS도 준수 프로그램 확대 언급). 국무부·국토안보부·USTR은 중국 내 사업 위험 공동 경고문을 냈다(PBS, 2026-11-30).
- AI 규제: 앤트로픽 아모데이가 AI 입법 5원칙 에세이, 다음 모델 사전학습을 1월로 연기; 앤트로픽 주가 약 16% 올라 상장 후 처음 100달러 회복(CNBC). 오픈AI도 유사 취지 블로그(TechCrunch).
- 관세: 11/26 발표된 14개 경제권 대상 301조 관세안에 대해 자유정의센터가 소송 검토, 시행은 빨라야 1월(CNBC).
- 전략가: 모건스탠리 마이크 윌슨이 반도체 조정 종료·경기민감주 반등을 주장하고 시게이트·GE 버노바·알파벳 등을 매수 추천 목록에 추가(공개 텔레그램 FastStockNewsUSA/24926 — 원문 미확인, 보도 인용으로만).
- 소비: 블랙프라이데이 온라인 매출 131억 달러(+11%, 어도비), 매스터카드 스펜딩펄스 자동차·주유 제외 소매 +5.8%; 사이버먼데이 150억 달러 이상 예상(PBS, NPR). NRF·매스터카드는 연휴 매출 증가분의 절반가량이 물가 효과라고 봤다(PBS).
- 아시아·유럽: 닛케이 +2.32%, 항셍 +0.92%, 상해 +1.89%(「이어감」); DAX -0.27%, FTSE -0.03%, 유로스톡스50 +0.05%(「보합」) (`session.global_close`). 중국 11월 제조업 PMI 49.4(전월 49.3), 비제조업 49.7(CNBC). 일본은행 우에다 총재는 2027 회계연도 말께 근원 인플레 3% 초과 가능성 언급, 12/18 인상(1.5%) 예상(CNBC).

## ② 채권·금리 맥락

**16:00 ET 컷(`yields`, naver 15:59 ET)**: 2년 4.749%(+4.1bp), 5년 4.765%(+1.9bp), 10년 4.934%(-0.2bp), 30년 5.311%(-1.4bp). 2s10s 18.5bp(`spread_2s10s_bp`, aligned true; 11/27 22.8bp), 5s30s 54.6bp. 1주 전(11/20, cnbc) 대비 2년 +11.5bp, 10년 +0.2bp, 30년 -0.5bp — 주간으로도 단기물만 올랐다. 전일 값(11/27)은 채권 14:00 ET 조기 마감 직전 13:59 ET라 기준 시각이 다르다(캡션 `yields_caption`).

**해석 재료**: 지표 발표가 없는 날 단기물이 오르고 장기물이 멈춘 베어 플래트닝. 단기물 쪽 근거로 Axios의 「다음 주 인상 유력」과 Investing.com(Bannockburn)의 「연준이 2027년 중반까지 두 차례 인상을 반영」 서술이 있다(Bannockburn, 2026-11-30 10:08 UTC). 단 **같은 날 FedWatch·OIS 확률은 확보하지 못했다** — 웹에서 11/25 이후 FedWatch 수치가 검색되지 않았다. 직전 글은 11/25 기사 기준 12월 인상 확률 약 98%를 인용했으므로, 오늘 2년물 상승을 「12월 인상 확률 상승」으로 쓰면 근거가 없다(이미 거의 반영). 남은 설명은 12월 이후 경로(1월 추가 인상) 재평가인데 이를 잴 시장 측정치가 없다.

**FRED 동일자(11/27, `yield_drivers`)**: 10년 명목 +9bp = 실질 +6bp + 기대인플레 +3bp(driver 실질금리), 5년 동일 구성. 5y5y 기대인플레 2.14%(+3bp). HY 스프레드 3.68%(-9bp), IG 0.97%(-2bp), 3개월 T-bill 4.17%, SOFR 3.98%(+3bp). 기간프리미엄 0.89%(11/20). 11/30 분해는 아직 없다 — 오늘 커브 모양 변화의 실질·인플레 몫은 알 수 없다.

**입찰(`auctions.json`)**: 오늘 입찰 없음. 직전 7년물(11/25) 응찰률 2.43(6회 평균 2.48), 간접 58.2%(평균 대비 -5.4%p) 「엇갈림」; 5년물(11/24) 2.37 「수요 강함」.

**FX**: 달러지수 104.43(+0.40%; 전일 13:00 ET 컷), EUR/USD 1.0887(-0.46%), USD/JPY 159.59(+0.01%), USD/KRW 1,325.44(-0.61%). Bannockburn은 11월 금리 하락에도 달러가 G10 대부분에 올해 고점을 경신했다고 짚고 유로 1.0880 부근을 기술적 되돌림 목표로 봤다(Investing.com).

**원자재**: WTI 82.58(-0.29%, CLF27), 브렌트 88.16(+1.02%, BZH27 — 3월물), 천연가스 3.392(-3.33%), 금 3,651.6(-0.63%). 주의: CNBC 기사의 브렌트 「1월 인도분 95.66달러」는 계약월이 달라 정본(3월물 88.16)과 직접 비교하지 않는다. CNBC는 WTI가 11월 약 21% 하락해 2020년 3월 이후 최대 월간 낙폭이라고 보도했다. OPEC+는 생산량 결정을 미뤘고(이라크 생산능력 평가 이견), 사우디 에너지장관은 OPEC 분열설을 부인(CNBC). 장중 WTI는 09:00 봉 고점(84.85) → 14:00 봉 저점(82.28), 시가 대비 -2.20%까지. 금은 09:00 봉 저점(시가 대비 -1.78%).

## ③ 메모리/DRAM 뉴스 (둘째 글 재료)

- 종가: 마이크론 690.46(+6.73%), 웨스턴디지털 321.63(+10.11%), 시게이트 563.59(+10.58%), 엔비디아 152.55(+1.37%); 삼성전자 191,700(+7.04%), SK하이닉스 1,237,000(+11.44%)(한국 11/30 종가). MLCC: 무라타 +5.76%, 삼성전기 +11.45%, 다이요유덴 +8.02%, 야게오 +8.43%.
- 11/30 당일 메모리·저장장치 상승의 직접 재료는 **웹에서 확인되지 않았다**. 배경으로 남는 것: 직전 세션(11/27) 연합뉴스 인용 WSJ의 메모리 공급난·장기 계약·선지급 보도(직전 글 인용), 모건스탠리 윌슨의 시게이트 매수 추천 목록 편입(텔레그램, 원문 미확인). 반대 재료: 트렌드포스 계약가격 상승 둔화 전망과 중국 업체 추격 우려가 개인투자자 논쟁으로 남아 있다(d_ticker/4263).
- 무라타: 상반기 데이터센터 매출 1,649억 엔(두 배 이상), 연간 가이던스 상향(Yahoo/GuruFocus, 11/24 기사 — 오늘 재료 아님).

## ④ AI 인프라 뉴스 (둘째 글 재료)

- 종가: 마벨 144.93(+3.12%), 코히런트 242.64(+8.42%), 루멘텀 550.74(+7.02%), GE 버노바 776.26(+5.57%), 버티브 187.74(+5.05%).
- 코어위브가 메타 계약용 GPU를 담보로 한 6년 만기 43억 달러 담보대출(기준금리+3.25%p) 투자자 모집(d_ticker/4276; insidertracking/70579). 코어사이언티픽 11억 2,500만 달러 브릿지 신용(SOFR+3.50%p)(d_ticker/4275). 자금 조달 비용이 AI 인프라 쟁점이라는 직전 글의 셋째 설명과 연결되는 재료이나 가격 영향은 측정하지 않았다.
- 루멘텀: 마벨 주식교환 인수 합의 뒤 딜 가치 대비 18.6% 할인이라는 국내 증권사 분석(kwusa/61831). 코히런트: 200억 달러 장기공급계약, 실적 발표 후에도 27% 하락했다는 평가(kwusa/61832).
- 엔비디아 수출 준수 조치·BIS 해외 데이터센터 라이선스 규정(TechTarget), 하원 에너지·상무위원장 11/18 서한(Just the News) — ①절 참조.
- 앤트로픽 사전학습 연기·호주 데이터센터 심사 보류(insidertracking/70579). 텍사스 환경품질위원회 데이터센터 인허가 심사 재개(d_ticker/4263).

## 움직인 종목의 이유 (movers.json groups — 등락률은 파일 값이 정본)

| id | 묶음 | 원인 | 출처 |
|---|---|---|---|
| g1 | Interactive Media & Services ↑ (GOOGL +7.35%, GOOG +7.10%; 지수 기여 상위·이상 등락) | 확인된 재료 없음. 웹에서 11/30 원인 보도를 찾지 못했다. 모건스탠리 윌슨의 매수 추천 목록에 알파벳이 포함됐다는 공개 텔레그램 요약이 있으나 원문·발표 시각을 확인하지 못해 원인으로 쓰지 않는다 | 검색 「Alphabet stock jumps November 30 2026 why」 무결과; FastStockNewsUSA/24926 |
| g2 | Technology Hardware ↓ (AAPL -1.27%; 지수 기여 하위) | 확인된 재료 없음 | 검색 무결과 |
| g3 | Systems Software ↓ (MSFT -1.15%; 지수 기여 하위) | 확인된 재료 없음 | 검색 무결과 |
| g4 | Semiconductors ↑ (MU +6.73%; 이상 등락) | 확인된 재료 없음(당일). 메모리·저장장치 동반 상승(STX +10.58%, WDC +10.11%)으로 업종 전반 움직임; 배경은 ③절 | 검색 무결과 |
| g5 | Biotechnology ↑ (MRNA +6.63%; 이상 등락) | 확인된 재료 없음 | 검색 「Moderna stock November 30 2026」 무결과 |

## ⑤ 경제지표 4축 표

Actual/Previous는 `econ_indicators.json`(FRED, 출처 'FRED'). Forecast는 최근 발표분만 웹으로 찾았으나 **확보 못함**(빈칸). 11/30 당일 새 발표 없음(`macro_metrics.headline_releases` = [], `new_releases` = []).

| 축 | 지표 | Actual | Forecast | Previous | 기준·발표 |
|---|---|---|---|---|---|
| Labor | Initial Jobless Claims | 189K | — | 202K | 주간 11/21(발표 11/25 무렵) |
| Labor | Initial Claims 4-wk MA | 196K | — | 197.5K | 11/21 |
| Labor | Continuing Claims | 1,697K | — | 1,792K | 11/14 |
| Labor | Nonfarm Payrolls (chg) | 165K | — | 60K | 2026-10 |
| Labor | Unemployment Rate | 4.1% | — | 4.2% | 2026-10 |
| Labor | Avg Hourly Earnings MoM | 0.37% | — | 0.26% | 2026-10 |
| Labor | JOLTS Job Openings | 7,523K | — | 7,190K | 2026-09 |
| Inflation | PCE Price Index YoY | 3.84% | — | 3.67% | 2026-10(발표 11/25) |
| Inflation | Core PCE YoY | 3.26% | — | 3.14% | 2026-10(발표 11/25) |
| Inflation | CPI MoM | 0.35% | — | 0.65% | 2026-10 |
| Inflation | Core CPI MoM | 0.30% | — | 0.33% | 2026-10 |
| Inflation | PPI Final Demand MoM | 0.35% | — | 1.41% | 2026-10 |
| Inflation | Michigan 1-Yr Infl. Exp | 4.7% | — | 4.6% | 2026-10 |
| Activity | Real GDP QoQ ann. | 4.3% | — | 2.2% | 2026 Q3(발표 11/25) |
| Activity | Industrial Production MoM | -0.43% | — | 0.60% | 2026-10 |
| Activity | Durable Goods MoM | 0.22% | — | 1.99% | 2026-10 |
| Activity | Housing Starts | 1,309K | — | 1,191K | 2026-10 |
| Activity | New Home Sales | 701K | — | 614K | 2026-10 |
| Activity | Existing Home Sales | 3.75M | — | 3.97M | 2026-10 |
| Activity | Construction Spending MoM | -1.85% | — | 1.98% | 2026-09 |
| Activity | Factory Orders MoM | 1.84% | — | 0.33% | 2026-09 |
| Activity | Trade Balance | -$105.05B | — | -$105.74B | 2026-09 |
| Activity | Philly Fed Mfg (해부만, 점수 밖) | 6.3 | — | 20.9 | 2026-11 |
| Consumption | Retail Sales MoM | 0.21% | — | 0.83% | 2026-10 |
| Consumption | Michigan Sentiment | 48.0 | — | 48.1 | 2026-10 |

비FRED 지표: 최근 7일 내 발표된 ISM·S&P Global·ADP·CB·NY Fed 건은 확인하지 못했다. ISM 제조업 10월 55.5(9월 54.5)는 textileworld.com 요약으로만 확인(11월 초 발표, 7일 밖 — 표 생략 가능). 11월 ISM 제조업은 12/1 발표 예정, 컨센서스 미확보.

**이번 주 일정(작성 시 출처 확인 필요분 포함)**: 12/1 ISM 제조업(가격지수 주목 — 키움 한지영, hedgecat0301/3014), 12/1 황 CEO 하원 비공개 질의, 12/3 황 상원 은행위 증언(CBS), 12/4 11월 고용보고서(직전 글·원장 기준 12/4 08:30 ET; 컨센서스는 11/27 텔레그램 요약의 90K가 유일 — 2차 출처), 12/9 FOMC(insidertracking; 웹 요약은 12/8–9).

## ⑥ 시장 해석·FedWatch

- Axios: 인상 유력, '연준 풋' 여지 좁음, 1·3월 추가 인상 가능성(팀 듀이) — 서사(narrative), 확률 아님.
- Investing.com/Bannockburn: 연준이 2027년 중반까지 두 차례 인상 반영, ECB 12월 인상 거의 확실 — 시장가격을 서술했으나 계측 도구·시각 미기재.
- 국내 증권사(kwusa/61829, 61834): 11월 고용지표가 12월 FOMC 인상 폭·긴축 경로의 핵심 재료; AI주 반등은 수출 규제 우려 완화와 IG 스프레드 축소가 함께 확인돼야 한다는 시각.
- **FedWatch 수치: 확보 못함.** 11/25 이후 CME FedWatch 확률을 웹에서 찾지 못했다. 12월 인상 확률·1월 추가 인상 확률의 11/30 값은 미확정.

## ⑦ 미확정 항목

1. 11/30 FedWatch/OIS 12월·1월 인상 확률(웹 미검색됨).
2. 11월 ISM 제조업(12/1), 11월 고용(12/4) 컨센서스 — 1차 출처 미확보(고용 90K는 2차 텔레그램 요약).
3. FOMC 일자 표기: 텔레그램 12/9, 웹 요약 12/8–9 — 연준 캘린더로 확정 필요(이틀 회의 결정일 12/9로 보이나 1차 출처 미확인).
4. 개별 종목 원인: GOOGL, AAPL, MSFT, MU·STX·WDC, MRNA 모두 미확인.
5. 10:30 ET 저점·15:30 고점 장중 촉매 미확인.
6. 11/30 실질금리·기대인플레 분해(FRED T-1, 11/27까지).
7. 블랙프라이데이·사이버먼데이 지표는 기관별 범위가 달라(어도비 온라인, 매스터카드 소매) 서로 비교하지 않는다.

(⑧ 신규 발표 해부: `headline_releases` 비어 있음 → 해당 없음. ⑨ 연준 이벤트 반응: `fed/events.json` events [] → 해당 없음.)

---

## 운용 판단 브리핑

**오늘의 넓은 그림**: 나스닥이 AI 하드웨어 안의 공급 제약 부품(메모리·저장장치·광통신)과 알파벳에 기대 1.45% 올랐지만, 애플·마이크로소프트가 내리고 방어 업종이 빠져 상승 폭이 좁았다(「소수가 끌어올림」). 채권은 지표 없는 날 2년물만 4.1bp 올라 2s10s가 4.3bp 평탄해졌다. 시장 국면(펀드보드)은 「단기 약세」 유지(11/16 이후 10세션, SPY 종가 732.92 < 50일선 756.63, > 200일선 731.27 — 가격 기준).

**질문 1 — AI 하드웨어 반등은 업종 재평가인가, 낙폭 큰 고베타의 되돌림인가 (판단 us-2026-11-23-ai-rebound-positioning-unwind-vs-uncertainty-removal, 리뷰 …-review3)**
- 관측: 11/23 대비 XLK -0.326%, S&P 500 +1.486%, 차이 -1.813%p(11/27 -2.207%p). 이틀 연속 XLK가 S&P 500을 앞섰다. 업종 안 분산이 크다: 저장장치 +10%대 대 MSFT·AAPL -1%대.
- 기대: 측정된 기대 없음(업종 포지션·옵션 자료 없음). 서사로는 모건스탠리 윌슨의 「반도체 조정 종료」(텔레그램 요약), 메모리 공급난·장기계약(WSJ, 11/27)이 있다.
- 해석과 대안: 되감기 판단은 기준(-3.44%p)에서 멀어지고 있다. 반대 설명(불확실성 제거 후 재평가)은 메모리·광통신 강세와 맞지만, 이들이 지난주 가장 크게 내린 종목이라 고베타 되돌림과도 같은 모양이다. 셋째 설명은 자금 조달 비용(코어위브 GPU 담보대출, HY -9bp) 완화다. 오늘 하루로 가려지지 않는다.
- 구분 관측: 12/3 황 상원 증언과 12/4 고용보고서 뒤에도 메모리·저장장치가 S&P 500을 앞서는지, 엔비디아만 규제 재료로 뒤처지는지. 판정은 12/4 종가 XLK-S&P 500 차이(±3.44%p).
- 운용 연결: 반도체·AI 하드웨어 유닛의 SPY 대비 3개월 상대수익률 -15.08%p(5일 전 대비 +2.33%p 개선), 25개 중 24위(`fund_board.units[semis]`). 금속 25위(-20.35%p). 상위는 필수소비재(1위, +12.25%p)·헬스케어·저변동성 — 그러나 오늘 필수소비재 -1.59%. 이틀 반등으로 업종 교체를 논할 근거는 없다: 새 아이디어 없음, 12/4 판정 대기. 표현 수단 비용(스프레드·롤)은 자료 없음.

**질문 2 — 단기물 주도 평탄화는 장기물 보험성 매수 판단의 대안 쪽 증거인가 (판단 us-2026-11-25-long-end-protection-bid-vs-hike-credibility, 리뷰 …-review2)**
- 관측: 10년물 11/25 4.862% → 11/30 4.934%, +7.2bp(지지 기준 +13.3bp에 6.1bp 부족). 같은 기간 S&P 500 +2.255%로 메커니즘 조건 충족. 오늘 10년 -0.2bp, 2년 +4.1bp(11/25 대비 +9.9bp), 2s10s 22.8→18.5bp.
- 기대: 서사만 있다(Axios 12월 인상 유력, Bannockburn 2027년 중반까지 2회). FedWatch/OIS 11/30 값 미확보 → 기대 격차 미상.
- 해석과 대안: 장기물 반등이 멈추고 단기물만 오른 모양은 대안(인상 경로에 따른 평탄화)에 가깝다. 다만 판정 변수는 10년물 수준이고 아직 지지 방향(+7.2bp)이다. 단기물 상승이 1월 추가 인상 재평가인지는 측정치가 없다.
- 촉매·시계: 12/1 ISM(가격지수), 12/3 16:00 ET 컷(판정), 12/4 08:30 ET 고용, 12/9 FOMC.
- 운용 연결: 원화 현금·단기채 슬리브에는 미국 단기물 상승이 직접 관련되나 KR 금리 전이는 KR 세션에서 본다. 장기물 방향 표현(10년물 선물·장기채 ETF)의 롤·캐리·스프레드 자료 없음 → 아이디어 없음.

**새 판단 등록: 0건** — 사유는 사이클 `no_candidate_reason`(같은 재료의 이중 시험 회피, 단기물 재평가를 측정할 FedWatch/OIS 부재, 개별 종목 원인 미확인).

**링크**: 사이클 `us-2026-11-30-daily-cycle`; 리뷰 `us-2026-11-30-ai-rebound-positioning-unwind-vs-uncertainty-removal-review3`, `us-2026-11-30-long-end-protection-bid-vs-hike-credibility-review2`; 정본 필드 `market_data.sectors.Technology`, `indices.S&P 500`, `yields.{2Y,10Y}`, `spread_2s10s_bp`, `session.participation`, `fund_board.units[semis]`; 증거 `research/us/evidence/`(아래 학습·복기 목록).

**독자 제약**: 실제 보유·유닛 비중·헤지·위험 한도 미제공 — 노출을 가정하지 않는다.

---

## 학습·복기

**1. 직전 질문** — 직전 글 `posts/2026-11-27.html`(2026-11-27, 요약 파일 `prev_post.html` commit 560008c). 사이클 `us-2026-11-27-daily-cycle`, 새 판단 없음. 열린 판단 둘:
- `us-2026-11-25-long-end-protection-bid-vs-hike-credibility`: 11/25 4.862% 대비 12/3 16:00 ET 컷 10년물 변화 ≥ +13.3bp 지지 / ≤ -13.3bp 약화(평탄화 대안) / 사이 보류; S&P 500 11/25→12/3 누적 < 0%면 메커니즘 판정 불가. 시험 2026-11-27 09:30 ET ~ 12/3 16:00 ET.
- `us-2026-11-23-ai-rebound-positioning-unwind-vs-uncertainty-removal`: 11/23 종가 대비 12/4 종가 XLK 누적 − S&P 500 누적 ≤ -3.44%p 지지 / ≥ +3.44%p 약화 / 사이 판정 불가; 같은 기간 10년물 +20bp 이상이면 메커니즘 판정 불가. 시험 11/24 09:30 ET ~ 12/4 16:00 ET.

**2. 오늘의 중요 질문** — ②·운용 판단 브리핑 질문 2: 지표 없는 날 2년물 +4.1bp, 10년물 -0.2bp의 베어 플래트닝. 가설: 12/9 FOMC를 앞둔 정책 경로(12월 이후) 재평가. 대안: 연휴 뒤 단기물 포지션 재구축 등 비정책 요인 — 근거 자료 없음(만들지 않는다). 구분 증거: 같은 날 FedWatch/SOFR 선물 1월 회의 확률 변화(미확보), 12/1 ISM 가격지수와 12/4 고용에 대한 2년물 반응.

**3. 계산(정본 입력, 실행 확인)**
- 입력: `data/history/market.jsonl`(= `market_data.json` 11/30 행), 종가 단위 지수 포인트·ETF 달러, 국채 % (16:00 ET 컷, 11/27 = 13:59 ET).
- 명령:
```
python3 -c "
import json
r={json.loads(l)['report_date']:json.loads(l) for l in open('data/history/market.jsonl')}
s=lambda d:r[d]['indices']['S&P 500']; x=lambda d:r[d]['sectors']['Technology']; y=lambda d,t:r[d]['yields'][t]
a=(x('2026-11-30')/x('2026-11-23')-1)*100; b=(s('2026-11-30')/s('2026-11-23')-1)*100
print(round(a,3),round(b,3),round(a-b,3))
print(round((y('2026-11-30','10Y')-y('2026-11-25','10Y'))*100,1), round((s('2026-11-30')/s('2026-11-25')-1)*100,3))
print(round((y('2026-11-30','10Y')-y('2026-11-30','2Y'))*100,1), round((y('2026-11-27','10Y')-y('2026-11-27','2Y'))*100,1))
print(round((y('2026-11-30','2Y')-y('2026-11-25','2Y'))*100,1))"
```
- 값·결과:
  - XLK 162.38(11/23)→161.85(11/30) = -0.326%; S&P 500 7,237.17→7,344.73 = +1.486%; 차이 **-1.813%p**(11/27 -2.207%p).
  - 10년물 4.862%(11/25 16:00 ET)→4.934%(11/30 15:59 ET) = **+7.2bp**; S&P 500 7,182.78(11/25)→7,344.73 = **+2.255%**.
  - 10년물 4.924%(11/23)→4.934% = +1.0bp(+20bp 조건과 거리 멂).
  - 2s10s = (10Y − 2Y) × 100: 11/30 4.934 − 4.749 = **18.5bp**(`spread_2s10s_bp` 18.5와 일치), 11/27 4.936 − 4.708 = 22.8bp → **-4.3bp**.
  - 2년물 4.650%(11/25)→4.749% = **+9.9bp**.
- 정렬 확인: 모두 같은 원천의 일간 행, 국채는 cut_1600_et basis(11/27만 조기 마감 시각). XLK·S&P 500 모두 Yahoo 종가.

**4. 다음 시험**
- 12/1(화) 10:00 ET ISM 제조업 가격지수 발표 뒤 16:00 ET 컷 2년물·2s10s: 2년물이 더 오르고 2s10s가 더 평탄해지면 정책 재평가 설명 쪽(질문 2), 10년물이 함께 오르면 11/25 판단 지지 방향. ISM 발표 시각은 통상 10:00 ET(이번 회차 1차 출처 미확인).
- 12/3(목) 16:00 ET 컷 10년물 = 11/25 판단 판정. 같은 날 황 상원 은행위 증언(CBS).
- 12/4(금) 종가 XLK−S&P 500 = 11/23 판단 판정; 08:30 ET 11월 고용보고서.

**연구 원장**
- 사이클: `us-2026-11-30-daily-cycle` (candidate_ids [], reviewed_ids 2건, unresolved [])
- 리뷰: `us-2026-11-30-ai-rebound-positioning-unwind-vs-uncertainty-removal-review3`(direction/mechanism undecidable, open), `us-2026-11-30-long-end-protection-bid-vs-hike-credibility-review2`(undecidable/undecidable, open)
- 열린 판단: `us-2026-11-23-ai-rebound-positioning-unwind-vs-uncertainty-removal`(마감 12/4 16:00 ET), `us-2026-11-25-long-end-protection-bid-vs-hike-credibility`(마감 12/3 16:00 ET)
- 증거(`research/us/evidence/`, 이번 사이클에서 추가):
  - 11e6a8712d1b5d3294d6784476f912aeaee59c792657a003f2f6216f3203c254 (market_data)
  - 80b189be539bb0280f220a8302ff606997551b2cd1587baba75a452768583f77 (history)
  - cf2a2222e82fc300264f254807ecf48e7e3f00e53c9bb892116bcd2c132045ef (intraday)
  - 19478962f70cdd7054ca3c429bc47ea516b418362fb51822c55fc0f7e3245d07 (movers)
  - 7933fb9f7fea306cd67b49efdf0c3b8681db97dedefe06f88ba772fd5c35964a (news)
  - 6ee71b5bc2a0e74bad56d6315f0034a3ce3440b4e7d71e84779bb1c84da16827 (telegram)
  - be38ffa4beac5776bb04982600ecedfaef43157d7cf8483780b80aee3fb22d7f (web_session)

---

출처(웹): [Nasdaq/Motley Fool — Micron bounce](https://www.nasdaq.com/articles/why-micron-stock-bounced-back-today) · [Motley Fool 2026-11-09 Alphabet TPU](https://fool.com/investing/2026/11/09/why-alphabet-stock-was-moving-higher-today) · [TechTarget — BIS chip rule](https://www.techtarget.com/news/new-chip-rules-target-nvidia-access-in-china/874838/) · [Just the News — House E&C letter](https://justthenews.com/government/congress/house-commerce-committee-requests-briefings-lutnick-nvidia-interim-ceo-export) · [Textile World — ISM October](https://www.textileworld.com/?p=112051) · [FactSet — October payrolls preview](https://insight.factset.com/total-nonfarm-payrolls-for-october-2026-are-projected-to-rise-by-65000) · [FXStreet 2026-09-30 (stale FedWatch)](https://www.fxstreet.com/analysis/the-feds-october-hike-shrinks-with-the-inflation-it-was-built-on-202609301815). 수집 뉴스: [Axios](https://www.axios.com/2026/11/30/ai-fed-rates-monetary-policy) · [CBS](https://www.cbsnews.com/news/nvidia-jensen-huang-closed-door-testimony-house-committees/) · [CNBC 원유](https://www.cnbc.com/2026/11/30/oil-prices-brent-wti-opec-iran-war.html) · [Investing.com/Bannockburn](https://www.investing.com/analysis/us-dollar-strength-defies-falling-yields-as-global-markets-brace-for-rate-hikes-200692529) · [CNBC Anthropic](https://www.cnbc.com/2026/11/30/anthropic-delays-ai-model-pretraining-january.html) · [CNBC 301조 소송](https://www.cnbc.com/2026/11/30/trump-tariffs-lawsuit-section-301.html).
