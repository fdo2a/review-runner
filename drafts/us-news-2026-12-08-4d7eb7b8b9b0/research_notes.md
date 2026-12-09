# research_notes — US 모닝브리프 2026-12-08 (화) 세션

작성: brief-data-collector (리서치 전용 재실행 — 시세 파일은 Actions 수집본 그대로, 재수집·덮어쓰기 없음)
데이터 기준일: 주식·업종·종목 2026-12-08 종가 / 국채 2026-12-08 16:00 ET 컷(naver, `yields.*.basis = cut_1600_et`) / FX·원자재 16:00 ET 컷 / FRED 대조 금리 2026-12-07(T-1)
`market_data.json` complete=true, missing=[]. `yield_curve.png` 워크스페이스에 있음(Actions 생성본).
웹 접근 한계: WebFetch 가 yahoo·cnbc·aa.com.tr·investinglive 호스트에서 차단됐다(ENOTFOUND). 아래 웹 출처는 **WebSearch 결과 발췌**이고 원문 기사를 열지 못했다. 발췌 전문은 연구 근거 `.research-drafts/us/2026-12-08/web_search.md`(원장 증거 sha256 bef6e852…)에 보존.

---

## ① 시황 동인 (장중 스윙 포함)

**한 줄:** FOMC 첫날, 기술주 안에서 AI 하드웨어 → 소프트웨어·보안으로 회전하며 3대 지수가 반등했다. 엔비디아는 5거래일 연속 하락, 소형주는 하락.

