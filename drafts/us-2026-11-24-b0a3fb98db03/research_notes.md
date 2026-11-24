# research_notes — US 모닝브리프 2026-11-24 (화) 세션

- 데이터 기준: 주식·ETF·섹터 = 2026-11-24 종가(Yahoo, `market_data.json`, run 45495207208-1, complete=true, missing=[]). 국채 = 2026-11-24 16:00 ET 컷(네이버 15:59 ET 스탬프, `basis: cut_1600_et`; 전일·1주 전도 같은 규칙). FX·원자재 = 16:00 ET 컷(`close_1600_et`). FRED 실질금리·BEI·스프레드(`yield_drivers`) = 2026-11-23(T-1), 기간프리미엄 = 2026-11-20.
- `yield_curve.png` 는 커밋 파일 그대로 사용(오늘 vs 1주 전 2026-11-17, 4개 만기 모두 week_ago 있음).
- 시세 재수집 없음. 아래 수치는 모두 워크스페이스의 커밋 파일 또는 출처를 단 웹·뉴스 요약에서 왔다. 웹 페이지 본문 열기(WebFetch)는 이 세션 네트워크에서 finance.yahoo.com·mlq.ai 가 차단돼, 웹 근거는 검색 결과 요약 수준이다.

---

## ① 시황 동인 (장중 스윙 포함)

**한 줄**: 황 CEO 복귀 이튿날 AI 하드웨어가 되밀렸다. 나스닥 -1.48%, S&P 500 -0.50%, XLK -3.26%, 엔비디아 -5.86% 인데 다우 +0.85%(50,018.70, 5만 회복), 러셀 2000 +0.57%, 헬스케어 +2.95%, 필수소비재 +1.66% — 지수 아래에서 업종이 크게 갈렸다.

- 지수(정본): 나스닥 23,733.54(-1.478%), S&P 500 7,201.09(-0.499%), 다우 50,018.70(+0.854%), 러셀 2000 2,684.94(+0.572%), S&P 500 성장(IVW) -1.495% vs 가치(IVE) +0.523% → 성장-가치 -2.02%p.
- 섹터(정본 1D): 헬스케어 +2.95, 필수소비재 +1.66, 부동산 +1.31, 에너지 +0.97, 금융 +0.83, 커뮤니케이션 +0.82, 경기소비재 +0.68, 소재 +0.54, 유틸리티 +0.18, 산업재 -0.53, 기술 -3.26. 11개 중 10개 상승, 기술만 크게 하락. 기술 1M -14.27%, 1W -3.78%(`sector_performance`).
- `price_context.moves` 밴드: S&P 500 미미(-0.39배), 나스닥 보통(-0.85배), 러셀 미미, VIX 미미(-0.26pt), **DXY 큼(-1.6배)**, **금 큼(-1.52배)**, WTI 보통, 10Y·30Y 미미 → `data-cause` 대상은 DXY·금(아래 ②·⑦ 참조, 원인 미확인).
- **장중 궤적(30분봉 `intraday.json`)** — 하락은 개장 갭에 몰렸다:
  - 나스닥: 시가 23,726.54 = 전일 종가(24,089.56) 대비 **-1.51% 갭**. 10:00 고가 23,878.87(시가 대비 +0.64%), 11:00 저가 23,458.35(시가 대비 -1.13%), 종가 23,735.68 → **시가→종가 +0.04%**.
  - S&P 500: 시가 7,172.33(전일 대비 **-0.90% 갭**), 저가 09:30 7,138.93(-0.47%), 고가 13:00 7,237.17(+0.90%, 전일 종가 수준까지 회복), 종가 7,202.45 → 시가→종가 +0.42%.
  - 러셀 2000: 09:30 저가 후 14:00 고가(+1.34%), 장중 내내 상승.
  - 엔비디아: 시가 159.76(전일 대비 -3.2% 갭), 11:30 저가 150.50(시가 대비 -5.80%, 전일 종가 대비 -8.8%), 종가 155.47 → 오전 추가 하락 후 오후 일부 회복. (Motley Fool 정오 기사 "Nvidia Drops 9%" 와 장중 저점이 일치. AP 일부 판본의 -7.6% 는 장중 수치로 보이며 종가 정본은 -5.86%.)