- 종가(정본 `market_data.json`): S&P 500 +0.48%(7,257.08), 나스닥 +0.84%(24,026.11), 다우 +0.63%(50,738.80), 러셀 2000 −0.32%. 성장(IVW) +0.65% vs 가치(IVE) +0.19%. VIX 21.83(−1.43pt). 모든 지수 변동 밴드 `미미`(price_context) — `data-cause` 대상 자산 없음(USD/JPY·USD/KRW 만 `보통`).
- 업종: 커뮤니케이션서비스 +1.69%, 기술 +1.48% 상위 / 소재 −1.14%, 유틸리티 −1.00%, 필수소비재 −0.51% 하위.
- 동인(웹 발췌): 여러 마감 요약이 "소프트웨어가 반도체 약세를 상쇄", "기술주 안의 회전(AI 하드웨어 → 소프트웨어·사이버보안)", "AI 논쟁의 해소가 아니라 소프트웨어·보안·케이블주가 만든 안도 반등"으로 정리했다(bbntimes "S&P 500 Rises to 7,257.08 as Software Offsets Chip Weakness on Day One of Fed Meeting"; theconnectmoney "Chip Stocks Fall, Software Rises…"; tldrdailynews "Stocks Rebound as Cybersecurity Shares Surge Ahead of Fed Rate Decision"; Yahoo Finance 라이브 블로그 제목 "Dow, S&P 500, Nasdaq rebound as software stocks climb, with Fed in focus"). 다우는 3거래일 연속 하락을 끊었다고 보도된다(vistapglobal 마감 요약).
- 보안주 재료: NSA 가 12월 2~3일 국가안보 시스템 운영 기관에 양자내성암호(PQC) 전환을 서두르라고 권고한 뒤 보안주가 이번 주에도 다시 매수됐다고 보도된다(gurufocus, unusualwhales, fxleaders 발췌). 텔레그램 요약: 웨드부시가 12/2 NSA·CISA·ONCD 성명 뒤 보안 8종 목표가 상향(aethersemiconductor/27569), UBS 는 사이버 보안 지출 2026년 2,400억 → 2029년 3,230억 달러 전망, 번스타인은 경쟁 심화로 지출 증가가 이익 증가로 곧장 이어지지 않는다고 반론(FastStockNewsUSA/25206).
- AI 하드웨어: 엔비디아 −0.77%(129.86) — 5거래일 연속 하락, 5일 누적 약 17% 하락으로 보도(heygotrade, biggo 발췌). 마이크론 −1.91%, 코히런트 −3.54%. 반면 버티브 +2.33%, GE 버노바 +1.11%, 루멘텀 +0.89%, 시게이트 +0.82%. 엔비디아 밖 8종 같은 비중 −0.04%(아래 ⑦·학습 계산).
- 엔비디아 관련 뉴스(당일): 미 법무부가 엔비디아 칩 탑재 서버를 중국으로 우회 반출한 혐의로 메가스피드 관련 중국 국적자 샤오 등을 추가 기소(Al Jazeera 2026-12-08 18:20Z; 텔레그램 insidertracking/71252). CNBC 보도 인용 — 엔비디아 서버 공급업체들이 강화된 수출 규제(11/19 시행)를 피하려 미국 내 데이터센터 주문을 우선 처리 검토(FastStockNewsUSA/25200). 10-Q 는 12b-25 연장으로 12/9(수)까지 제출 예정, 검색 시점까지 제출 보도 없음(247wallst 12/5, bloombergtax 발췌).
- OpenAI: CFO 사라 프라이어가 웰스파고 TMT 콘퍼런스에서 자체 반도체를 2027년 최우선 투자 과제로 제시(d_ticker/4360). WSJ 보도 인용 — 11월 ARR 500억 달러로 2개월 전과 같고 내부 4분기 목표보다 20% 낮음(d_ticker/4361). AI 공급망에 대한 수요 의구심 서술의 재료 — 주가 영향은 확인 안 됨.
- **장중 궤적**(`intraday.json`, 30분봉): S&P 500 시가 7,235.29 → 11:00 저점 7,204.89(시가 대비 −0.42%) → 마감 7,256.78(시가 위). 나스닥 시가 23,884.72 → 11:00 저점(−0.33%) → 마감 24,019.49. 러셀 2000 은 11:00 저점(−0.95%) 뒤에도 시가 아래 마감. 엔비디아는 09:30 고점 132.93(+1.25%) → 11:00 저점 128.75(−1.93%) → 129.72 마감, 반등에 끼지 못했다. **11:00 저점의 촉매는 찾지 못했다**(검색 결과 없음) — 원인 서술 금지.
- 기타 매크로·정치: 금요일 23:59 ET 연방정부 자금 소진 앞 셧다운 회피 협상(존슨 하원의장 3/19까지 임시예산안 + 연간 지출법안 2건 vs 튠 상원 대표 대형 패키지), 칼시 토요일 셧다운 확률 25.2%(CNBC 21:38Z). 트럼프, 셧다운 시 해외 주둔군 철수·우크라이나 지원 중단 위협(CNBC 13:12Z). 베선트 재무장관 이란 원유 운송 네트워크 신규 제재(Investing.com 14:13Z).
- 장 마감 뒤: 룰루레몬 3분기 매출 −9%(23.4억 달러), 연간 가이던스 하향·신발 사업 철수, 시간외 −7% 보도(CNBC, insidertracking/71243). 에어로바이론먼트 가이던스 상향, 시간외 +12% 보도(insidertracking/71244). 블루오리진 100억 달러 이상 시리즈 A(기업가치 1,400억 달러 이상, 아마존·엔비디아·OpenAI 참여, Fox Business).
- **출처 상충:** aa.com.tr 발췌는 12/8 S&P 500 −1.20%(7,209.54)로 적었으나 전일 종가와 맞지 않고 다른 다수 출처·정본과 어긋난다 — 날짜 오류로 보고 쓰지 않는다.

## ② 채권·금리 맥락

- 16:00 ET 컷(정본): 2Y 4.826%(+3.0bp), 5Y 4.861%(+2.9bp), 10Y 5.02%(+2.0bp), 30Y 5.384%(+2.0bp). 2s10s 19.4bp(전일 대비 1.0bp 축소 = 10Y 변화 − 2Y 변화), 5s30s 52.3bp. 1주 전 대비 전 구간 하락(2Y 4.845→4.826, 10Y 5.06→5.02, 30Y 5.419→5.384).
- 10년물 재발행 입찰(정본 `auctions.json`): 390억 달러, 낙찰 금리 4.977%, 응찰률 2.64(직전 6회 평균 2.60), 간접 73.4%(평균 76.2%), 직접 22.6%(16.7%), 딜러 4.0%(7.1%) → `demand_ko` 수요 강함. 테일은 정본에 WI 원천이 없어 계산 안 됨(`tail_status: no_wi_source`). 웹 발췌는 WI 4.986% 대비 낙찰 4.977%로 "in line/solid"라 적었다(helious.io, fxbrokertrust) — **2차 출처 값이라 본문 수치로 쓰지 않는다.**
- 해석(웹 발췌): "강한 입찰 수요에도 국채 금리가 올랐다 — 트레이더가 수요일 결정을 넘겨 보지 않으려 했다"(vistapglobal 마감 요약). 원인 단정은 금지, 결정 전 경계라는 서술만 출처 붙여 사용.
- 연방기금 선물(`macro_lens.json`, 12/8 관측): 12/9 회의 뒤 내재 4.1436%(목표 범위 중간 3.875% 대비 +26.86bp → 25bp 인상 반영), 1/27 회의 뒤 4.315%(+44.0bp, 12/7 과 같은 수준), 3개월 뒤 월물 +53.0bp, 6개월 뒤 월물 +78.5bp(12/7 76bp). 2Y − 실효금리 93.6bp. MOVE 93.51(전 94.25).
- 기관 서술: ING Rates Spark(12/8) — 25bp 인상 + 2027 점도표에 인상 점 하나 추가 예상, 시장은 2027년 두 번 인상 반영 → 점도표가 시장보다 낮을 공산, 점 추가 시 채권 약세·없으면 목요일 CPI 앞 강세. 연준의 레포 유동성 공급을 들어 국채 매입(월 50억 달러 정도) 언급(news 파일 요약). Fortune(12/8): 로이터 설문 93명 전원 25bp 인상, 약 60% 가 12월 뒤 추가 인상 예상. 모간스탠리 자산운용은 추가 인상이 두 번에 그칠 것으로 보고 듀레이션을 중립으로 올렸다(블룸버그 인용, 텔레그램 lim_econ/2158).
- 일정: FOMC 결정·SEP 12/9 14:00 ET, 워시 의장 기자회견 14:30 ET(PBS). 11월 CPI 12/10(목) 08:30 ET(ING "목요일 CPI", insidertracking/71245 "같은 날 저녁(KST)"). 브로드컴 FQ4 실적 12/9 장 마감 뒤(회사 IR 공지 2026-11-09).

## ③ 메모리/DRAM 뉴스 (둘째 글 재료)

- 정본: 마이크론 −1.91%(665.15), 웨스턴디지털 −0.10%, 시게이트 +0.82%, 삼성전자 +0.81%, SK하이닉스 +2.92%(KRX 12/8 종가).
- 번스타인(마크 리, 12/7): 마이크론 시장수익률(Market-Perform)로 하향·목표가 1,300 → 760달러. NAND 가격 6개월, DRAM 가격 12개월 안 정점 뒤 2028년 정상화 전망. 삼성전자·SK하이닉스는 Outperform 유지하되 목표가 인하 — 삼성 44만 → 23만 원(서울경제 12/8). **SK하이닉스 목표가는 출처 상충**: 웹 발췌 270만 → 160만 원 vs 텔레그램 d_ticker/4358 125.3만 원 — 미확정, 쓰지 않거나 상충 명기.
- 반대 시각: 골드만삭스 12/3 마이크론 매수 상향(목표가 1,100달러, 웹 발췌). JP모건 — 10월 WSTS 반도체 매출 전년비 +144%, 메모리 증가율이 로직보다 높고 업사이클 정점 신호 없음(aethersemiconductor/27556).
- 마이크론 다음 실적 12/17 예정(IBTimes 발췌, 회사 공지 미확인).

## ④ AI 인프라 뉴스 (둘째 글 재료)

- 정본: 마벨 +0.05%, 코히런트 −3.54%, 루멘텀 +0.89%, GE 버노바 +1.11%, 버티브 +2.33%.
- 마벨: 매트 머피 CEO 가 12/8 CNBC "Mad Money"에서 약 1,150억 달러 규모 루멘텀 인수(루멘텀 1주당 마벨 4.5주, 2027 완료 목표)를 옹호. 10/28 인수 보도 이후 마벨 −42%, 루멘텀 −39%로 보도(CNBC 12/8 발췌). 루멘텀 가격은 교환비율로 마벨에 묶인다는 해설(12/7 발췌).
- 코히런트·GE 버노바·버티브: 12/8 고유 재료 찾지 못함.
- 일본 정부, 2035회계연도까지 AI 데이터센터 20GW 이상 추가 확보 성장 전략 — 전력 확보가 최대 병목(FastStockNewsUSA/25203).
- 블룸버그 인텔리전스의 네오클라우드 설비투자 하향은 수요 감소보다 자금 조달 비용·인허가 지연 같은 공급 제약 때문이라는 해석(hedgecat0301/3022, 필자 의견).

## 움직인 종목의 이유 (movers.json groups)