- 개장 전 상황(Telegram FastStockNewsUSA/24794, 13:40 UTC): 나스닥 100 선물 -2.2%, S&P 500 선물 -1.2%, 엔비디아 개장 전 -5% 안팎. 골드만삭스는 황 복귀가 엔비디아 상승을 이끌지 않는다는 시각. HPE 는 실적이 예상을 웃돌았지만 클라우드·AI 부문 마진 하락을 경고해 개장 전 -10%. 미국이 엔비디아 스캔들 중심의 메가스피드와 알리바바 싱가포르 자회사를 블랙리스트에 올렸다는 내용도 같은 요약에 있다 — **웹에서는 확인 못 함**(11월 중순 보도는 상무부가 Entity List 지정을 미루고 있다는 내용; fourweekmba / edgex). 쓰려면 「텔레그램 요약에 따르면」 수준으로만, 가능하면 빼는 편이 안전.
- 마감 해석(보도):
  - AP(BNN Bloomberg·CBC·Local10·Stuff 게재): 하루짜리 급등이 꺼지며 AI주가 시장을 끌어내렸고 AI 밖 종목은 버텼다. 엔비디아는 전날 31.5% 급등 뒤 하락. 콜레트 크레스 임시 CEO 는 CFO 로 복귀했고, 황을 겨냥한 외국 정보기관 공작 보도에 대한 독립위원회 조사가 이어진다. 앤스로픽은 약 6.5% 내려 83달러 아래로, **공모가를 밑돌았다**. (AP 가 S&P 500 을 「9거래일 중 8번째 하락」이라 쓴 부분은 정본 행과 대조하지 않았다 — 쓰지 말 것.)
  - MLQ.ai(CNBC 지수 자료 인용): 필라델피아 반도체지수 -7.88%. 전날 급등 뒤 칩·AI 주 차익 실현, 산업재·헬스케어·우량주로 자금 이동이라는 설명. 나스닥 하락이 전날 상승분의 약 4분의 1을 지웠다.
  - CNBC(21:52 UTC, `news/2026-11-24.json`): 황 복귀가 엔비디아의 네오클라우드 「순환 금융」 지원 지속 가능성을 키워 AI 부채 시장 불안이 커졌다. 코어위브 주가 -13%, 2031년 만기 9.75% 채권 수익률 17% 초과, 5년 CDS 8.5% 올라 1,200bp 초과. 오라클·메타·아마존 CDS 도 언급.
- 실적·기업 재료:
  - **아날로그 디바이시스(ADI, -17.37%)**: 07:00 ET FQ4 FY2026 발표. 조정 EPS 4.06달러·매출 43.7억 달러로 예상(3.89달러·43.2억 달러) 상회, 연간 매출 +38% 152억 달러. 그러나 FQ1 2027 가이던스 매출 44억 달러·EPS 3.82달러, **조정 영업이익률 50.5%(FQ4 52.3%)** 로 하향, 소비자 매출 -10~-15%, 자동차 한 자릿수 초반 감소 전망(PRNewswire/TradingView, Investing.com 콜 요약, cryptobriefing). Telegram insidertracking/70150 은 다음 분기 마진 둔화·재고 증가·생산능력 병목·데이터센터 쏠림을 단기 리스크로 요약.
  - **HPE(-16.31%)**: 실적 상회에도 클라우드·AI 마진 하락 경고(Telegram FastStockNewsUSA/24794 만; 웹 확인 못 함). Trefis(11/18)는 FQ4 발표가 11/23 예정이었다고 적었다.
  - **델(-11.83%)**: 장중 하락 원인 보도 확인 못 함. 장 마감 뒤 FQ3 FY2027 발표 — 매출 549억 달러, 조정 EPS 9.45달러로 예상 상회, AI 최적화 서버 매출 220억 달러(+291%), AI 수주잔고 1,323억 달러, 연간 매출 가이던스 2,020억 달러로 상향, 시간외 +1%(Telegram insidertracking/70148, 21:10 UTC). 시간외 가격은 정본이 아니다.
  - **사노피-인스메드**: 사노피가 인스메드를 410억 달러(주당 175달러 현금)에 인수 합의, 인스메드 +14.1% 170.15달러 — 2023년 화이자-씨젠 이후 제약 최대 거래(CNBC 21:07 UTC). 헬스케어 강세의 한 재료이나 XLV +2.95% 전체를 설명하는지는 미확인.
- 정책·정치 배경(웹서치 최소, 수집 요약 기준): WSJ — 트럼프 행정부가 중국 등 수십 개국 관세 인상안을 준비, 이번 주 발표 가능(Telegram aethersemiconductor/27212, 13:27 UTC). 캐나다-미 국방부 메모 마찰(Guardian), 호주 디지털 주의의무법(ABC) — 시장 연결 약함.
- 아시아·유럽(정본 `session.global_close`): 닛케이 +3.91%(58,644.63; 11/23 미국 반등 반영, 일본 11/23 휴장 뒤 첫날), 항셍 -0.73%, 상해 +0.27%; DAX -1.26%, FTSE100 -0.13%, 유로스톡스50 -1.16%. 한국: 삼성전자 +6.70%, SK하이닉스 +6.73%(KRX 11/24, 미국 11/24 하락 전 세션). 무라타 +14.89%(상반기 데이터센터 매출 두 배·전망 상향, Yahoo Finance) 등 MLCC 급등.

## 움직인 종목의 이유 (`movers.json` groups — 등락률은 파일 값이 정본)

- **g1 반도체(하락; NVDA -5.86, MU -11.01, AMD -8.86, INTC -8.15, ADI -17.37, MRVL -9.10, TXN -11.25, MPWR -10.77, NXPI -6.50)**: ADI 는 FQ1 영업이익률 가이던스 하향(52.3%→50.5%)과 소비자·자동차 매출 감소 전망(PRNewswire/TradingView; Investing.com). 묶음 전체로는 전날 급등 뒤 칩·AI 주 차익 실현(AP; MLQ.ai, SOX -7.88%). TXN·MPWR·NXPI 등 아날로그 동반 하락은 ADI 가이던스와 시점이 겹치나 직접 연결 보도는 확인 못 함. MU 개별 재료는 확인된 재료 없음.
- **g2 기술 하드웨어(상승; AAPL +1.43)**: 확인된 재료 없음.
- **g3 제약(상승; LLY +3.15)**: LLY 개별 재료는 확인된 재료 없음. 같은 업종 사노피-인스메드 410억 달러 인수 합의(CNBC)가 있었다 — LLY 와의 연결은 미확인.
- **g4 기술 하드웨어·저장장치(하락; SNDK -17.42, DELL -11.83, WDC -7.84, HPE -16.31, STX -7.23)**: HPE 는 클라우드·AI 마진 하락 경고(Telegram FastStockNewsUSA/24794). 나머지(SNDK·DELL·WDC·STX)는 확인된 재료 없음 — AI 하드웨어 전반의 차익 실현 보도(AP·MLQ.ai) 범위 안.
- **g5 반도체 장비(하락; LRCX -6.48, AMAT -6.66, KLAC -8.36)**: 확인된 재료 없음(반도체 전반 하락 보도 범위).