등락률은 `movers.json` 값이 정본이다.
- **g1 시스템 소프트웨어 ↑ (마이크로소프트 +3.99%, 포티넷 +9.6%)**: 포티넷 — 회사 공시·실적·가이던스 없이 NSA 양자내성암호 전환 권고(12/2~3) 이후 보안주 매수의 연장으로 보도, 한 달 상승률 53.6%(unusualwhales 12/8, gurufocus, startupfortune 발췌). 마이크로소프트 — **회사 고유 재료 확인 안 됨**. 하드웨어에서 구독·서비스로 AI 를 수익화할 기업으로의 회전이라는 시장 서술만 있다(bbntimes·longbridge 발췌).
- **g2 기술 하드웨어 ↑ (애플 +1.31%)**: 확인된 재료 없음.
- **g3 인터랙티브 미디어 ↓ (알파벳 C −1.38%, A −1.11%)**: 확인된 재료 없음.
- **g4 광고 ↑ (앱러빈 +11.4%)**: 스티펠이 매수·목표가 550달러로 커버리지 개시. 같은 날 컬퍼 리서치가 공매도 포지션과 "가짜 스토어프런트" 의혹을 공개했으나 주가는 올랐다(gurufocus, Benzinga 발췌; 공매도 측 주장은 사실 확인 안 됨).
- **g5 통신장비 ↑ (시스코 +5.76%)**: NSA 양자내성암호 권고에 따른 네트워크 보안 교체 수요 기대, AI 매출 전망 90억 달러 상향 서술, Splunk SecOps AWS 출시(fxleaders 12/9, stocksdownunder 발췌). 특정 주문과 연결한 출처는 없다는 분석도 있다(tradingkey).

## ⑤ 당일 경제지표 발표

`macro_lens.json` `scheduled_releases` = ["trade-balance"] 한 건. 민간 설문(ISM·S&P Global·컨퍼런스보드·ADP·뉴욕 연은) 일정 없음.

| 지표 | 기준월 | 실제 | 전월(수정) | 컨센서스 | 발표 |
|---|---|---|---|---|---|
| 무역수지(상품·서비스) | 2026-10 | −1,203억 달러 (−120.27, FRED BOPGSTB) | −1,045억 달러 (−104.53) | −1,194억 달러(로이터 설문, investing.com 발췌) / −1,190억 달러(Seeking Alpha·다우존스 발췌) | 2026-12-08 08:30 ET, Census·BEA |

- 실제가 컨센서스보다 약 9억~13억 달러 큰 적자 — "예상보다 소폭 확대". 수입 4,516억 달러는 사상 최대로 보도(Reuters 발췌).
- 참고: 앞서 나온 10월 **속보 상품수지**(Census 기준)는 −1,495억 달러로 보도(bgov 발췌) — 이번 국제수지 기준 상품수지 −1,503억 달러와 **기준이 다르다**(속보 vs 확정, Census vs BOP 기준). 수정폭으로 쓰지 않는다.

## ⑥ 시장 해석·FedWatch

- CME FedWatch: 12/4 고용보고서 뒤 12월 25bp 인상 94.6%·50bp 5.4%(CME 영상 2026-12-04 발췌), 12/7 "최소 25bp 인상 100%"(mitrade 12/7 발췌). **12/8 판독치는 찾지 못했다.** FedWatch 확률과 선물 내재 금리(②)는 같은 원천(연방기금 선물)이지만 다른 측정 — 같은 날 값끼리만 비교.
- 해석: 25bp 인상은 사실상 완전 반영. 쟁점은 2027년 경로 — 시장은 2027년 두 번 인상 반영(ING), 설문은 약 60% 가 추가 인상(로이터/Fortune), 모간스탠리 자산운용은 추가 두 번에 그칠 것(텔레그램). 연준 내부 모형도 물가 원인(공급 vs 수요)에 합의하지 못했다는 아폴로 슬록의 지적(Fortune).
- 무역 적자 확대에 대한 해석: 수입 급증이 AI 인프라 부품(컴퓨터 부속품·반도체·통신장비) 중심이라 4분기 성장률에서 순수출이 감점 요인이 될 수 있다는 분석(Seeking Alpha 발췌) vs 수입은 GDP 에 직접 영향이 없고 판매 자료에 포함된 수입분을 상쇄할 뿐이라는 반론(Investing.com 칼럼, news 파일). 시장 반응과의 연결은 확인 안 됨(장 전 08:30 발표, 30분봉 정규장 데이터만 있음).

## ⑦ 미확정 항목

1. 장중 11:00 ET 저점의 촉매 — 검색으로 찾지 못함. 원인 서술 금지.
2. 마이크로소프트(+3.99%)·애플·알파벳의 회사 고유 재료 — 확인 안 됨.
3. FedWatch 12/8 판독치 — 없음(12/4·12/7 값만).
4. 10년물 입찰 테일 — 정본에 WI 원천 없음. 2차 출처의 WI 4.986% 는 쓰지 않는다.
5. SK하이닉스 번스타인 목표가 — 출처 상충(160만 원 vs 125.3만 원).
6. 엔비디아 10-Q 제출 여부 — 12/9 기한, 검색 시점 미제출 보도 없음.
7. 원문 기사 미열람 — 웹 출처는 모두 검색 발췌(WebFetch 차단). 회사·기관 원문 확인이 필요한 인용은 출처를 "보도된다"로만 단다.
8. aa.com.tr 의 12/8 지수 하락 기사 — 날짜 오류로 판단, 미사용.

## ⑧ 신규 발표 해부

### 무역수지 — U.S. International Trade in Goods and Services, October 2026 (Census·BEA)
- 원문: `releases/trade-balance.txt` (index.json report_date 2026-12-08, status complete, ok:true, verified, impersonate=safari). URL https://www.census.gov/foreign-trade/Press-Release/current_press_release/ft900.pdf · Release CB 26-196, BEA 26-53, 2026-12-08 08:30 EST.
- 헤드라인: 상품·서비스 적자 1,203억 달러, 9월 수정치 1,045억 달러에서 157억 달러 확대. 수출 3,314억 달러(+91억), 수입 4,516억 달러(+248억). (수출·수입·상품수지는 `components` 에서 FRED·원문 일치 확인됨.)
- 원문 세부(인용):
  - "The October increase in the goods and services deficit reflected an increase in the goods deficit of $14.6 billion to $150.3 billion and a decrease in the services surplus of $1.2 billion to $30.0 billion." → 확대분 대부분이 상품.
  - 수입 증가의 중심은 자본재: "Capital goods increased $14.5 billion. o Computer accessories increased $6.8 billion. o Semiconductors increased $2.2 billion. o Telecommunications equipment increased $1.5 billion." + 전기기기 +13억, 컴퓨터 +13억. 상품 수입 증가 230억 달러 중 자본재가 145억 달러 — AI 데이터센터 장비 수입이 적자 확대를 주도.
  - 국가별: 베트남 적자 +83억 달러 → 337억 달러(수입 +85억), 대만 적자 +34억 → 253억 달러(수입 +43억). EU 적자는 33억 달러 축소.
  - 수출: 산업용 원자재 +50억(원유 +20억, 기타 석유제품 +11억), 자본재 +25억, 의약품 +13억.
  - 실질(2017년 달러) 상품 적자 +81억 달러(+6.7%) → 1,280억 달러, 명목 증가율 10.7% 보다 작다 — 가격 효과가 일부.
  - 3개월 이동평균 적자 1,100억 달러(+105억).
- 수정폭: 4~9월 수정. 9월 상품 수출 −1억, 서비스 수출 +9억, 상품 수입 −4억, 서비스 수입 +6억 달러. 특이·일회성 요인 명기 없음.
- 의미: 적자 확대는 소비재가 아니라 AI 인프라 자본재 수입(컴퓨터 부속품·반도체)에서 나왔다. 4분기 GDP 계산에서 순수출 감점 요인이지만 같은 장비가 설비투자로 잡혀 상쇄될 수 있다 — 성장 판단보다 AI 설비투자 물량이 10월까지 꺾이지 않았다는 실물 증거로 읽는 편이 맞다. 12/7 공급망 설비투자 재조정 견해와는 시점이 다르다(10월 실물 vs 12월 기대).

## ⑨ 연준 이벤트 반응 — 해당 없음
`fed/events.json` events=[] (empty: confirmed_none). FOMC 결정은 12/9 — 다음 회차 대상.

## ⑩ 민간 설문 발표 — 해당 없음
`scheduled_releases` 에 ISM·S&P Global·컨퍼런스보드·ADP·뉴욕 연은 없음. macro_lens 의 ISM(12/1·12/3)·S&P Global(12/1·12/3)·컨퍼런스보드(11/24) 행은 이번 거래일 발표가 아니다 — 새 발표로 쓰지 않는다.

---

## 운용 판단 브리핑