## ② 채권·금리 맥락

- 16:00 ET 컷(정본): 2Y 4.689%(+1.7bp), 5Y 4.735%(-0.2bp), 10Y 4.926%(+0.2bp), 30Y 5.308%(+1.5bp). 2s10s 23.7bp(전일 25.2bp → -1.5bp, `spread_2s10s_bp`, aligned), 5s30s 57.3bp. 1주 전(11/17) 대비 2Y -10.4bp, 5Y -17.1bp, 10Y -17.9bp, 30Y -15.2bp — 주간으로는 강세 평탄화가 아닌 전 구간 하락, 장기물 하락폭이 더 컸다.
- 주식이 AI 업종 중심으로 빠졌지만 국채는 거의 움직이지 않았다 — 10Y 밴드 「미미」(0.04배). 안전자산 매수 신호는 없었다. 보도도 엇갈린다(CBC 10Y 4.93% 상승, Stuff 4.91% 하락 — 장중 시점 차이로 보임, 정본은 +0.2bp).
- **5년물 입찰(13:00 ET, `auctions.json`)**: 700억 달러, 낙찰 4.719%, 응찰배율 2.37배(직전 6회 평균 2.31배), 간접 54.3%(평균 61.9%, -7.6%p), 직접 36.7%(평균 25.4%), 딜러 9.0%(평균 12.6%) → 수집기 판정 「수요 강함」. WI 금리 자료가 없어 테일은 못 잰다. 2년 FRN 재발행(280억 달러)은 응찰배율 2.87배(평균 3.11배), 딜러 38.6%(+5.5%p) → 「수요 약함」.
- FRED T-1(11/23) 분해(`yield_drivers.decomposition`): 10Y 명목 0bp = 실질 +2bp, BEI -2bp; 5Y 명목 +3bp = 실질 +6bp, BEI -3bp(실질금리 주도). 5일: 10Y 명목 -20bp = 실질 -13, BEI -7. 이 분해는 11/23 창이며 11/24 충격의 설명이 아니다. HY 스프레드 3.63%(11/23, 1일 -13bp, 5일 +29bp), IG 0.97%(1일 -1bp, 5일 +7bp). 3개월 T-bill 4.18%, SOFR 3.92%.
- 연준 경로(보도): CME FedWatch 12월 25bp 인상 확률 97.5%(Fortune, 11/24 14:59 UTC, 애크먼 기사). 앞서 10월 CPI 뒤에는 25bp 89%·50bp 11%(mpamag, 12월 8~9일 회의, 월러 25bp 지지). 애폴로 슬록은 2%로 되돌리려면 약 2.75%p 추가 인상이 필요하다고 추정, 도이체·골드만은 내년 초까지 추가 인상 전망(Fortune). 윌리엄스 뉴욕 연은 총재는 추가 인상 가능성을 배제하지 않았다(11/23 장 마감 뒤 발언, CNBC 21:02 UTC 11/23; Telegram FastStockNewsUSA/24794 재언급). **전 거래일 FedWatch 같은 측정치는 이 노트에 없다 — 변화폭을 쓰지 말 것.**
- 달러: DXY 103.82(-0.50%, 밴드 큼), EUR/USD 1.0969(+0.59%), USD/JPY 159.24(+0.19%), USD/KRW 1,341.88(+0.00%). **DXY 하락 원인 보도 확인 못 함**(검색 결과는 다른 날짜뿐). 금리(2Y +1.7bp)와 FedWatch(인상 거의 확정) 어느 쪽도 달러 약세를 설명하지 않는다 — 원인 미확인으로 둔다.

## ③ 메모리/DRAM 뉴스 (둘째 글 재료)

- 정본: 마이크론 629.79(-11.01%), 웨스턴디지털 273.95(-7.84%), 씨게이트 482.48(-7.23%), 샌디스크 77.95(-17.42%, movers), 엔비디아 155.38(-5.86%). 삼성전자 189,400원(+6.70%), SK하이닉스 1,158,000원(+6.73%) — KRX 11/24 세션(미국 11/23 반등 반영).
- 11/24 메모리 개별 재료: 확인된 재료 없음(웹 검색 결과는 6월·11월 13일 등 다른 날짜). 11/13 샌디스크 하락 기사(Motley Fool)는 AI 지출 둔화 우려를 들었다 — 오늘 원인으로 쓰지 말 것.
- 배경(Telegram): hedgecat0301/3010 — 반등을 단기 호재로 보면서도 AI 투자 수익성·데이터센터 규제·메모리 다운사이클 우려 잔존. kwusa/61803(키움, 05:54 UTC) — 11월 3주 SOX -17.1% 대비 S&P 500 12개월 선행 EPS +2.7%, 빅5 자사주 매입 3분기 44억 달러(과거 분기 206억~480억 달러), 반도체 ETF 유입의 약 70% 가 3배 레버리지 ETF → 수급 공백이 낙폭을 키웠다는 진단. 12월 FOMC·1월 말 AI 실적을 확인 지점으로 제시.
- JP모건(닌텐도 노트, aethersemiconductor/27207): 메모리 가격 상승으로 FY2027 하드웨어 영업이익 약 2,200억 엔 감소 추정 — 메모리 가격 강세의 수요 측 비용 사례.
- MLCC: 무라타 +14.89%(5,400엔, 상반기 데이터센터 매출 1,649억 엔으로 두 배 이상, 연간 전망 상향 — Yahoo Finance), 삼성전기 +10.28%, 다이요유덴 +11.10%, 야교 +10.0%.