**넓은 커버리지 요약:** 지수 반등(+0.48%)은 소프트웨어·보안·커뮤니케이션이 주도, 반도체·소재·유틸리티·소형주는 약세. 금리는 결정 전 소폭 상승(2Y +3.0bp), 강한 10년물 입찰과 엇갈림. 유가 +1.22%(WTI 82.21, 이란 운송 제재 보도), 금 −0.50%, 달러/엔 160.77(+0.26%), 원/달러 1,318.56(+0.44%). 펀드 보드: 시장 국면 `단기 약세`(11/16 부터 16세션), 반도체·AI 하드웨어 3개월 상대 −21.61%p(5일 −10.03%p, 24위), 소프트웨어 +5.56%p(5일 +8.82%p, 8위), 전력망 −8.12%p(21위), 헬스케어 1위·필수소비재 2위. VIX 2년 백분위 83.3.

### 질문 1 — 기술주 안 회전: AI 하드웨어 상대 약세는 설비투자 기대 재조정의 연장인가, 보안주 재료(NSA PQC)가 만든 별개 흐름인가
- 관측: 엔비디아 밖 8종 같은 비중 −0.043%(S&P +0.478%, 차이 −0.521%p, 3.232 베타 조정 잔차 −1.589%p). 엔비디아 −0.77%, 5일 연속 하락. 마이크로소프트 +3.99%, 포티넷 +9.6%, 시스코 +5.76%. 펀드 보드 반도체 5일 상대 −10.03%p, 소프트웨어 +8.82%p.
- 기대 근거: 가격 기반 기대(옵션·바스켓) 없음 → 기대 격차 모름. 서술: "AI 논쟁의 해소가 아닌 안도 반등", "구독·서비스로 AI 를 수익화할 기업으로 회전"(마감 요약 발췌).
- 해석: 12/7 견해(공급망 설비투자 기대 재조정)와 방향이 같은 하루다 — 지수가 오른 날 하드웨어 묶음이 따라 오르지 못했다. 다만 잔차 −1.59%p 는 하루 평균 편차(2.51%p) 안이고, 판정은 4세션 누적(±5.54%p)이다.
- 대안: 소프트웨어·보안 강세는 NSA 양자내성암호 권고(12/2~3)라는 별도 재료이고 하드웨어 상대 약세는 FOMC 앞 고베타 축소일 수 있다. 오늘 자료로는 두 설명을 가를 수 없다.
- 촉매·기한: 엔비디아 10-Q(12/9 기한), FOMC(12/9 14:00 ET), 브로드컴 실적(12/9 장 마감 뒤), CPI(12/10), 판정 12/11 16:00 ET.
- 투자 활용: 반도체·AI 하드웨어 테마의 가격 근거는 계속 약하다(3개월 상대 −21.61%p). 소프트웨어 테마는 개선 중이나 보안주 상승의 재료(정부 권고)가 실제 주문으로 확인되지 않았다는 지적이 있다(tradingkey). 새 아이디어 없음 — 판정 대기.
- 원장: 열린 가설 `us-2026-12-07-ai-supplier-capex-reset-vs-clustered-catalysts` → 이번 회차 `unresolved`(판정 창 4세션 중 1세션 경과).

### 질문 2 — FOMC 점도표는 선물에 반영된 인상 경로보다 낮은가
- 관측: 2Y 4.826%(+3.0bp), 강한 10년물 입찰(응찰률 2.64, 딜러 4.0%)에도 금리 상승. 선물 6개월 갭 76 → 78.5bp, 1월 회의 뒤 4.315%(12/7 과 같음).
- 기대 근거(시장 가격, 12/8 관측): 12/9 회의 뒤 +26.86bp(25bp 반영), 1/27 회의 뒤 +44.0bp, 6개월 +78.5bp. 서술: ING — 점도표가 2027년 인상 하나 추가, 시장(두 번)보다 낮을 가능성.
- 해석: 점도표가 선물 경로보다 낮게 나오면 2Y 가 내린다(우리 견해, 신규 가설).
- 대안: 근원 PCE 3개월 연율 3.63%·슈퍼코어 4.24% 를 근거로 의장이 경로를 확인·강화 → 2Y 상승. 결정 전 경계(입찰 수요에도 금리 상승)가 이 쪽 신호일 수 있다.
- 판별 관측: 12/9 16:00 ET 2Y 컷이 4.783% 이하(−4.3bp 이상)면 지지, 4.869% 이상이면 약화, 그 사이 판정 불가. 기준폭 4.303bp = 9/15~12/8 60세션 일간 변화 절댓값 평균(과거 일부 행은 16:00 컷 이전 기준이 섞임).
- 한계: 12/8 16:00 ET 이후 성명 전까지의 움직임도 비교에 섞인다. 점도표 자체의 시장 기대는 측정 불가. 선물 경로에는 기간·위험 프리미엄이 섞여 78.5bp 가 순수 기대 인상폭이 아니다. CPI 가 12/10 이라 12/9 하루로 FOMC 를 분리한다.
- 투자 활용: 2년물·단기 금리 방향에 대한 조건부 관찰. 펀드는 원화 현금·단기채 슬리브를 운용하므로 미국 단기 금리 방향은 참고 정보이며, 포지션 권고 아님.
- 원장: 신규 가설 `us-2026-12-08-fomc-dots-vs-priced-hike-path`(prospective, test_start 12/9 19:00Z, deadline 12/9 21:00Z).

### 이전 견해 변화
- 12/7 AI 공급망 견해: 유지(판정 대기). 첫날 잔차는 견해 방향이나 판정 범위 밖.
- 12/7 글의 산문 판단 "6개월 50bp 인상 예측, 11월 근원 CPI 전월비 0.2% 이하면 25bp 로 하향"은 **원장 가설이 아니다**(12/7 회차 candidate 는 AI 공급망 하나). 작성 담당은 이를 원장 판정처럼 다루지 말고, CPI(12/10) 뒤에 산문 견해로만 재점검한다. 오늘 선물 6개월 갭 78.5bp 는 그 견해(50bp)와의 격차를 76 → 78.5bp 로 조금 넓혔다.

### 회차·가설 ID
- cycle: `us-2026-12-08-daily-cycle`
- `us-2026-12-08-fomc-dots-vs-priced-hike-path` — 신규
- `us-2026-12-07-ai-supplier-capex-reset-vs-clustered-catalysts` — unresolved(리뷰 없음)

---

## 학습·복기

### 1. 이전 질문
- 직전 글: `posts/2026-12-07.html` (2026-12-07, commit af22be7c), `data-research-cycle="us-2026-12-07-daily-cycle"`. 요약 파일 `/home/user/ws/prev_post.html` 로 읽음.
- 원장 조건(`research/us` 의 해당 가설 기록에서 옮김): 가설 `us-2026-12-07-ai-supplier-capex-reset-vs-clustered-catalysts`, 출발 12/7 종가, 측정 = 12/7 종가 → 12/11 종가 8종(마이크론·WDC·시게이트·마벨·코히런트·루멘텀·GE 버노바·버티브) 같은 비중 단순수익률 − 3.232 × S&P 500 수익률. 지지: ≤ −5.54%p 이고 엔비디아가 12/11 16:00 ET 전 10-Q 제출. 약화: ≥ +5.54%p. 그 사이 판정 불가. 10-Q 미제출·브로드컴 12/9 미발표·종가 결측·|S&P 누적| ≥ 4.58% 는 판정 불가/메커니즘 판정 불가. 메타·MSFT 는 채점 제외(관찰만). 기한 2026-12-11T21:00Z.
- 오늘 상태: 판정 전. 브로드컴 12/9 발표 확인(회사 IR 공지 2026-11-09) → 판정 불가 조건 하나는 해소 방향. 10-Q 는 미확인.

### 2. 오늘의 질문
위 「운용 판단 브리핑」 질문 2(FOMC 점도표 vs 선물 경로) — 신규 가설로 등록.

### 3. 계산
(a) 8종 묶음 1일 중간 점검
- 입력: `market_data.json` `memory.{Micron,Western Digital,Seagate}.pct`, `ai_infra.{Marvell,Coherent,Lumentum,GE Vernova,Vertiv}.pct`, `indices.S&P 500.pct`, 모두 date 2026-12-08, 단위 %.
- 값: −1.9126, −0.1037, 0.8163, 0.0545, −3.5363, 0.8926, 1.1115, 2.3345; S&P 0.4782.
- 식: 묶음 = 8개 평균 = −0.0429%; 차이 = −0.0429 − 0.4782 = −0.5211%p; 베타 조정 잔차 = −0.0429 − 3.232 × 0.4782 = −1.5885%p.
- 명령: `python3 .research-drafts/us/2026-12-08/calc.py /home/user/ws/market_data.json` (출력 `calc_out.txt`).
- 주의: 판정 측정은 12/7→12/11 **누적** 수익률이다. 하루 값을 더해 누적으로 쓰지 않는다(복리·리밸런싱 차이).