## ④ AI 인프라 뉴스 (둘째 글 재료)

- 정본: 마벨 131.57(-9.10%), 코히런트 196.24(-9.07%), 루멘텀 487.12(-10.52%), GE 버노바 720.65(-4.77%), 버티브 173.82(-6.72%). 개별 재료 확인 못 함 — AI 하드웨어 전반 차익 실현 보도 범위.
- AI 금융: CNBC — 코어위브 -13%, 채권 수익률 17% 초과, CDS 1,200bp 초과(위 ①). JP모건(Telegram d_ticker/4233): 데이터센터·GPU 프로젝트 부채 비중(LTC) 2026년 70~95% → 2027년 이후 약 60%, 2027년 지분성 자금 5,500억 달러 전망; 빅5 2027년 OCF +2,560억 달러 대비 CAPEX +4,660억 달러(1.8배).
- 스페이스X 컴퓨팅 임대: 앤스로픽 월 약 31억 달러, 구글 월 8억 달러, 90일 통보 해지 가능(aethersemiconductor/27193).
- 델 AI 서버 매출 220억 달러(+291%), AI 수주잔고 1,323억 달러(장 마감 뒤, insidertracking/70148) — AI 서버 수요 지속 신호. 같은 날 HPE 는 AI 마진 경고 — 수요와 마진의 엇갈림.
- 앤스로픽 공모가 하회(AP). 세레브라스 CEO 인터뷰(Fortune) — 시장 재료 약함.

## ⑤ 경제지표 4축 표

Actual/Previous/기준월 = `econ_indicators.json`(FRED 확정치). Forecast·발표일은 최근 발표분만 웹. 오래된 기준월 지표는 Forecast 비움, 발표일은 기준월로 갈음. 이날(11/24) FRED 신규 발표는 없다(`macro_metrics.new_releases` = [], `headline_releases` = []).

| 축 | 지표 | Actual | Forecast | Previous | 기준월 / 발표일 | 출처 |
|---|---|---|---|---|---|---|
| Labor | Initial Jobless Claims | 203,000 | 197,000(Reuters 조사; Newsquawk 같음) | 202,000(수정) | 11/14 주 / 11/19 발표 | FRED; 예상 Newsquawk |
| Labor | Initial Claims 4-wk MA | 197,750 | — | 195,750 | 11/14 주 / 11/19 | FRED |
| Labor | Continuing Jobless Claims | 1,763,000 | 미확인 | 1,693,000 | 11/07 주 / 11/19 | FRED (+70,000, 2024년 1월 이후 최대 증가 — 보도) |
| Labor | Nonfarm Payrolls (chg) | 165K | — | 60K | 2026-10 | FRED |
| Labor | Unemployment Rate | 4.1% | — | 4.2% | 2026-10 | FRED |
| Labor | Avg Hourly Earnings MoM | 0.37% | — | 0.26% | 2026-10 | FRED |
| Labor | JOLTS Job Openings | 7,523K | — | 7,190K | 2026-09 | FRED |
| Activity | Real GDP QoQ (ann.) | 3.4% | — | 2.2% | 2026 Q3(ref 2026-07) | FRED |
| Activity | Industrial Production MoM | -0.43% | — | 0.60% | 2026-10 | FRED |
| Activity | Durable Goods Orders MoM | 1.91% | — | 0.14% | 2026-09 | FRED |
| Activity | Factory Orders MoM | 1.84% | — | 0.33% | 2026-09 | FRED |
| Activity | Construction Spending MoM | -1.85% | — | 1.98% | 2026-09 | FRED |
| Activity | Housing Starts | 1,309K | — | 1,191K | 2026-10 | FRED |
| Activity | New Home Sales | 676K | — | 680K | 2026-09 | FRED |
| Activity | Existing Home Sales | 3.75M | — | 3.97M | 2026-10 | FRED |
| Activity | Trade Balance | -$105.05B | — | -$105.74B | 2026-09 | FRED |
| Activity (해부만, 점수 밖) | Philly Fed Manufacturing | 6.3 | 20.0(investingLive·Newsquawk) | 20.9 | 2026-11 / 11/19 발표 | FRED; 예상 investingLive |
| Consumption | Retail Sales MoM | 0.21% | — | 0.83% | 2026-10 | FRED |
| Consumption | Michigan Consumer Sentiment | 48.0 | — | 48.1 | 2026-10 | FRED |
| Consumption (비FRED) | **CB Consumer Confidence** | **103.3** | **92.2**(다우존스) | 91.9(10월, CNBC 「+11.4pt」 에서 역산 — 수정 여부 미확인) | 2026-11 / **11/24 10:00 ET 발표** | CNBC 18:34 UTC (콘퍼런스보드 원문 미도달) |
| Inflation | CPI MoM | 0.35% | — | 0.65% | 2026-10 | FRED |
| Inflation | Core CPI MoM | 0.30% | — | 0.33% | 2026-10 | FRED |
| Inflation | PPI Final Demand MoM | 0.35% | — | 1.41% | 2026-10 | FRED |
| Inflation | PCE Price Index YoY | 3.65% | — | 3.44% | 2026-09 | FRED |
| Inflation | Core PCE YoY | 3.12% | — | 3.03% | 2026-09 | FRED |
| Inflation | Michigan 1-Yr Inflation Exp | 4.7% | — | 4.6% | 2026-10 | FRED |