(b) 2s10s 변화
- 입력: `yields.2Y.bp` = +3.0, `yields.10Y.bp` = +2.0 (둘 다 16:00 ET 컷 naver 2026-12-08). 식: 2.0 − 3.0 = −1.0bp(축소). 수준 `spread_2s10s_bp` = 19.4bp(기존 필드).

(c) 신규 가설 기준폭
- 입력: `data/history/market.jsonl` `yields.2Y`, 60개 일간 변화(2026-09-15~12-08). 결과: 절댓값 평균 4.303bp, 표준편차 6.142bp. 명령: `python3 .research-drafts/us/2026-12-08/calc2.py data/history/market.jsonl` (출력 `calc2_out.txt`). 한계: 과거 행 일부의 금리 basis 가 16:00 ET 컷이 아니다.

### 4. 다음 시험
- 12/9 16:00 ET 미 국채 2년물 컷(정본 `market_data.json` 다음 회차) vs 12/8 4.826%: ≤ 4.783% 지지 / ≥ 4.869% 약화 / 사이 판정 불가. 기한 2026-12-09 16:00 ET(21:00Z). FOMC 성명 14:00 ET, 기자회견 14:30 ET(PBS 발췌).
- 12/11 16:00 ET: 12/7 AI 공급망 가설 판정(위 조건).

## 출처
- 정본 파일: /home/user/ws/market_data.json, intraday.json, macro_lens.json, macro_metrics.json, econ_indicators.json, auctions.json, movers.json, fund_board.json, news/2026-12-08.json, releases/trade-balance.txt, fed/events.json; data/telegram/2026-12-08.json(레포)
- 웹(검색 발췌, 원문 미열람):
  - https://www.bbntimes.com/global-economy/s-p-500-rises-to-7-257-08-as-software-offsets-chip-weakness-on-day-one-of-fed-meeting
  - https://www.theconnectmoney.com/en-us/articles/4777
  - https://tldrdailynews.com/news/business/markets/stocks-rebound-as-cybersecurity-shares-surge-ahead-of-fed-rate-decision-jsw20rlss4
  - https://finance.yahoo.com/markets/live/stock-market-today-tuesday-dec-8-dow-sp-500-nasdaq-091431911.html
  - https://vistapglobal.com/wall-street-closes-higher-as-tech-rebounds-ahead-of-wednesdays-fed-decision-daily-market-summary-for-tuesday-december-8-2026-amzn-ant-bug-eprx-gs-googl-modd-nvda-okta-panw-sail-ser/
  - https://longbridge.com/en/topics/45646090
  - https://unusualwhales.com/news/fortinet-stock-jumps-rally-extends-2026-12-08
  - https://www.gurufocus.com/news/9245065/fortinet-ftnt-stock-is-up-71-today-in-cybersecurity-rally
  - https://www.gurufocus.com/news/9245625/why-applovin-app-stock-is-up-today-stifel-starts-at-buy
  - https://www.benzinga.com/trading-ideas/movers/26/12/63973529/applovin-stock-climbs-despite-short-report-alleging-shell-and-scam-storefronts
  - https://www.fxleaders.com/news/2026/12/09/cisco-stock-post-quantum-security-demand-csco/
  - https://heygotrade.com/en/news/nvidia-nvda-stock-news-december-9-2026
  - https://247wallst.com/investing/2026/12/05/nvidia-delays-its-10-q-and-says-past-internal-control-sign-offs-should-no-longer-be-relied-upon/
  - https://investors.broadcom.com/news-releases/news-release-details/broadcom-inc-announce-fourth-quarter-and-fiscal-year-2026
  - https://www.cnbc.com/2026/12/08/marvell-ceo-defends-lumentum-deal-despite-steep-stock-sell-off.html
  - https://en.sedaily.com/world/2026/12/08/bernstein-halves-samsung-price-target-on-memory-peak-call
  - https://helious.io/news/auc-91282CRX1-2026-12-08/10-year-note-auction-in-line
  - https://www.cmegroup.com/videos/2026/12/04/a-94-6-hike-probability-sets-the-stage-for-the-fed-and-cpi-12-.html
  - https://www.investing.com/news/economic-indicators/us-trade-deficit-widens-in-october-as-imports-surge-to-record-high-5073739
  - https://seekingalpha.com/news/4680334-us-goods-and-services-trade-deficit-widens-more-than-expected-in-october