- CB 세부(CNBC): 12개월 기대 인플레 5.7%(2개월 연속 하락), 일자리 풍부 30.8%·구하기 어려움 18.4%(격차 12.4%p). 중간선거 뒤 민주당 지지층·무당파 신뢰 개선.
- CPI YoY·Core CPI YoY 는 `releases/index.json` 에 `no_value`(2025-10 값 결측) — 표에 넣지 않았다.
- `macro_metrics`: growth_score 0.067, inflation_score 0.722, book_state ok.
- 예정: 11/25(수) 08:30 ET — PCE 물가·GDP·신규 실업수당(추수감사절 주 수요일 발표)·내구재(Telegram insidertracking/70154 및 기존 가설 기록). 11/26 휴장, 11/27 조기 폐장. 12/8~9 FOMC(mpamag).

## ⑥ 시장 해석·FedWatch

- 12월 25bp 인상: FedWatch 97.5%(Fortune 11/24). 인상은 거의 가격에 들어가 있어 11/25 PCE·GDP 의 여지는 12월 폭(25 vs 50bp)과 1월 이후 경로에 있다 — 해석, 측정치 아님. 50bp 확률의 11/24 값은 확보 못 함.
- 애크먼(Fortune): 워시 연준이 2% 목표 고수로 계속 올리면 침체 가능, 3% 물가가 현실적. 채권시장 여파로 금융여건 이미 긴축.
- 「조용한 연준」 비판(Telegram FastStockNewsUSA/24766, 레빈 칼럼): 워시의 성명 약 130단어, 기자회견 40분 미만; 10월 첫 인상 뒤 월러·윌리엄스가 인상 폭을 공개 논쟁 → 개별 위원 발언·의사록 비중↑, 회의별 불확실성↑.
- 씨티·골드만: 증시 급락기에 5년물이 상대 강세를 보인 과거 사례로 해당 구간 강세 전망(Telegram lim_econ/2141, 11/23 22:39 UTC — 블룸버그 요약). 11/24 5년물 입찰 응찰배율 2.37배는 이와 모순되지 않지만 하루로 판단 불가.
- 신규 실업수당(11/19): 신규 203K(예상 197K), 계속 1,763K(+70K) — 「예상 밖 증가」(Dow Jones/Morningstar 제목). 11/25 발표가 11/19 가설의 결론 자료.

## ⑦ 미확정 항목

1. DXY -0.50%(밴드 큼)·금 -2.31%(밴드 큼, 07:30 ET 고가 3,651.4 → 15:30 ET 저가 3,545.4, 30분봉) 원인 — 11/24 날짜 보도 없음. `data-cause` 는 「원인 보도 미확인」 으로 쓰고 추정하지 않는다. (금 하락이 달러 약세와 같은 날이라 달러 경로로는 설명되지 않는다는 관찰까지만 가능.)
2. 메가스피드·알리바바 싱가포르 자회사 블랙리스트 — Telegram 요약만, 웹 미확인(오히려 상무부 지정 지연 보도가 있음).
3. HPE 실적·마진 경고 수치 — Telegram 요약만.
4. 마이크론 -11%, 샌디스크 -17%, 델 -11.8%, LLY +3.15%, AAPL +1.43% 의 개별 원인 — 미확인.
5. 5년물 입찰 테일 — WI 자료 없음.
6. CB 소비자신뢰 10월 수정치 — CNBC 의 +11.4pt 로 역산한 91.9 만 있음. 원문(콘퍼런스보드) 미도달.
7. FedWatch 전일 대비 변화, 50bp 확률 — 미확보.
8. 계속 실업수당(11/7 주) 컨센서스 — 미확인.
9. AP 「S&P 500 9거래일 중 8번째 하락」 — 정본 대조 안 함, 사용 금지 권고.

## ⑧ 신규 발표 해부

`macro_metrics.json` `headline_releases` = [] (이날 새 발표문 없음) → 해당 없음. `releases/index.json` status complete, releases []. (CB 소비자신뢰는 비FRED 지표라 표 한 줄만 — STEP 2-5b 규정.)

## ⑨ 연준 이벤트 반응

`fed/events.json` 에 `fresh: true` 이벤트 없음(11/18 의사록 tier 2, 11/16 워시 연설 tier 1 모두 fresh=false) → 해당 없음.

---

## 운용 판단 브리핑

### 오늘의 커버리지 요약과 자료 공백
- 세션: AI 하드웨어 반락(XLK -3.26%, SOX -7.88% 보도, ADI·HPE·SNDK 두 자릿수 하락) vs 비AI 강세(다우 +0.85%, 헬스케어 +2.95%, 10개 섹터 상승). 지수 하락은 개장 갭에서 나왔고 장중에는 나스닥 보합, S&P 500 +0.42%(시가→종가). 국채 거의 보합(10Y +0.2bp), 5년물 입찰 무난, 달러 -0.50%, 금 -2.31%, 브렌트 +1.92%, 천연가스 +4.69%.
- 공백: 위 ⑦. 특히 달러·금 원인, 옵션·포지션 측정치(CTA·딜러 감마 등) 없음, FedWatch 전일값 없음.

### 핵심 질문 1 — 11/23 반등은 포지션 되감기였는가, 불확실성 제거였는가 (가설 `us-2026-11-23-ai-rebound-positioning-unwind-vs-uncertainty-removal`, 리뷰 `us-2026-11-24-ai-rebound-positioning-unwind-vs-uncertainty-removal-review1`)
- 관측: 첫 세션 XLK-S&P 500 차이 **-2.759%p**(11/23 종가 기준, 판정 구간 ±3.44%p 안, 지지 쪽에 가까움). 10Y 16:00 ET 컷 +0.2bp(+20bp 조건과 거리). 하락은 갭(나스닥 -1.51%), 장중 회복.
- 기대 근거: 시장 가격이 어느 설명을 반영했는지 측정치 없음 → **기대 차이는 unknown**. 보도 내러티브는 「차익 실현」(AP·MLQ.ai)과 「황 복귀가 상승을 이끌지 않는다」(골드만, Telegram).
- 해석: 되감기 설명 쪽으로 기우는 첫 관측. 하락이 개장 갭에 몰리고 장중엔 회복한 모양은 강제 매도보다 오버나이트 재평가에 가깝다는 정도까지만 말할 수 있다.
- 대안: 이날 하락의 상당 부분은 **개별 실적 마진 재료**(ADI 영업이익률 가이던스 52.3%→50.5%, HPE AI 마진 경고)와 **AI 부채 신용 불안**(코어위브 CDS 1,200bp 초과)이라는, 두 설명 어느 쪽에도 속하지 않는 제3의 재료다. 이 재료가 기술 업종 상대 약세를 만들었다면 12/4 결과가 「되감기 지지」로 나와도 원인은 실적·신용 쪽이다. 리뷰에 「메커니즘 판단에 쓰지 않고 기록」으로 남겼다(기존 기준은 고치지 않음).
- 촉매·시계: 11/25 PCE·GDP, 11/26 휴장·11/27 조기 폐장(얇은 거래), 12/3 황 상원 증언, 12/4 엔비디아 10-Q·AI 인프라 관세 발효, WSJ 보도 관세안(이번 주 가능).
- 반증: 12/4 종가 차이 +3.44%p 이상 → 불확실성 제거 쪽. 그 사이 → 판정 보류. 10Y 누적 +20bp 이상 → 원인 판단 안 함.
- 투자 활용(조건부): 기술·반도체 테마의 가격 근거는 이날 약해졌다(1M -14.27%, XLK 는 11/23 상승폭(149.01→162.38)의 약 40%를 11/24 하루에 반납(162.38→157.09)). 새 아이디어 없음 — 판정 구간 안이고 연휴 유동성이라 하루 값으로 결론을 당기지 않는다. 헬스케어 강세는 M&A(사노피-인스메드)라는 개별 재료가 섞여 있어 방어주 회전으로 일반화할 근거가 부족하다. 표현 수단(XLK/SOXX vs SPY 상대) 비용은 차입·옵션 자료가 없어 따질 수 없다. 독자의 보유·한도는 주어지지 않았다.

### 핵심 질문 2 — 2년물은 왜 주식 회복에도 되돌지 않는가, 11/25 지표가 무엇을 가르는가 (가설 `us-2026-11-20-front-end-flight-to-quality-vs-hike-path-repricing`, 리뷰 `…-review2`; 가설 `us-2026-11-19-continuing-claims-michigan-transitory-vs-broadening`, unresolved)
- 관측: 16:00 ET 컷 2Y 11/20 4.634% → 11/24 4.689%(+5.5bp) vs S&P 500 +4.207%. 5년물 입찰 응찰배율 2.37배(평균 2.31배), 딜러 9.0%.
- 기대 근거: FedWatch 12월 25bp 인상 97.5%(Fortune, 11/24) — 시장 가격 측정치(선물 기반)이지 서베이가 아니다. 전일 대비 변화는 모름.
- 해석: 12월 인상이 거의 확정이라 2년물은 안전자산 수요가 빠져도 크게 오를 여지가 적고, 주식 회복분만큼 되돌지 않았다. 견해(안전자산 수요 소멸로 되돌림) 신호는 약하다.
- 대안: 2년물 하락분이 인상 경로 축소(12월 이후 덜 올림)로 남아 있다. 11/25 PCE 가 높게 나와도 2년물이 크게 안 오르면 이 대안 쪽.
- 촉매·시계: 11/25 08:30 ET PCE·GDP·실업수당(계속 청구 11/14 주 — 11/19 가설 결론). 11/25 판정은 17:05 ET 종가가 정본에 없으면 사전 규칙대로 판정 불가로 닫힌다 — 거의 확실히 그렇게 될 것이라는 점을 작성 담당에 미리 알린다(국채 기준 시각 변경 탓이지 결과 탓이 아님).
- 원화 현금·단기채 관점: USD/KRW 1,341.88(보합), 미국 2년물은 12월 인상을 반영한 채 4.69% 부근. 단기 금리를 정책 경로 변화로 읽을 새 근거는 없다.

### 이전 판단 변화
- `us-2026-11-17-nvidia-earnings-relief-vs-governance-margin` **결론(closed, 방향·메커니즘 판정 불가)** — 리뷰 `us-2026-11-24-nvidia-earnings-relief-vs-governance-margin-review5`. 11/17→11/24 엔비디아 -0.051%, S&P 500 -1.900%, 차이 +1.848%p(±6.21%p 안). 11/23 하루 기준 초과는 실적이 아니라 이사회 결정 때문이었고 이튿날 되돌려졌다.
- 신규 가설: **0건**(사유는 cycle `no_candidate_reason`: 중심 질문이 11/23 가설 시험 구간과 겹침; 달러·금은 원인 보도 없음; AI 신용 경로는 정본 시계열 없음; ADI·HPE 는 종목 선정 범위 밖).
- CYCLE ID: **`us-2026-11-24-daily-cycle`** (reviewed_ids: review5 / review2 / review1, unresolved: 11/19 계속 청구).

### 정본 필드 링크
- `market_data.json`: indices.*, sectors.*, memory.*, ai_infra.*, fx.DXY, commodities.Gold, yields.{2Y,5Y,10Y,30Y}(cut_1600_et), spread_2s10s_bp=23.7, price_context.moves(DXY·Gold 큼), sector_performance.Technology.1M=-14.27.
- `intraday.json`: Nasdaq / S&P 500 / Nvidia open·low·high·close.
- `movers.json` g1~g5. `auctions.json` today[nominal-5y], today[frn-2y].
- 증거 사본: `.research-drafts/us/2026-11-24/`(market_data, history, intraday, movers, auctions, news, telegram, web_session.txt) → 원장 evidence/ 에 해시 사본.

---

## 학습·복기

### 1. 직전 질문 (prev_post 요약 파일: `posts/2026-11-23.html`, 2026-11-23, commit 67d749c)
- 학습 질문: 황 복귀일의 AI 하드웨어 급반등은 지난주 쏠린 매도 포지션의 되감기인가(가설 `us-2026-11-23-ai-rebound-positioning-unwind-vs-uncertainty-removal`).
- 원래 시험 조건: 11/23 종가 대비 12/4 종가의 XLK 누적 - S&P 500 누적 ≤ -3.44%p 지지, ≥ +3.44%p 약화, 사이 보류; 10Y 16:00 ET 누적 +20bp 이상이면 원인 판단 안 함. 마감 12/4 16:00 ET.
- 그 밖에 직전 글이 유지한 열린 판단: 11/17 엔비디아(11/24 결론), 11/20 2년물(11/25 결론), 11/19 계속 청구(11/25 08:30 ET).
- 직전 글 전략 코멘트의 조건: 11/20 조건(금리 안 오르는데 XLK 가 3%p 이상 되돌리면 수정)은 장기물 기준으로만 충족 — 이미 11/23 글에서 처리.

### 2. 오늘의 재료 질문
- 관측: XLK -3.26% / S&P 500 -0.50% / 다우 +0.85%, 하락은 갭(나스닥 시가→종가 +0.04%).
- 가설: 11/23 반등의 일부 되감기(포지션 설명 쪽).
- 대안: 개별 실적 마진(ADI·HPE)과 AI 신용 불안이라는 별도 재료.
- 구별 증거: 12/4 까지 마진·신용 재료가 없는 날에도 XLK 상대 약세가 이어지는지(포지션 쪽) vs 실적·신용 뉴스가 있는 날에만 약세가 몰리는지(재료 쪽). 이 구별은 원장 기준에 넣지 않았다 — 기준은 고치지 않는다.
- 원인 미확인 항목(달러·금)은 그대로 「미확인」.

### 3. 계산 (Python, 정본 입력)
- 입력: `data/history/market.jsonl`(커밋 67d749c) 행 2026-11-17 / 11-20 / 11-23 / 11-24; `intraday.json`.
- 명령: `python3 - <<EOF` 로 rows[report_date] 읽고 `(끝/시작-1)*100`.
- 결과:
  - 11/17→11/24: 엔비디아 155.4600672→155.3800049 = -0.051%; S&P 500 7,340.5298→7,201.0898 = -1.900%; 차이 **+1.848%p**; XLK 163.26→157.09 = -3.779%.
  - 11/23→11/24: XLK 162.3800049→157.0899963 = -3.258%; S&P 500 7,237.1699→7,201.0898 = -0.499%; 차이 **-2.759%p**; 10Y(cut_1600_et) 4.924→4.926 = +0.2bp.
  - 11/20→11/24: 2Y(cut_1600 하위행 4.634 → 11/24 4.689) = **+5.5bp**; S&P 500 6,910.3901→7,201.0898 = +4.207%.
  - 장중: 나스닥 갭 = 23,726.539/24,089.561 - 1 = -1.507%, 시가→종가 = 23,735.682/23,726.539 - 1 = +0.039%; S&P 500 갭 -0.896%, 시가→종가 +0.420%; 엔비디아 저가 150.50/165.05 - 1 = -8.816%.
  - 2s10s = (4.926 - 4.689) × 100 = 23.7bp; 전일 (4.924 - 4.672) × 100 = 25.2bp; 변화 = +0.2 - 1.7 = -1.5bp. 1주 변화: 2Y -10.4bp, 10Y -17.9bp(11/17 cnbc 같은 규칙 값).
- 날짜·정의 확인: 주식은 같은 Yahoo 일간 종가, 국채는 모두 16:00 ET 컷(11/20 은 `cut_1600` 하위 행을 써서 기준 일치). 11/20 2Y 가설 기준(17:05 ET 종가 4.613%)과는 기준이 다르다 — 판정에 섞지 않는다.

### 4. 다음 시험
- 11/25 08:30 ET(DOL): 11/14 주 계절조정 계속 청구의 전주 수정치 대비 변화 ≤ -17,150 → 11/19 가설 지지, ≥ +17,150 → 약화; 미시간 비계절조정 계속 청구 49,750건 초과면 원인 판단 안 함.
- 11/25 종가: 2Y 가설 결론 — 17:05 ET 종가가 정본에 없으면 판정 불가로 닫힘(사전 규칙).
- 12/4 16:00 ET: XLK - S&P 500 누적(11/23 기준) ±3.44%p.
- 출처·관측 시각: 위 각 항목 및 `web_session.txt`(2026-11-24 21:55~22:05 UTC 수집).

---

### Sources
- [AP via BNN Bloomberg — Drops for Nvidia, Anthropic and other AI stocks drag the US market back down](https://www.bnnbloomberg.ca/investing/market-outlook/2026/11/24/tech-stocks-wane-a-day-after-a-huang-rally-as-anthropic-tumbles-below-its-initial-offering-price/)
- [AP via CBC](https://www.cbc.ca/news/business/stock-market-latest-nvidia-anthropic-ai-stocks-9.7434596) · [AP via Stuff](https://www.stuff.co.nz/business/361063274/nvidia-anthropic-and-other-ai-stocks-get-back-tumbling-and-drag-us-market-lower)
- [Yahoo Finance live, Nov 24](https://finance.yahoo.com/markets/live/stock-market-today-tuesday-november-24-dow-sp-500-nasdaq-chip-stocks-nvidia-140629923.html) · [MLQ.ai close](https://mlq.ai/news/nasdaq-falls-15-as-nvidia-drops-59-and-chip-stocks-slide-dow-rises-09-and-anthropic-closes-below-its-ipo-price/) · [Motley Fool midday](https://www.fool.com/coverage/stock-market-today/2026/11/24/stock-market-midday-nov-24-nvidia-drops-9-as-wall-street-s-historic-ai-rally-loses-momentum/)
- [ADI FQ4 FY2026 release (TradingView/PRNewswire)](https://www.tradingview.com/news/prnewswire:5b96f62b37030:0-analog-devices-reports-record-fourth-quarter-and-fiscal-2026-financial-results/) · [Investing.com ADI call](https://ca.investing.com/news/stock-market-news/earnings-call-transcript-analog-devices-beats-q4-2026-estimates-shares-slide-93CH-4978795) · [cryptobriefing ADI](https://cryptobriefing.com/analog-devices-earnings-q4-fiscal-2026-2026-11/)
- [Fortune — Ackman / FedWatch 97.5%](https://fortune.com/2026/11/24/bill-ackman-recession-inflation-federal-reserve-target/) · [mpamag — Dec hike odds](https://www.mpamag.com/us/mortgage-industry/industry-trends/fed-rate-hike-odds-hit-100-as-waller-floats-bigger-december-move/596880)
- [CNBC — Consumer confidence Nov](https://www.cnbc.com/2026/11/24/consumer-confidence-november-election-midterm.html) · [CNBC — AI debt markets](https://www.cnbc.com/2026/11/24/nvidia-jensen-huang-ai-credit-markets.html) · [CNBC — Sanofi/Insmed](https://www.cnbc.com/2026/11/24/insmed-sanofi-deal-stock-pharma.html)
- [Newsquawk — claims 203K vs 197K](https://www.newsquawk.com/headlines/us-initial-jobless-claims-nov14-2030k-vs-exp-197k-prev-2020k) · [investingLive — Philly Fed 6.3 vs 20.0](https://investinglive.com/news/us-november-philly-fed-vs-20-0-expected/)
- [fourweekmba — Megaspeed](https://fourweekmba.com/ai-what-we-know-about-megaspeed-the-nvidia-buyer-in-the-probe/) · [edgex — Commerce stalls blacklisting](https://pro.edgex.exchange/en-US/news/article/commerce-stalls-blacklisting-megaspeed-nvidia-chips) · [Trefis — HPE](https://www.trefis.com/stock/hpe/articles/626230/what-has-the-market-missed-in-hewlett-packard-enterprise-stocks-drop/2026-11-18)
- 수집 파일: `news/2026-11-24.json`(CNBC·Fortune·TechCrunch·Guardian·ABC 요약), `data/telegram/2026-11-24.json`(FastStockNewsUSA/24794, 24766; insidertracking/70148, 70150, 70154; aethersemiconductor/27193, 27207, 27212; d_ticker/4233; kwusa/61803; lim_econ/2141; hedgecat0301/3010)
