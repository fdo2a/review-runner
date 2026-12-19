# research_notes — US 모닝브리프, 보고서 거래일 2026-12-18(금)

- 시세·금리·장중 수치의 정본: `market_data.json`(collect run 50395782899-1, complete=true, commit bd56c0f4), `intraday.json`, `macro_lens.json`. 이 노트는 웹 리서치·해석·원장 인계만 담는다. 시세는 다시 긁지 않았다.
- 데이터 기준일: 주식·업종·FX·원자재 2026-12-18 종가(FX·원자재는 16:00 ET 컷), 국채 2026-12-18 16:00 ET 무렵 컷(naver, `cut_1600_et`), FRED 대조값은 12-17(T-1). `yield_curve.png` 는 Actions 산출물(재생성 안 함).
- 웹 원문 열람 불가: WebFetch 가 investing.com·finance.yahoo.com·latintimes.com 에서 호스트 해석 실패(세션 네트워크 허용 목록 밖). 아래 웹 출처는 모두 **검색 결과 요약**이며 원문을 열지 못했다. 같은 내용을 원장 evidence `web_search.md` 에 보존했다.
- 뉴스 요약 파일 `news/2026-12-18.json`(CNBC·CBS·Fortune·BBC 등)을 먼저 읽고, 거기 있는 사건은 다시 검색하지 않았다.

---

## ① 시황 동인 (장중 스윙 포함)

**결론: 3일 연속 상승, 11개 업종 전부 상승. 반도체만 마이크론 실적 뒤 하락으로 쉬었다.**

- 종가(정본): S&P 500 7,301.33(+1.46%), 나스닥 24,888.18(+1.92%), 다우 49,574.63(+1.23%), 러셀 2000 +0.72%. VIX 17.39(-2.99pt). `price_context.moves` 기준 지수 등락은 모두 「보통」 밴드.
- Reuters(investing.com·kfgo·finwire 전재, 검색 요약): 상승은 3일째로 이어졌고 S&P 500 11개 업종이 모두 올랐다. 선두는 경기소비재(+2% 이상, 테슬라 +3.4%·아마존 +2.6%). 마이크론이 1분기 실적은 예상을 넘었지만 **미국 수출통제, 중국 약세, 데이터센터 규제 강화라는 역풍**을 언급해 -6.3% 하락했고, 필라델피아 반도체지수를 -0.2%로 끌어내렸다. 반도체지수는 직전 2세션에 **+15.2%** 올라 2002년 11월 이후 최대 2일 상승이었다(2개월 매도 뒤 저가 매수). Wedbush 스티븐 마소카: 비AI 종목 상당수가 과매도라 반등 중이라는 언급. (Reuters 기사 속 지수 수치는 장중 값이라 쓰지 않는다 — 종가는 market_data.)
- 정본 업종: 커뮤니케이션 +2.58%, 에너지 +2.32%, 경기소비재 +2.00%, 기술 +1.69%, 산업재 +1.43%, 필수소비재 +1.27%, 금융 +1.22%, 소재 +1.01%, 유틸리티 +0.59%, 부동산 +0.20%, 헬스케어 +0.13%. (Reuters는 경기소비재가 선두라 했으나 정본 1위는 커뮤니케이션 ETF다 — 본문은 정본 순위를 쓴다.)
- 장중(intraday.json, 30분봉): S&P 500 시가 7,199.26 → 09:30 봉 저점 7,181.06(시가 대비 -0.25%) → 12:00 고점 7,317.13(+1.64%) → 종가 근처 유지. 나스닥은 09:30 저점(-0.37%)에서 15:30 고점(+2.00%)까지 꾸준히 올랐다. 엔비디아는 09:30 저점(-1.31%) → 15:30 고점(+3.93%). 즉 **장 초반 약세 → 오전 중 반전**. 장 초반 약세는 장 전 마이크론 -5.4~5.5%(Reuters·unusualwhales 장 전 보도)와 "선물 하락·사상 최대 분기 옵션 만기 주목"(investing.com 헤드라인)과 시기가 맞는다. 반전을 만든 단일 뉴스는 확인하지 못했다 — 사이버보안 급등(아래 g2)과 경기소비재 상승이 오전에 이어졌다는 보도만 있다. 인과는 유보.
- 분기 옵션 만기(쿼드러플 위칭): 장 전 보도에서 "숏커버, 연말 포지션 정리, 분기 만기 전 파생 재조정이 단기 움직임을 키울 수 있다"는 애널리스트 언급(검색 요약, 이름 미확인).
- 기타 뉴스(news 파일): 앤트로픽(ANT) +12%로 시총 2조 달러 첫 돌파 마감(CNBC), 12/21(월) 개장 전 나스닥100 편입(빠른 편입 규정; businesstoday.com.my 12/04). JP모건·웰스파고 비중확대, 2031년 매출 1조 달러 가능 전망(TechCrunch). CBO 2027 전망: 실질 GDP 2.2%, 월평균 고용 4.4만 명, PCE 물가 2.4%(2026년 3.7%), 정책금리 2026년 말 3.9% → 2027년 중반 4.5%, 10년물 2027년 대부분 5% 수준(Fortune). 연준 점도표 개편 논의(CNBC; 워시 의장, 1월 FOMC부터 태스크포스 보고). 미 의회 중국산 커넥티드 차량 2042년까지 금지 법안 통과(BBC 12/17). 
- 종목: 카니발(실적 상회, 배당 15→20센트), 다든(올리브가든 동일매장 +3.7%·우버이츠 제휴), 나이키 -6.6%(중국 신규 고객 유치 부진 보도) — unusualwhales·CNBC 요약.

## ② 채권·금리 맥락

**결론: 이틀 급등 뒤 보합. 주가 랠리에도 2년물은 움직이지 않았다.**

- 16:00 ET 컷(정본): 2Y 4.815%(-0.2bp), 5Y 4.82%(-1.1bp), 10Y 4.981%(-1.4bp), 30Y 5.371%(-0.8bp). 1주 전(12/11) 대비 2Y +5.4bp, 10Y +8.8bp. 2s10s 16.6bp, 5s30s 55.1bp.
- CNBC(12/18 오전, 검색 요약): 10년물 4.974%, 2년물 4.804%로 이틀 상승 뒤 보합. 투자자는 주가·유가 상승을 소화하며 다음 주 PCE를 주목. (오전 값이라 본문에는 정본 컷만 쓴다.)
- 연방기금 선물(macro_lens, 12/18): 1월 27일 회의 뒤 내재금리 4.35%(12/17 4.36%), 3월 회의 뒤 4.527%, 6개월 월물 4.675%(목표 범위 중간 대비 +55.0bp). 2년물 − 실효금리 67.5bp.
- FedWatch 1월 인상 확률: 약 84%(investing.com, CME 인용) / 85%(FXEmpire, CME 데이터). 12/15 CNBC도 85%. **같은 시각 관측이 아니다** — 발표 전후 이동은 측정 불가.
- 실질·기대인플레(FRED, 12/17 기준이라 오늘 충격 설명 아님): 10Y 명목 +9bp = 실질 +5bp + BEI +4bp(12/17).
- 해외 정책: 일본은행 1.25→1.50% 인상(7대2, 올해 세 번째; BBC·fxstreet). ECB 12/17 2.75%로 인상(CNBC). 노르게스은행 4.5% 동결(BIS 연설 요약).
- 입찰: 12/18 당일 입찰 없음(auctions.json). 다음 주 20년물 재발행 130억 달러(12/22 13:00 ET), 5년 TIPS 240억·2년 FRN 280억(12/23).
- 주의: 2년물이 오늘 안 움직인 것을 "정책 기대 불변"의 증거로 쓰지 않는다(TRADER_LEARNING 증거 규율). 내재금리 -1bp는 관측 시각 불명.

## ③ 메모리/DRAM (둘째 글 재료)

- 정본: 마이크론 806.37달러(-6.22%), 웨스턴디지털 -3.93%, 시게이트 -2.73%, 엔비디아 +2.50%. 서울(12/18 종가, 마이크론 시간외 하락 뒤 열린 세션) 삼성전자 -0.50%, SK하이닉스 +0.08%.
- 마이크론 FQ1(12/3 종료) 매출 636.1억 달러(기록), FQ2 가이던스 680억±15억 달러, **매출총이익률 약 87% 3분기 연속 횡보, FY27 잔여 분기도 비슷**. CFO 마크 머피: 원자재 비용·램프업 비용·성과급이 가격 상승 효과를 대부분 상쇄(gurufocus·ad-hoc-news·panabee 요약). 자유현금흐름 360억 달러 언급(gurufocus 제목).
- Bloomberg(12/17): 애널리스트 평균 673억 달러, 일부 700억 초과 전망 → 가이던스 "underwhelm".
- Yahoo Finance 요약: Bernstein이 가이던스와 HBM 시장 전망을 "underwhelming"으로 평가, Wedbush는 단기 여건 약화 인정을 하락 이유로 꼽음, **Wells Fargo Equal Weight 하향(메모리 심리·마진 정점)**, Susquehanna 메흐디 호세이니는 마진이 장기적으로 70~75%로 수렴 예상.
- Reuters: 수출통제·중국 약세·데이터센터 규제 강화 역풍 언급.
- 주가 하락폭 보도는 -6%~-8%로 시점마다 다르다 — 정본 -6.22%만 쓴다.
- 직전 보도와 상충: 12/17 글은 EPS 가이던스 43.15달러(예상 42.33달러)였는데 오늘 검색 요약 하나는 43.50달러. 확인 전에는 쓰지 않는다.

## ④ AI 인프라 (둘째 글 재료)

- 정본: 마벨 -0.84%, 코히런트 +2.08%, 루멘텀 -1.18%, GE 버노바 +1.55%, 버티브 +0.78%.
- 12/18 종목별 재료는 검색에서 확인하지 못했다(검색은 3월·6월 기사만 반환). 마벨의 루멘텀 전액 주식 인수 계획(2028년 상반기 종결 예정) 보도는 날짜 미확인이라 쓰지 않는다.
- 엔비디아: 12/18 고유 재료 없음. Reuters 라인 "장 초반 손실을 지우고 약 +1%"(장중). 12/17 급등 배경은 루트닉 상원 증언(수출통제 방어, 젠슨 황 관련 발언)·베선트 발언(Reuters·techbuzz 요약).
- 앤트로픽 나스닥100 편입(12/21)과 2조 달러 시총(CNBC) — AI 투자 심리 회복 서술.
- 엔스케일 건설 자금 조달·엔비디아 보증 합의 보도: 기간 중 확인 못함.

## ⑤ 당일 경제지표 발표

`macro_lens.scheduled_releases = ["michigan"]`, calendar `release-michigan-20261218`(10:00 ET, confirmed). 다른 정기 발표는 없었다.

| 지표 | 실제(12월 확정) | 속보치 | 직전(11월 확정) | 컨센서스 | 출처 |
|---|---|---|---|---|---|
| 미시간대 소비자심리 | 56.4 | 55.7 | 51.5 | 55.7(보도) | Advisor Perspectives 12/18, stockanalysis, mlq.ai, leprivatebanker(검색 요약) |
| 1년 기대인플레(중앙값) | 3.5% | 3.5%(속보 보도) | 3.7% | 미확인 | 같은 출처 |
| 장기(5~10년) 기대인플레 | 3.2% | 미확인 | 3.3% | 미확인 | 같은 출처 |
| 기대지수 | 58.7 | 58.8(속보 보도) | 52.9(한 출처) | 58.2(한 출처) | 같은 출처 — 출처 간 일부 상충 |
| 현재여건지수 | 출처 상충(52.9 vs 49.4 기준 비교) | 50.8 | — | — | 확정치 사용 보류 |

- 발표일 2026-12-18 10:00 ET, 설문 기간 11/17~12/14. 10개월 최고, 2개월 연속 상승.
- `econ_indicators.json` 의 Michigan 행(51.5/48.0, ref 2026-11)은 **11월 값**이다 — FRED에 12월 값이 아직 없다. 12월 수치는 위 웹 요약(기관 원문 미열람)에서만 왔다. 본문에 쓰려면 출처를 붙여 `data-src="web:..."` 로 다룬다.
- 금리 반응: 10:00 ET 전후 국채 장중 값이 없다(intraday.json에 국채 없음). 2년물 하루 -0.2bp는 종가 대 종가일 뿐 — 발표 반응으로 추정하지 않는다.

## ⑥ 시장 해석·FedWatch

- 1월 인상 확률 약 84~85%(investing.com·FXEmpire, CME 인용; 관측 시각 불명). 연준은 12/9 25bp 인상(4.00~4.25%), 2027년 두 차례 추가 인상 예상 보도(CNBC).
- 선물 내재: 1월 회의 뒤 4.35%(목표 중간 대비 +22.5bp ≈ 25bp 인상 약 90% — **이 환산은 우리 계산이고 FedWatch 값이 아니다; 본문에 확률로 쓰지 말 것**), 6개월 월물 +55.0bp.
- 해석 재료: CBO가 2027년 중반 정책금리 4.5%를 예상(Fortune) — 선물 경로와 방향이 같다. 미시간 1년 기대인플레 하락(3.7→3.5%)은 인상 기대 약화 재료지만 내재금리는 -1bp에 그쳤다.
- 다음 주 일정(calendar): 12/22 ADP·컨퍼런스보드 소비자신뢰(일정만), 12/23 08:30 GDP·PCE·내구재, 10:00 신규주택 판매, 12/24 08:30 신규 실업수당 청구. 12/24 조기 폐장, 12/25 휴장.

## 움직인 종목의 이유 (movers.json, 등락률은 파일 값이 정본)

- **g1 애플(AAPL) +2.75%, 지수 기여 상위** — 확인된 재료 없음(12/18 날짜의 원인 보도 검색 실패).
- **g2 마이크로소프트(MSFT) +2.95%, 크라우드스트라이크(CRWD) +5.82%, 포티넷(FTNT) +5.76%** — 사이버보안 일제 강세. BofA가 사이버보안 10개 종목(크라우드스트라이크·팔로알토 포함)에 매수 의견 재개시, 웰스파고 크라우드스트라이크 목표가 280달러로 상향(포티넷은 비중축소 유지), 마이크로소프트 웹서버 소프트웨어를 노린 연방·주 정부 포털 해킹 보도, 글로벌X 사이버보안 ETF +6.7%(gurufocus·CNBC·cmelitegroup 요약). 뉴스 파일: AI 기반 침입 2026년 7~11월 91배 증가(CBS, 크라우드스트라이크 보고서). 마이크로소프트 상승분 자체의 고유 재료는 확인 못함 — 사이버 테마와 묶을 때 주의.
- **g3 마이크론(MU) -6.22%, 지수 기여 하위·이상 등락** — ③ 참조: 실적·가이던스 상회에도 87% 마진 횡보 가이던스, 수출통제·중국·데이터센터 규제 역풍 언급(Reuters), Wells Fargo 하향, Bernstein "underwhelming"(검색 요약).
- **g4 일라이릴리(LLY) -0.75%, 지수 기여 하위** — 확인된 재료 없음.
- **g5 앱러빈(APP) +9.25%, 이상 등락** — 애널리스트 목표가 상향이 원인으로 보도: Needham 550달러(475달러에서, 12/17), BofA 455달러(380달러에서, 크리테오 인수 관련, 중립 유지). "애널리스트 상향 뒤 9.2% 급등" 기사는 자동 생성 매체(dailypolitical)라 신뢰도 낮음. 단일 확정 원인으로 쓰지 말 것.

## ⑦ 미확정 항목

- 미시간대 12월 확정치는 기관 원문 미열람(웹 요약만). 현재여건지수 확정치는 출처 상충 → 쓰지 않음. 1년·장기 기대인플레 컨센서스 미확인.
- FedWatch 확률: 관측 시각 불명, 발표 전후 비교 불가.
- 애플·일라이릴리 상승·하락 원인 없음. 엔비디아·AI 인프라 5종 12/18 고유 재료 없음.
- 마이크론 FQ2 EPS 가이던스(43.15 vs 43.50달러) 출처 상충 → 쓰지 않음.
- 장중 반전(09:30 저점 → 오전 반등)의 촉매 미확인.
- 마이크론 옵션 내재 변동폭 미수집 → 실적 반응의 기대 격차 측정 불가.
- 12/19주 실업수당 청구 컨센서스 미공표 확인 못함(아직 미확보).

## ⑧ 신규 발표 해부

- **미시간대 소비자심리(U. Michigan, https://www.sca.isr.umich.edu/)** — 원문 없음 — `releases/index.json` note: `https://www.sca.isr.umich.edu/: period_mismatch` (ok:false). 수집기가 그 회차 발표문을 검증하지 못했으므로 원문 세부 수치는 쓰지 않는다. `headline_releases[].components` 도 비어 있다. 헤드라인 확정치는 ⑤의 웹 요약(출처 명기)에서만 다룬다.
- 해부 건수 1건, 원문 도달 0건.

## ⑨ 연준 이벤트 반응

- 해당 없음: `fed/events.json` 에 `fresh: true` 인 tier 1 이벤트가 없다. (연준 소통 개편 논의 기사는 뉴스로만 다룬다.)

## ⑩ 민간 설문 발표

- 해당 없음: 12/18 `scheduled_releases` 는 미시간대뿐이고, ISM·S&P Global·컨퍼런스보드·ADP·뉴욕 연은 발표 일정이 없었다. 컨퍼런스보드·ADP는 12/22 일정(calendar, Alternative Markets.AI 출처 `scheduled`).

---

## 운용 판단 브리핑

### 오늘의 넓은 그림과 자료 공백
- 3일 연속 상승, 11개 업종 전부 상승, VIX 17.39. 반도체만 마이크론 실적 뒤 쉬었고(반도체지수 -0.2%, Reuters), 사이버보안·경기소비재가 주도. 금리 보합, 달러 강세(DXY +0.41%, 유로/달러 -0.60%), 금 -1.60%(일본은행 인상·달러 강세 보도), WTI +0.38%·브렌트 +0.78%.
- 자료 공백: 웹 원문 미열람(요약만), 국채 장중 값 없음, FedWatch 시각 불명, 미시간 원문 미검증, 마이크론 옵션 내재 변동폭 없음.

### 핵심 질문 1 — 마이크론 하락: 마진 횡보 재평가인가, 포지션 정리인가
- **관측**: 실적·가이던스(680억 달러) 상회에도 MU -6.22%, S&P 500 +1.46%, 차이 -7.67%p. 웨스턴디지털 -3.93%, 시게이트 -2.73%. 서울 삼성전자 -0.50%, SK하이닉스 +0.08%(시간외 하락 뒤 열린 세션). 반도체지수 직전 2세션 +15.2%, 당일 -0.2%.
- **시장 기대(날짜 있는 근거)**: 설문 컨센서스 원문·옵션 내재 변동폭 미수집 → 가격이 반영한 기대는 모름. 서술: 매출 평균 673억·일부 700억 초과(Bloomberg 12/17), Wells Fargo 하향(마진·심리 정점), Bernstein "underwhelming", Susquehanna 장기 마진 70~75%(Yahoo 요약 12/18). 반대 서술: 과매도 반등(Wedbush), 만기 전 기술적 요인(장 전 보도).
- **우리 해석**: 가격 상승이 원가로 상쇄되는 87% 마진 횡보가 마이크론 고유 요인으로 재평가됐다. 서울 메모리주가 거의 안 움직인 점이 업종 전반 고점론보다 마이크론 고유 쪽에 무게.
- **대안**: (a) 2세션 +15.2% 뒤 분기 만기를 낀 포지션 정리 → 다음 주 되돌림. (b) 업종 전반 고점론 → 저장장치 2종도 같은 폭으로 뒤짐.
- **가르는 관측·촉매·기한**: 12/18 종가→12/24 종가 MU − S&P 500(±7.27%p), MU vs 시게이트·웨스턴디지털 동일가중. 12/21 나스닥100 편입(앤트로픽)·12/23 PCE·GDP는 보정 없이 기록. 서울 메모리주의 다음 주 흐름은 보조 관측(세션 시각이 달라 판정에는 안 씀).
- **투자 활용(조건부)**: 반도체·AI 하드웨어 테마의 가격 근거에서 "가격 상승 → 마진 확대" 고리가 마이크론에서 멈췄다는 신호 — 메모리 쪽 근거는 약화, AI 칩 수요(엔비디아 +2.50%) 근거는 영향 적음. 단일 종목·하루 반응이라 테마 판단을 바꾸기엔 증거가 얇다. 수단·비용 입력(옵션 변동폭, 스프레드)이 없어 구체적 표현은 제시하지 않는다. 관찰 유지.
- 원장: 신규 가설 `us-2026-12-18-micron-margin-plateau-vs-positioning`(insight, watch, prospective), 비교 설계 `us_comparison_v1` = {"start":"2026-12-18","target":["memory/Micron"],"peer":["memory/Seagate","memory/Western Digital"]}.

### 핵심 질문 2 — 주가 랠리 속 멈춘 단기금리: 다음 주 지표가 1월 인상 기대를 바꾸는가
- **관측**: 2Y 4.815%(-0.2bp), 1월 회의 뒤 내재금리 4.35%(-1bp), 6개월 월물 4.675%. 2년물 − 6개월 내재금리 14.0bp(12/17 14.7bp, 12월 초 범위 12.1~18.3bp 안). 미시간 1년 기대인플레 3.5%(3.7%), 장기 3.2%(3.3%).
- **시장 기대**: FedWatch 1월 인상 약 84~85%(보도, 시각 불명). CBO 2027년 중반 4.5%(Fortune).
- **우리 해석**: 오늘 금리는 새 재료를 반영하지 않고 다음 주 PCE·GDP와 청구를 기다리는 상태. 기대인플레 하락에도 내재금리가 거의 안 움직였다는 점은 시장이 설문보다 실제 물가(PCE)를 기다린다는 해석과 부합 — 단, 장중 국채 값이 없어 발표 반응은 측정 불가.
- **대안**: 일본은행 인상·달러 강세 등 해외 요인이 미국 단기금리 하락을 막았을 가능성. 구분할 자료 없음.
- **촉매·기한**: 12/23 08:30 ET PCE·GDP, 12/24 08:30 ET 청구(사이버 공격 영향 주 약 40개라는 WSJ 인용 보도, CBS 12/18). 직전 글의 무효화 조건(12/23 실질 소비·근원 PCE 동반 강세 → 동결 전망 약화; 1월 회의 뒤 내재금리가 4.34% 아래로 내려가는지)은 그대로 유효 — 오늘 4.35%로 아직 해당 없음.
- 원장: 기존 `us-2026-12-17-claims-cyber-distortion` 에 중간 리뷰(open) 추가 — 피해 주가 약 40개라는 보도로 메커니즘 대조군(7개 주 vs 나머지)이 오염될 수 있음을 기록, 기준은 그대로. 새 가설은 만들지 않았다(다음 주 지표에 대한 기대 자료가 아직 없음).

### 이전 판단 변화(오늘 결론난 4건 — 상세 수치는 학습·복기)
- 전력설비 vs 광통신(12/11): 방향·원인 판정 불가(-2.18%p, 문턱 ±6.55%p 사이), 종료.
- 엔비디아 보증 위험(12/14): 방향 약화(+9.70%p, 약화 문턱 +4.78%p 초과)·원인 약화, 종료.
- 마이크론 실적 반등(12/15): 방향 약화(-7.67%p, 약화 문턱 -3.95%p 초과)·원인 약화(가이던스 조건은 충족했는데도 하락), 종료.
- 유로 약세(12/16): 방향·원인 판정 불가(1.0667, 문턱 1.0630~1.0711 사이; 금리차 176.0bp로 조건 미충족), 종료.
- 실업수당 청구 왜곡(12/17): 열림, 12/23~24 시험.

### 링크
- 사이클 `us-2026-12-18-daily-cycle` (research/us). 후보 1, 리뷰 5, unresolved 없음.
- 입력 필드: `market_data.json` memory.Micron/Western Digital/Seagate/Nvidia/Samsung Elec/SK hynix, indices.S&P 500, fx.EUR/USD, commodities.Brent, yields.*; `macro_lens.json` rows.ff_post_m1·ff_implied_6m·ff_gap_6m·spread_de_2y; `data/history/market.jsonl`.
- 계산·근거 파일: `.research-drafts/us/2026-12-18/`(calc.py·calc_out.txt·calc2.py·calc2_out.txt·web_search.md·news_excerpt.md·us_comparison_v1.json) — 원장 evidence 로 스냅숏 저장됨.
- 보조 비교(scripts/us/daily_research.memo 출력, 원장 판정을 바꾸지 않음): 전력 2종은 12/11~12/18 S&P 500 대비 우위·광학 대비 열위(베타 조정 후 우위 유지); 엔비디아는 12/14~12/18 S&P 500·XLK 대비 우위, 공급망 8종 대비 열위, 베타 조정 방식에 따라 부호가 바뀜; 마이크론은 12/17~12/18 S&P 500·저장장치 대비 열위(베타 조정 후에도 열위).

---

## 학습·복기

### 1. 직전 질문
- 직전 글: `posts/2026-12-17.html`(prev_post 요약 파일, commit 43628079), 날짜 2026-12-17, `data-research-cycle="us-2026-12-17-daily-cycle"`. 아래 조건·기준값·기한은 원장 기록에서 옮겼다.

| 가설 | 원장 기준(지지 / 약화) | 시작값 | 기한 | 12/18 결과 | 판정 |
|---|---|---|---|---|---|
| us-2026-12-11-ai-buildout-vs-chips-split | 전력 2종 − 광학 3종(12/11→12/18 종가) ≤ -6.55%p / ≥ +6.55%p; S&P 500 ±5% 이상이면 원인 판정 불가 | 12/11 종가 | 12/18 21:00Z | 전력 +15.354%(GEV +19.379, VRT +11.330), 광학 +17.537%(MRVL +17.694, COHR +14.662, LITE +20.253), 차이 **-2.182%p**; S&P 500 +3.328% | 방향·원인 판정 불가, 종료 (review us-2026-12-18-review-ai-buildout-final) |
| us-2026-12-14-nvidia-guarantor-financing-risk | NVDA − S&P 500(12/14→12/18) ≤ -4.78%p / ≥ +4.78%p; 원인엔 공급망 8종 > NVDA 필요 | 123.62 / 6,984.58 | 12/18 21:00Z | NVDA +14.237%(→141.22), S&P 500 +4.535%(→7,301.33), 차이 **+9.702%p**; 공급망 8종 +15.686%; XLK +9.844% | 방향 약화·원인 약화, 종료 (review …-nvidia-guarantor-final) |
| us-2026-12-15-micron-print-vs-memory-peak | MU − S&P 500(12/17→12/18) ≥ +3.95%p / ≤ -3.95%p; 원인엔 가이던스 > 직전 분기 실적 또는 가격 상승 지속 언급 | 859.81 / 7,196.60 | 12/18 21:00Z | MU -6.215%(→806.37), S&P 500 +1.455%, 차이 **-7.671%p**; 가이던스 680억 > FQ1 636.1억(보도)인데도 하락 | 방향 약화·원인 약화, 종료 (review …-micron-print-final) |
| us-2026-12-16-euro-growth-energy-vs-rate-gap | 12/18 16:00 ET 유로/달러 ≤ 1.0630 / ≥ 1.0711; 원인엔 미-독 2년 금리차 ≤ 173.6bp + 브렌트 ≥ 85.02 | 1.0670(12/16 컷) | 12/18 21:00Z | **1.0667**(-0.032%; 12/17 1.0731에서 -0.60%), 금리차 176.0bp(+2.4bp, 조건 미충족), 브렌트 88.10(충족); ECB 인상 전제 충족 | 방향·원인 판정 불가, 종료 (review …-euro-final) |
| us-2026-12-17-claims-cyber-distortion | 12/19주 계절조정 신규청구 속보 ≥ 188,000 / ≤ 174,000; 원인엔 7개 주 비계절조정 증가율 > 나머지 또는 12/12주 상향 수정 | 181,000 | 12/24 15:00Z(시험 12/23 13:30Z~) | 아직 발표 전. 새 증거: 피해 주 약 40개(WSJ 인용, CBS 12/18), CT 12/22 복구 예상, MD 12/18부터 대체 신청 | 열림 — 중간 리뷰 us-2026-12-18-review-claims-interim |

- 쓰기 주의: 방향이 틀린 두 건(엔비디아, 마이크론)은 "방향도 원인도 약화"다. 마이크론은 가이던스 조건 자체는 충족했는데 주가가 반대로 갔다 — "가이던스가 높으면 고점론이 늦춰진다"는 연결이 틀렸다는 점이 배운 것. 엔비디아는 보증 구조가 위험보다 수요 확인으로 읽혔다는 대안과 부합하지만, 수출 기대·반도체 급반등과 겹쳐 보증 뉴스 단독 효과는 분리 못함. 유로는 12/17에 약화 문턱을 넘었다가 12/18에 되돌려 최종은 판정 불가(중간 결과를 최종으로 쓰지 말 것).
- 12/17 글의 전략 판단(6개월 동결 전망, 무효화 조건: 12/23 실질 소비·근원 PCE 동반 강세, 1월 회의 뒤 내재금리 4.34% 하회 여부, 12월 근원 CPI ≥0.3%/≥0.4%)은 오늘 기한이 아니다. 오늘 내재금리 4.35%.

### 2. 오늘의 질문
- 관측: 실적·가이던스 상회에도 MU -6.22% vs S&P 500 +1.46%, 서울 메모리주 보합.
- 가설: 87% 마진 횡보(원가 상쇄)가 마이크론 고유의 수익성 정점으로 재평가됨 → 12/18→12/24 MU − S&P 500 ≤ -7.27%p, 원인엔 MU < 시게이트·웨스턴디지털 동일가중.
- 대안: 2세션 +15.2% 급등 뒤 분기 만기를 낀 포지션 정리 → ≥ +7.27%p 되돌림. 업종 전반 고점론이면 저장장치도 같은 폭으로 뒤져 구분 불가.
- 원장 id: `us-2026-12-18-micron-margin-plateau-vs-positioning`, test_start 2026-12-21T14:30Z, deadline 2026-12-24T21:00Z, prospective=true.

### 3. 계산 (재현 가능)
- (a) 기준폭: 입력 `data/history/market.jsonl` memory.Micron·indices.S&P 500 종가(12/18 행까지). 4세션 단순수익률 차 (MU−SPX)×100 의 절댓값을 9/25~12/18에 끝나는 60개 겹치는 창에서 평균 → **7.266%p**(중앙값 5.78%p). 명령: `python3 .research-drafts/us/2026-12-18/calc2.py`. 1일 차이 절댓값 60일 평균은 4.084%p(참고).
- (b) 오늘 차이: (806.37/859.81 − 7,301.33/7,196.60)×100 = -6.215 − 1.455 = **-7.671%p**(12/17·12/18 종가, 같은 날짜 정렬).
- (c) 복기 수치: `python3 .research-drafts/us/2026-12-18/calc.py` → 위 표 값(동일가중 단순평균, 반올림 전 값으로 계산).
- (d) 2년물 − 6개월 내재금리: (4.815 − 4.675)×100 = **14.0bp**(12/18; 12/17 (4.817−4.67)×100=14.7bp). 국채는 16:00 ET 컷, 선물 관측 시각은 날짜만 → 시각 불일치 한계.

### 4. 다음 시험
- 마이크론: 12/21~12/24 정규장 종가, MU vs S&P 500(±7.27%p) 및 vs 시게이트·웨스턴디지털 동일가중. 12/24 조기 폐장(13:00 ET).
- 청구: 노동부 12/19주 계절조정 속보치(12/24 08:30 ET 예정, calendar), 188,000 이상 지지 / 174,000 이하 약화, 7개 주 vs 나머지 비계절조정 증가율(약 40개 주 피해 보도로 대조군 오염 가능 — 해석 시 기록).
- 금리: 12/23 08:30 ET PCE·GDP 뒤 1월 회의 뒤 내재금리(ff_post_m1, 오늘 4.35%) — 직전 글 무효화 조건 4.34%.


## 미국 일간 가설 비교 (작성·검토용)
시장 판단 및 전략에서 당일 판단에 영향을 준 차이를 설명한다. 시장가격·설문·보도된 견해를 구분한다.
시장 기대가 미상이면 시장 예상과 달랐다고 쓰지 않는다. 가격 방향과 원인의 근거를 따로 대조하고,
경쟁 설명과 구분되는 공시·발표 근거가 없으면 원인을 유보한다. 동시 사건, 사전 유보 조건과 기한을 지킨다.
아래 비교는 종가 기준의 보조 분석이다. 기존 원장 판정을 바꾸지 않는다. 짧은 표본과 비교군 구성에 유의한다.
확인된 비교 방향과 추정의 한계를 관련 문단에 녹인다. 내부 계산 수치를 그대로 옮기지 않고 기존 출처 검사를 지킨다.
검토자는 근거 없는 인과 주장과 중간 결과를 최종 판정으로 쓴 문장을 바로잡는다.
2026-12-11~2026-12-18 미국 종가, 복수 종목은 동일가중. 전력설비 2종목의 수익률은 S&P 500 대비 우위, 광학·네트워킹 3종목 대비 열위. 20거래일 시장 베타 조정 후 우위, 일간 등락률 절댓값이 가장 큰 날(2026-11-23)을 추정에서 빼면 우위. 40거래일 시장 베타 조정 후 우위, 일간 등락률 절댓값이 가장 큰 날(2026-11-04)을 추정에서 빼면 우위.
2026-12-14~2026-12-18 미국 종가, 복수 종목은 동일가중. 엔비디아의 수익률은 S&P 500 대비 우위, 기술 업종 대비 우위. 기술 업종 ETF에 대상 종목이 포함될 수 있다. 20거래일 시장 베타 조정 후 열위, 일간 등락률 절댓값이 가장 큰 날(2026-11-23)을 추정에서 빼면 우위. 40거래일 시장 베타 조정 후 열위, 일간 등락률 절댓값이 가장 큰 날(2026-11-23)을 추정에서 빼면 우위. 추정 방식에 따라 부호가 바뀌어 종목 고유 요인으로 단정하기 어렵다.
2026-12-14~2026-12-18 미국 종가, 복수 종목은 동일가중. 엔비디아의 수익률은 S&P 500 대비 우위, 엔비디아 제외 공급망 8종목 대비 열위. 20거래일 시장 베타 조정 후 열위, 일간 등락률 절댓값이 가장 큰 날(2026-11-23)을 추정에서 빼면 우위. 40거래일 시장 베타 조정 후 열위, 일간 등락률 절댓값이 가장 큰 날(2026-11-23)을 추정에서 빼면 우위. 추정 방식에 따라 부호가 바뀌어 종목 고유 요인으로 단정하기 어렵다.
2026-12-17~2026-12-18 미국 종가, 복수 종목은 동일가중. 마이크론의 수익률은 S&P 500 대비 열위, 시게이트·웨스턴디지털 대비 열위. 20거래일 시장 베타 조정 후 열위, 일간 등락률 절댓값이 가장 큰 날(2026-11-23)을 추정에서 빼면 열위. 40거래일 시장 베타 조정 후 열위, 일간 등락률 절댓값이 가장 큰 날(2026-11-23)을 추정에서 빼면 열위.

## 미국 일간 근거 자료 (이전 거래일과 당일 구분)
과거 자료는 당시 보도와 전망의 근거다. 당일 발생한 일이나 지시로 취급하지 않는다.
전일 자체 전망 변경 조건 (data/macro.json policy_path.falsifier, 변경 이력 data/history/macro.jsonl): 12월 10일에 정한 전망 변경 기준을 유지한다. 12월 근원 CPI 전월비가 0.3% 이상이면 6개월 전망을 25bp 인상으로, 0.4% 이상이면 50bp 인상으로 바꾼다.

연준 경제전망 당시 기록 (2026-12-09): research/us/evidence/356da76f4716021afecfb858e26bf563925f520bfeee2f7f3912dc2644badd85

이전 거래일 2026-12-17 검색 요약 (원문 아님, research/us/evidence/9a9bedb0d9bd5b8659b8f01b511028152b5b4af59da582e37be99ad9d5a04f73)
# Web search result summaries — US session 2026-12-17 (observed 2026-12-18 06:00-06:30 UTC)

Originals not opened: WebFetch to finance.yahoo.com and www.cnbc.com failed (host not reachable from this session). Everything below is search-result summary text, attributed to the outlet named in the result.

## Session drivers
- Yahoo Finance live blog title (2026-12-17): "Stock market today: Nasdaq soars 4%, Dow and S&P 500 jump as Nvidia leads tech rally". https://finance.yahoo.com/markets/live/stock-market-today-thursday-december-17-dow-sp-500-nasdaq-lutnick-hearing-micron-earnings-on-deck-091548221.html
- Search summary (Yahoo/BigGo/misryoum): Nvidia and AMD up almost 12%, Broadcom nearly 8%, Intel 9%; SOXX and SMH each up more than 8%, best day since Nov. 23. Drivers cited: Anthropic talks to finance about $17B of Nvidia chips; China said Trump told Xi the US was willing to export more chips (White House unconfirmed). Lutnick testified before Senate Banking Committee on export controls.
- Reuters via investing.com (premarket): "Wall St futures rise as chips extend rally; Micron results awaited". https://za.investing.com/news/economy-news/wall-st-futures-rise-as-chips-extend-rally-micron-results-awaited-4633341
- CNBC live updates headline (after close): "Nasdaq-100 futures slide, dragged lower by Micron's post-earnings slump". https://www.cnbc.com/2026/12/17/stock-market-today-live-updates.html

## Anthropic / Nvidia financing
- Bloomberg first reported 2026-12-16 Anthropic in talks with lenders to raise about $17B to buy Nvidia chips; Apollo, Blackstone, Goldman Sachs discussing arranging; Nvidia would backstop about 25% by supporting the chips' future (residual) value (person familiar); first deal under Nvidia's $500B financing platform; no deal signed. Sources: business-standard https://www.business-standard.com/companies/news/anthropic-in-talks-for-17bn-financing-to-purchase-nvidia-ai-chips-126121601675_1.html ; disruptionbanking 2026-12-17 https://www.disruptionbanking.com/2026/12/17/anthropic-in-early-talks-for-17-billion-nvidia-chip-financing-under-500-billion-platform/ ; zerohedge https://www.zerohedge.com/technology/nvidias-500-billion-chip-financing-platform-finally-finds-taker-anthropic-seeks-17 ; Yahoo "Anthropic in talks to buy $17 billion in Nvidia chips".
- Search summary: Nvidia and other chip stocks led US stocks higher on Dec. 17 after the Bloomberg report.

## Rates
- CNBC 2026-12-17 "Treasury yields rise for a second day as stocks recover and oil climbs" https://www.cnbc.com/2026/12/17/treasury-yields-bonds-fed.html — 10Y up 10bp to 4.995%, 30Y ~5.38%; haven demand ebbed and oil rose (search summary).
- Newsquawk via zerohedge "Stocks rally in tech led rebound, weighing on bonds" https://www.zerohedge.com/markets/stocks-rally-tech-led-rebound-weighing-bonds-newsquawk-us-market-wrap
- Babypips recap 2026-12-17 https://www.babypips.com/news/daily-financial-forex-market-recap-2026-12-17
- Initial claims 181,000 vs forecasts 190,000-195,000 (sources differ); analysts said data may have been affected by cyberattacks (incomplete reporting).
- Import prices Nov +0.8% m/m vs Dow Jones consensus -0.2% (CNBC per search); telegram cites consensus -0.4%; y/y +9.7%; ex-petroleum y/y +6.7%.
- Hammack (Cleveland Fed) said Fed "will need to raise rates a few more times" next year — wording differs by source; no primary text found; dated Dec 17 only in one search summary and a telegram post. Unconfirmed.
- FedWatch: no Dec 17 reading found. Coinpaper: January hike odds above 80% (~82%) by Dec 14; gate.com/Jin10 71.2% (Dec 11). https://coinpaper.com/40397/us-dollar-index-hits-21-month-high-as-january-fed-rate-hike-odds-surge-above-80

## Claims / cyberattacks
- AP via local stations (2026-12-10/11): at least 17 state UI systems hit; 7 states took systems offline (Washington Post); NELP's Michele Evermore: "It will probably affect next week's initial claims numbers", possibly artificially low until agencies catch up. https://wjla.com/news/nation-world/cyberattacks-hit-at-least-17-state-unemployment-systems-forcing-portals-offline
- Next claims release (week ending Dec 19): third-party calendar lists Thursday Dec 24, 2026 8:30 ET (financecalendar.com); DOL rule: Thursday unless Thursday is a federal holiday. Christmas 2026 is Friday. Not confirmed on dol.gov. https://www.financecalendar.com/event/us-initial-jobless-claims-december-24-2026/

## Philly Fed / housing
- Philly Fed Dec 2.3 vs consensus 12.3 (finobird) or 12.0 (fxbrokertrust); 4th straight decline (Trading Economics); employment lowest since May; prices received "more than halved" (press); future activity lowest since Jan 2026. https://tradingeconomics.com/united-states/philadelphia-fed-manufacturing-index/news/610642 ; https://finobird.com/calendar/economic/us-u-s-philadelphia-fed-manufacturing-index-2026-12-17/ ; https://www.fxbrokertrust.com/insights/philadelphia-fed-manufacturing-index-falls-to-23-in-december-missing-forecasts
- Housing starts consensus: not found.

## Micron FQ1 2027 (after close 12/17)
- Revenue $63.61B (+366% y/y), adj EPS $39.93 vs ~38.34-38.44 expected; revenue vs ~62.12-62.16B expected. Q2 guide revenue $68B ± $1.5B, EPS ~$43.15 (CNBC) vs LSEG $67.64B / $42.33. Adj GM ~87% (StockAnalysis table), flat sequentially (one source). Management: HBM profitability after Jan 1 contract reset still below conventional DRAM (single source). Supply tight through 2027-2028 (CNBC summary). Buyback +$36B. After-hours: -4.3% at 4:15pm (StockAnalysis), -6% (Seeking Alpha), -8.16% to $789.63 (another report). https://stockanalysis.com/news/mu-q1-fy2027-earnings-beat/ ; https://seekingalpha.com/news/4684155-micron-retreats-6-after-hours-following-earnings-giving-back-some-recent-gains ; https://www.fxbrokertrust.com/insights/micron-fy2027-q1-revenue-hits-record-shares-slip-8-after-hours
- Some expected >$70B guide (FastStockNewsUSA telegram).

## Memory China LTA
- Telegram (aethersemiconductor) says Alibaba/ByteDance/Tencent are asking Samsung/SK hynix to cut LTA volumes and some prices; search found only October 2026 reports of the opposite (Chinese clouds seeking 10-year LTAs). Unconfirmed.

## Movers
- Accenture (ACN -3.13%): no Dec 17, 2026 report found (results returned June 2026 and Q4 FY26 coverage). No confirmed catalyst.
- Moderna (MRNA +9.61%): no Dec 17 report found. No confirmed catalyst.
- Alphabet (GOOGL +5.23%): no Dec 17 report found. No confirmed catalyst.
- Eli Lilly (LLY -0.46%): no Dec 17 report found.

## Europe
- CNBC 2026-12-17: ECB hiked 2.5%→2.75%; BoE held at 4% (5-4), market had priced >80% hike. https://www.cnbc.com/2026/12/17/boe-ecb-fed-interest-rates.html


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


STEP 1 research ledger (source material):
{"alternative":"반도체지수 2세션 +15.2% 급등과 분기 옵션 만기 뒤 차익 실현·포지션 재조정이 하락을 키웠고, 실적 내용(매출·가이던스 상회)은 견조하다. 그렇다면 만기가 지난 다음 주 마이크론은 S&P 500을 7.27%p 이상 앞서 되돌린다. 또는 업종 전반 고점론이라면 웨스턴디지털·시게이트도 같은 폭으로 뒤져 마이크론 고유 요인과 구분되지 않는다.","data_cutoff":"2026-12-18T22:32:00+00:00","deadline":"2026-12-24T21:00:00+00:00","difference":"Wells Fargo 등은 메모리 업종 전체의 심리·마진 정점으로 읽고, 장 전 보도는 급반등 뒤 기술적 정리 가능성을 거론한다. 우리는 마이크론 고유의 마진 횡보가 핵심이라 보고, 기술적 정리라면 다음 주 되돌림이 나와야 하는데 나오지 않는다고 본다. 시장 기대치(옵션 내재 변동폭)는 모르므로 기대 격차 자체는 측정하지 못한다.","execution_status":"watch","expectation":{"description":"옵션 내재 변동폭·컨센서스 원문은 수집하지 않아 가격이 무엇을 반영하는지 모른다. 서술은 갈린다: Wells Fargo 하향(메모리 심리·마진 정점), Bernstein 'underwhelming' HBM 전망, Susquehanna 장기 마진 70~75% 수렴 예상, Reuters의 수출통제·중국·데이터센터 규제 역풍 vs Wedbush의 과매도 종목 반등 서술과 반도체지수 2세션 +15.2% 뒤 기술적 요인(숏커버·연말 포지션·분기 만기 재조정, 장 전 보도). 모두 검색 요약, 원문 미열람.","horizon":"2026-12-21~2026-12-24(4세션, 12/24 조기 폐장)","instrument":"마이크론(MU) 일간 종가 대비 S&P 500 일간 종가","kind":"narrative","source_ids":["web_search"]},"hash":"54639c5485b544aaf5bda2032bb4846fb65de7ee59dedb4a5f2059a3ac6241bb","id":"us-2026-12-18-micron-margin-plateau-vs-positioning","input_hash":"5c49f9997652c9621390fb3e7d0ed32c774aac9f92b9e3ea04cc3aa8e7d300ab","invalidation":"같은 차이가 +7.27%p 이상이면 견해가 약해지고 포지션 정리 되돌림 대안이 지지된다. 그 사이는 판정 불가. 12/18 또는 12/24 정본 종가 중 마이크론·S&P 500 하나라도 없으면 판정 불가. 같은 기간 S&P 500 누적 변화 절댓값이 5% 이상이면 메커니즘은 판정 불가로 두고 방향만 기록. 방향이 지지돼도 저장장치 2종이 마이크론과 같거나 더 크게 뒤지면 업종 전반 고점론과 구분되지 않아 메커니즘은 판정 불가. 12/21 앤트로픽 나스닥100 편입, 12/23 PCE·GDP, 12/24 조기 폐장(13:00 ET)과 연말 얇은 거래, 새 수출통제·중국 관련 발표는 보정하지 않고 기록한다. 일간 종가 비교이며 장중 반응은 재지 않는다. 기준폭이 실적 시즌 고변동 창을 포함해 클 수 있다.","market":"us","mechanism":"가격 상승분이 원가·비용으로 상쇄돼 마진이 87%에서 멈추면, 매출 증가만으로 주당이익 상향 폭이 줄어 실적 기대를 이끌던 '가격→마진' 연결이 끊긴다. 이 재평가는 하루로 끝나지 않고 후속 추정치 조정과 함께 이어진다.","observation":"12/18 종가: 마이크론 806.37달러 -6.215%, S&P 500 +1.455%(차이 -7.671%p), 웨스턴디지털 -3.929%, 시게이트 -2.728%, 엔비디아 +2.504%. 같은 날 서울 종가(마이크론 시간외 하락 뒤 열린 세션) 삼성전자 -0.50%, SK하이닉스 +0.08%. 필라델피아 반도체지수 -0.2%, 직전 2세션 +15.2%(2002년 11월 이후 최대, Reuters). 마이크론 FQ1 매출 636.1억 달러, FQ2 가이던스 680억±15억 달러(애널리스트 평균 673억, 일부 700억 초과, Bloomberg), 매출총이익률 약 87%로 3분기 연속 횡보·FY27 잔여 분기 유사 전망, CFO는 원가·램프업·성과급이 가격 상승 효과를 대부분 상쇄한다고 설명(검색 요약). 12/18 분기 옵션 만기. MU−S&P 500 4세션 차이 절댓값 평균 7.27%p(중앙값 5.78%p, 9/25~12/18에 끝나는 60개 겹치는 창).","our_view":"하락은 실적 직후 포지션 정리보다 마이크론의 가격 상승이 더는 마진 개선으로 이어지지 않는다는 재평가를 반영한다. 서울 메모리주가 시간외 하락 뒤에도 거의 움직이지 않아 업종 전반 고점론보다 마이크론 고유 요인(원가 상쇄·중국·수출통제 노출) 쪽에 무게를 둔다. 그래서 12/18 종가→12/24 종가 마이크론 수익률이 S&P 500보다 7.27%p 이상 낮다.","previous_hash":"33a0ec895c50afda5ee89995c61b8e79dd6f2d3623f8346c2f0822b85abf4371","prospective":true,"question":"실적·가이던스가 예상을 넘었는데도 마이크론이 12/18 S&P 500보다 7.67%p 뒤졌다. 이 하락이 마이크론 고유의 수익성 정점(가격 상승이 원가로 상쇄되는 87% 마진 횡보)을 반영한다면 다음 주 반도체 흐름과 무관하게 상대 약세가 이어지고, 반도체지수 2세션 +15.2% 뒤 분기 만기를 낀 포지션 정리라면 되돌려지는가","recorded_at":"2026-12-18T22:33:36.795210+00:00","report_date":"2026-12-18","sources":[{"id":"market_data","observed_at":"2026-12-18T22:05:00+00:00","provenance":"data/market_data.json collect run 50395782899-1 report_date 2026-12-18, complete=true, commit bd56c0f4 (indices/stocks Yahoo daily close; yields naver 16:00 ET cut; FX/commodities close_1600_et)","published_at":"2026-12-18T22:01:53+00:00","sha256":"98a599a88c8734431430ab88d610bfa3e49252f45e751fcded3e50b0649d8fc3","snapshot":"evidence/98a599a88c8734431430ab88d610bfa3e49252f45e751fcded3e50b0649d8fc3"},{"id":"history","observed_at":"2026-12-18T22:05:00+00:00","provenance":"data/history/market.jsonl daily rows through 2026-12-18 (collect run 50395782899-1, commit bd56c0f4)","published_at":"2026-12-18T22:01:53+00:00","sha256":"2ddcaf4b069ab8a2b8dfb86ac7c76ec1f81f8ff52a940fb3861caa6ee94aeb80","snapshot":"evidence/2ddcaf4b069ab8a2b8dfb86ac7c76ec1f81f8ff52a940fb3861caa6ee94aeb80"},{"id":"calc2_out","observed_at":"2026-12-18T22:25:00+00:00","provenance":"output of .research-drafts/us/2026-12-18/calc2.py (MU−S&P 500 4-session gap threshold; input data/history/market.jsonl through 2026-12-18)","published_at":"2026-12-18T22:25:00+00:00","sha256":"8ad64cce582758ef95805c1359681b360bbec348ede1b203e076c6ae997700c2","snapshot":"evidence/8ad64cce582758ef95805c1359681b360bbec348ede1b203e076c6ae997700c2"},{"id":"calc2_script","observed_at":"2026-12-18T22:25:00+00:00","provenance":"threshold script: mean absolute 4-session MU−S&P 500 simple-return gap over 60 overlapping windows","published_at":"2026-12-18T22:25:00+00:00","sha256":"e3ffdad209bd51b2988ab0a36e1f02558bd51b8d4f79d50b8788e63e3626d02b","snapshot":"evidence/e3ffdad209bd51b2988ab0a36e1f02558bd51b8d4f79d50b8788e63e3626d02b"},{"id":"web_search","observed_at":"2026-12-18T22:30:00+00:00","provenance":"web search result summaries for 2026-12-18 session (Reuters via investing.com/kfgo/finwire, Bloomberg, Yahoo Finance, gurufocus, ad-hoc-news, Benzinga, unusualwhales, CNBC, Advisor Perspectives, stockanalysis, fxstreet, dailypolitical); originals not opened (fetch blocked)","published_at":"2026-12-18T21:00:00+00:00","sha256":"38f7dc57ad3a1d7fdfd96e6998a7192066d6c679550c7fcf2fac8038884cb754","snapshot":"evidence/38f7dc57ad3a1d7fdfd96e6998a7192066d6c679550c7fcf2fac8038884cb754"},{"id":"us_comparison_v1","observed_at":"2026-12-18T22:28:00+00:00","provenance":"comparison design: Micron vs storage peers (Seagate, Western Digital) from 2026-12-18 close; chosen because storage names share the memory-cycle narrative but not Micron's gross-margin guidance or DRAM China export exposure; actual prices from data/history/market.jsonl","published_at":"2026-12-18T22:28:00+00:00","sha256":"ea1a66b11e648b1efbcd3899ca65e3926504bd75e8938658bd95e431267821f6","snapshot":"evidence/ea1a66b11e648b1efbcd3899ca65e3926504bd75e8938658bd95e431267821f6"}],"stage":"insight","support":"12/18 종가→12/24 종가 마이크론(MU) 단순수익률 − S&P 500 단순수익률이 -7.27%p 이하이면 견해를 지지한다(기준폭 = 9/25~12/18에 끝나는 60개 4세션 겹치는 창의 차이 절댓값 평균 7.266%p). 메커니즘 지지에는 같은 기간 마이크론 수익률이 시게이트·웨스턴디지털 같은 비중 수익률보다 낮다는 확인이 함께 필요하다(업종 베타가 아닌 마이크론 고유 경로).","test_start_at":"2026-12-21T14:30:00+00:00","title":"마이크론 실적 뒤 하락 — 마진 횡보 재평가인가, 급반등 뒤 포지션 정리인가","type":"hypothesis"}
{"data_cutoff":"2026-12-18T22:32:00+00:00","direction":"undecidable","hash":"80b16311455983df859564b8f5c86ca30caee182b36ee3777434f04a780a889d","hypothesis_id":"us-2026-12-11-ai-buildout-vs-chips-split","id":"us-2026-12-18-review-ai-buildout-final","input_hash":"c6f2d05e6be54f8d23e7dbf318f00db088db14024e2db5b0b4a17552149aed6a","market":"us","mechanism":"undecidable","performance":{"reason":"관찰 단계 가설로 포지션·실현 손익이 없다.","status":"unavailable"},"previous_hash":"54639c5485b544aaf5bda2032bb4846fb65de7ee59dedb4a5f2059a3ac6241bb","rationale":"결론일(12/18 종가) 판정. 사전 기준을 그대로 적용한다. 12/11 종가→12/18 종가 전력 2종 같은 비중 +15.354%(GE 버노바 +19.379%, 버티브 +11.330%), 광학·네트워킹 3종 +17.537%(마벨 +17.694%, 코히런트 +14.662%, 루멘텀 +20.253%), 차이 -2.182%p로 지지 문턱 -6.55%p와 약화 문턱 +6.55%p 사이여서 방향은 판정 불가다. S&P 500은 같은 기간 +3.328%로 ±5% 조건 밖, 5종 정본 종가 모두 있다. 경로상 차이는 12/16까지 +2.619%p, 12/17 -3.553%p, 12/18 -2.182%p로 부호가 바뀌어 일관된 전력 열위가 나타나지 않았다. 판정 불가 사유: 두 설명이 같은 결과를 예측한 구간 — 두 묶음 모두 반도체 이틀 급반등(필라델피아 반도체지수 2세션 +15.2%, Reuters)과 함께 크게 올라 자금조달 제약 경로와 고베타 되돌림 대안을 가르지 못했다. 엔스케일 자금조달 마감·엔비디아 보증 합의 보도는 기간 중 확인하지 못했다(검색 요약 기준). 다음에 확인할 자료: 데이터센터 건설 자금 조달·공사 재개 공시. 이 가설을 닫는다.","recorded_at":"2026-12-18T22:33:36.913904+00:00","report_date":"2026-12-18","sources":[{"id":"market_data","observed_at":"2026-12-18T22:05:00+00:00","provenance":"data/market_data.json collect run 50395782899-1 report_date 2026-12-18, complete=true, commit bd56c0f4 (indices/stocks Yahoo daily close; yields naver 16:00 ET cut; FX/commodities close_1600_et)","published_at":"2026-12-18T22:01:53+00:00","sha256":"98a599a88c8734431430ab88d610bfa3e49252f45e751fcded3e50b0649d8fc3","snapshot":"evidence/98a599a88c8734431430ab88d610bfa3e49252f45e751fcded3e50b0649d8fc3"},{"id":"history","observed_at":"2026-12-18T22:05:00+00:00","provenance":"data/history/market.jsonl daily rows through 2026-12-18 (collect run 50395782899-1, commit bd56c0f4)","published_at":"2026-12-18T22:01:53+00:00","sha256":"2ddcaf4b069ab8a2b8dfb86ac7c76ec1f81f8ff52a940fb3861caa6ee94aeb80","snapshot":"evidence/2ddcaf4b069ab8a2b8dfb86ac7c76ec1f81f8ff52a940fb3861caa6ee94aeb80"},{"id":"calc_out","observed_at":"2026-12-18T22:20:00+00:00","provenance":"output of .research-drafts/us/2026-12-18/calc.py (input data/history/market.jsonl incl. 2026-12-18 row)","published_at":"2026-12-18T22:20:00+00:00","sha256":"de486d7402550dfc3a98bd761307a92b753fdb40a63ba8b3b5491d152d560acc","snapshot":"evidence/de486d7402550dfc3a98bd761307a92b753fdb40a63ba8b3b5491d152d560acc"},{"id":"calc_script","observed_at":"2026-12-18T22:20:00+00:00","provenance":"arithmetic script for review closes (simple returns, equal-weight baskets)","published_at":"2026-12-18T22:20:00+00:00","sha256":"67d8ef410dc0ba15b7dc9df556394716ff99e4a2777a02908ca2f792586dd15f","snapshot":"evidence/67d8ef410dc0ba15b7dc9df556394716ff99e4a2777a02908ca2f792586dd15f"},{"id":"web_search","observed_at":"2026-12-18T22:30:00+00:00","provenance":"web search result summaries for 2026-12-18 session (Reuters via investing.com/kfgo/finwire, Bloomberg, Yahoo Finance, gurufocus, ad-hoc-news, Benzinga, unusualwhales, CNBC, Advisor Perspectives, stockanalysis, fxstreet, dailypolitical); originals not opened (fetch blocked)","published_at":"2026-12-18T21:00:00+00:00","sha256":"38f7dc57ad3a1d7fdfd96e6998a7192066d6c679550c7fcf2fac8038884cb754","snapshot":"evidence/38f7dc57ad3a1d7fdfd96e6998a7192066d6c679550c7fcf2fac8038884cb754"}],"status":"closed","type":"review"}
{"data_cutoff":"2026-12-18T22:32:00+00:00","direction":"weakened","hash":"8ddf42ef81488a3b7a80bf4a44f1430d64f7b57b6b5e4547e97517be73d7b2e3","hypothesis_id":"us-2026-12-14-nvidia-guarantor-financing-risk","id":"us-2026-12-18-review-nvidia-guarantor-final","input_hash":"310f72a6ab7d2130a1df282389e47012b8378280749008da97687400af76c551","market":"us","mechanism":"weakened","performance":{"reason":"관찰 단계 가설로 포지션·실현 손익이 없다.","status":"unavailable"},"previous_hash":"80b16311455983df859564b8f5c86ca30caee182b36ee3777434f04a780a889d","rationale":"결론일(12/18 종가) 판정. 12/14 종가 123.62달러→12/18 종가 141.22달러 엔비디아 +14.237%, S&P 500 6,984.58→7,301.33 +4.535%, 차이 +9.702%p로 약화 문턱 +4.78%p를 넘었다. S&P 500 누적 변화 4.535%는 ±5% 조건 밖이라 메커니즘 판정에 시장 전반 조항은 적용되지 않는다. 메커니즘: 공급망 8종 같은 비중 +15.686%로 엔비디아보다 높아 '다른 공급사가 엔비디아를 앞선다'는 보조 조건은 충족됐지만, 엔비디아 자체가 시장을 크게 앞서 '자금조달 위험의 가격 부담이 엔비디아에 집중된다'는 핵심 경로와 반대로 움직였다. 기술 업종 ETF(XLK) +9.844%도 엔비디아보다 낮았다(XLK에 엔비디아 포함 가능). 12/17 앤트로픽의 약 170억 달러 차입 협상(엔비디아 잔존가치 약 25% 보증 조건, 보도)과 루트닉 증언·대중 수출 기대가 같은 날 겹쳐, 보증 구조가 위험보다 수요 확인으로 읽혔다는 대안 쪽 해석과 부합한다. 다만 수출 기대와 반도체 이틀 급반등이 겹쳐 보증 뉴스의 단독 효과는 분리하지 못한다. 방향 약화, 메커니즘 약화로 닫는다. 성과 수치는 계산하지 않는다.","recorded_at":"2026-12-18T22:33:37.026863+00:00","report_date":"2026-12-18","sources":[{"id":"market_data","observed_at":"2026-12-18T22:05:00+00:00","provenance":"data/market_data.json collect run 50395782899-1 report_date 2026-12-18, complete=true, commit bd56c0f4 (indices/stocks Yahoo daily close; yields naver 16:00 ET cut; FX/commodities close_1600_et)","published_at":"2026-12-18T22:01:53+00:00","sha256":"98a599a88c8734431430ab88d610bfa3e49252f45e751fcded3e50b0649d8fc3","snapshot":"evidence/98a599a88c8734431430ab88d610bfa3e49252f45e751fcded3e50b0649d8fc3"},{"id":"history","observed_at":"2026-12-18T22:05:00+00:00","provenance":"data/history/market.jsonl daily rows through 2026-12-18 (collect run 50395782899-1, commit bd56c0f4)","published_at":"2026-12-18T22:01:53+00:00","sha256":"2ddcaf4b069ab8a2b8dfb86ac7c76ec1f81f8ff52a940fb3861caa6ee94aeb80","snapshot":"evidence/2ddcaf4b069ab8a2b8dfb86ac7c76ec1f81f8ff52a940fb3861caa6ee94aeb80"},{"id":"calc_out","observed_at":"2026-12-18T22:20:00+00:00","provenance":"output of .research-drafts/us/2026-12-18/calc.py (input data/history/market.jsonl incl. 2026-12-18 row)","published_at":"2026-12-18T22:20:00+00:00","sha256":"de486d7402550dfc3a98bd761307a92b753fdb40a63ba8b3b5491d152d560acc","snapshot":"evidence/de486d7402550dfc3a98bd761307a92b753fdb40a63ba8b3b5491d152d560acc"},{"id":"calc_script","observed_at":"2026-12-18T22:20:00+00:00","provenance":"arithmetic script for review closes (simple returns, equal-weight baskets)","published_at":"2026-12-18T22:20:00+00:00","sha256":"67d8ef410dc0ba15b7dc9df556394716ff99e4a2777a02908ca2f792586dd15f","snapshot":"evidence/67d8ef410dc0ba15b7dc9df556394716ff99e4a2777a02908ca2f792586dd15f"},{"id":"web_search","observed_at":"2026-12-18T22:30:00+00:00","provenance":"web search result summaries for 2026-12-18 session (Reuters via investing.com/kfgo/finwire, Bloomberg, Yahoo Finance, gurufocus, ad-hoc-news, Benzinga, unusualwhales, CNBC, Advisor Perspectives, stockanalysis, fxstreet, dailypolitical); originals not opened (fetch blocked)","published_at":"2026-12-18T21:00:00+00:00","sha256":"38f7dc57ad3a1d7fdfd96e6998a7192066d6c679550c7fcf2fac8038884cb754","snapshot":"evidence/38f7dc57ad3a1d7fdfd96e6998a7192066d6c679550c7fcf2fac8038884cb754"}],"status":"closed","type":"review"}
{"data_cutoff":"2026-12-18T22:32:00+00:00","direction":"weakened","hash":"666aade8ed26c00c9288475e9b9b7f868f9b1890a6c3a586f1c846d03c15dd7d","hypothesis_id":"us-2026-12-15-micron-print-vs-memory-peak","id":"us-2026-12-18-review-micron-print-final","input_hash":"f08738bcc622312356d9f3a32699cfdf99d8dde5e44933c86e4483e782b844ac","market":"us","mechanism":"weakened","performance":{"reason":"관찰 단계 가설로 포지션·실현 손익이 없다.","status":"unavailable"},"previous_hash":"8ddf42ef81488a3b7a80bf4a44f1430d64f7b57b6b5e4547e97517be73d7b2e3","rationale":"결론일(12/18 종가) 판정. 12/17 종가 859.81달러→12/18 종가 806.37달러 마이크론 -6.215%, S&P 500 +1.455%, 차이 -7.671%p로 약화 문턱 -3.95%p를 넘었다. 실적은 12/17 장 마감 뒤 나왔고 두 정본 종가가 모두 있다. 메커니즘: 사전 기준의 첫 조건(다음 분기 매출 가이던스가 직전 분기 실적을 웃돈다)은 충족됐다 — FQ2 가이던스 680억±15억 달러 vs FQ1 실적 636.1억 달러(보도). 그러나 가이던스 충족에도 주가가 크게 뒤졌다. 보도된 하락 사유는 매출총이익률 약 87%가 3분기 연속 횡보하고 FY27 잔여 분기도 비슷하다는 가이던스(CFO: 원가·램프업 비용·성과급이 가격 상승 효과를 대부분 상쇄), 일부 700억 달러를 넘던 매출 기대(Bloomberg), Wells Fargo의 Equal Weight 하향(메모리 심리·마진 정점), Bernstein의 'underwhelming' HBM 전망, Reuters가 전한 수출통제·중국 약세·데이터센터 규제 역풍이다(모두 검색 요약, 원문 미열람). '가이던스가 높으면 고점론이 늦춰진다'는 연결이 성립하지 않았으므로 메커니즘도 약화로 본다. 동시 요인: 분기 옵션 만기, 반도체지수 직전 2세션 +15.2%(Reuters) 뒤 차익 실현 가능성은 분리하지 못했다. 웨스턴디지털 -3.929%, 시게이트 -2.728%. 기준폭(평소 하루 격차)이 실적일에는 작을 수 있다는 사전 단서는 결론을 바꾸지 않는다(차이가 문턱의 약 2배). 이 가설을 닫는다.","recorded_at":"2026-12-18T22:33:37.140601+00:00","report_date":"2026-12-18","sources":[{"id":"market_data","observed_at":"2026-12-18T22:05:00+00:00","provenance":"data/market_data.json collect run 50395782899-1 report_date 2026-12-18, complete=true, commit bd56c0f4 (indices/stocks Yahoo daily close; yields naver 16:00 ET cut; FX/commodities close_1600_et)","published_at":"2026-12-18T22:01:53+00:00","sha256":"98a599a88c8734431430ab88d610bfa3e49252f45e751fcded3e50b0649d8fc3","snapshot":"evidence/98a599a88c8734431430ab88d610bfa3e49252f45e751fcded3e50b0649d8fc3"},{"id":"history","observed_at":"2026-12-18T22:05:00+00:00","provenance":"data/history/market.jsonl daily rows through 2026-12-18 (collect run 50395782899-1, commit bd56c0f4)","published_at":"2026-12-18T22:01:53+00:00","sha256":"2ddcaf4b069ab8a2b8dfb86ac7c76ec1f81f8ff52a940fb3861caa6ee94aeb80","snapshot":"evidence/2ddcaf4b069ab8a2b8dfb86ac7c76ec1f81f8ff52a940fb3861caa6ee94aeb80"},{"id":"calc_out","observed_at":"2026-12-18T22:20:00+00:00","provenance":"output of .research-drafts/us/2026-12-18/calc.py (input data/history/market.jsonl incl. 2026-12-18 row)","published_at":"2026-12-18T22:20:00+00:00","sha256":"de486d7402550dfc3a98bd761307a92b753fdb40a63ba8b3b5491d152d560acc","snapshot":"evidence/de486d7402550dfc3a98bd761307a92b753fdb40a63ba8b3b5491d152d560acc"},{"id":"calc_script","observed_at":"2026-12-18T22:20:00+00:00","provenance":"arithmetic script for review closes (simple returns, equal-weight baskets)","published_at":"2026-12-18T22:20:00+00:00","sha256":"67d8ef410dc0ba15b7dc9df556394716ff99e4a2777a02908ca2f792586dd15f","snapshot":"evidence/67d8ef410dc0ba15b7dc9df556394716ff99e4a2777a02908ca2f792586dd15f"},{"id":"web_search","observed_at":"2026-12-18T22:30:00+00:00","provenance":"web search result summaries for 2026-12-18 session (Reuters via investing.com/kfgo/finwire, Bloomberg, Yahoo Finance, gurufocus, ad-hoc-news, Benzinga, unusualwhales, CNBC, Advisor Perspectives, stockanalysis, fxstreet, dailypolitical); originals not opened (fetch blocked)","published_at":"2026-12-18T21:00:00+00:00","sha256":"38f7dc57ad3a1d7fdfd96e6998a7192066d6c679550c7fcf2fac8038884cb754","snapshot":"evidence/38f7dc57ad3a1d7fdfd96e6998a7192066d6c679550c7fcf2fac8038884cb754"}],"status":"closed","type":"review"}
{"data_cutoff":"2026-12-18T22:32:00+00:00","direction":"undecidable","hash":"a36b7258a4ddfac9e4d9f15c5820287ce6ccd6895abe9a351c3498680736db65","hypothesis_id":"us-2026-12-16-euro-growth-energy-vs-rate-gap","id":"us-2026-12-18-review-euro-final","input_hash":"79f8c5a5df39799e0dc762660b18182d285ebfdfa3ed8d5c927843e71c46c172","market":"us","mechanism":"undecidable","performance":{"reason":"관찰 단계 가설로 포지션·실현 손익이 없다.","status":"unavailable"},"previous_hash":"666aade8ed26c00c9288475e9b9b7f868f9b1890a6c3a586f1c846d03c15dd7d","rationale":"결론일(12/18 16:00 ET 컷) 판정. 유로/달러 12/18 컷 1.0667(basis close_1600_et)은 12/16 컷 1.0670 대비 -0.032%로 지지 문턱 1.0630과 약화 문턱 1.0711 사이여서 방향은 판정 불가다. 12/17 컷 1.0731은 약화 문턱을 넘었으나 12/18 하루 -0.597% 되돌렸다(중간 결과는 판정에 쓰지 않는다). ECB 12/17 인상(2.50→2.75%) 전제는 충족됐다. 메커니즘 조건: 브렌트 12/18 컷 88.10달러로 12/16 85.02달러 이상(충족), 미국-독일 2년물 금리차 176.0bp(macro_lens, 미국 16:00 ET 컷 vs 독일 현지 마감)로 12/16 173.6bp 이하 조건은 미충족(+2.4bp, 5bp 미만이라 금리차 경로 배제 조항은 해당 없음). 방향이 판정 불가라 메커니즘도 판정 불가. 동시 사건: 12/18 일본은행 1.50% 인상(7대2), 달러지수 +0.41%(8주 연속 주간 상승 전망 보도), 미시간대 확정치 56.4. 판정 불가 사유: 결과가 두 문턱 사이(필수 자료 공백 아님). 이틀 환율로 성장·에너지 요인을 분리할 수 없다는 사전 한계도 그대로다. 이 가설을 닫는다.","recorded_at":"2026-12-18T22:33:37.262100+00:00","report_date":"2026-12-18","sources":[{"id":"market_data","observed_at":"2026-12-18T22:05:00+00:00","provenance":"data/market_data.json collect run 50395782899-1 report_date 2026-12-18, complete=true, commit bd56c0f4 (indices/stocks Yahoo daily close; yields naver 16:00 ET cut; FX/commodities close_1600_et)","published_at":"2026-12-18T22:01:53+00:00","sha256":"98a599a88c8734431430ab88d610bfa3e49252f45e751fcded3e50b0649d8fc3","snapshot":"evidence/98a599a88c8734431430ab88d610bfa3e49252f45e751fcded3e50b0649d8fc3"},{"id":"history","observed_at":"2026-12-18T22:05:00+00:00","provenance":"data/history/market.jsonl daily rows through 2026-12-18 (collect run 50395782899-1, commit bd56c0f4)","published_at":"2026-12-18T22:01:53+00:00","sha256":"2ddcaf4b069ab8a2b8dfb86ac7c76ec1f81f8ff52a940fb3861caa6ee94aeb80","snapshot":"evidence/2ddcaf4b069ab8a2b8dfb86ac7c76ec1f81f8ff52a940fb3861caa6ee94aeb80"},{"id":"macro_lens","observed_at":"2026-12-18T22:05:00+00:00","provenance":"data/macro_lens.json report_date 2026-12-18 (spread_de_2y 16:00 ET cut vs German local close, ff_* fed funds futures rows; observed_at date only)","published_at":"2026-12-18T22:01:53+00:00","sha256":"32b09643fdd7dd6312f5ea74f68e92bda9078fbd51902bbf1a57cff8f60b0555","snapshot":"evidence/32b09643fdd7dd6312f5ea74f68e92bda9078fbd51902bbf1a57cff8f60b0555"},{"id":"calc_out","observed_at":"2026-12-18T22:20:00+00:00","provenance":"output of .research-drafts/us/2026-12-18/calc.py (input data/history/market.jsonl incl. 2026-12-18 row)","published_at":"2026-12-18T22:20:00+00:00","sha256":"de486d7402550dfc3a98bd761307a92b753fdb40a63ba8b3b5491d152d560acc","snapshot":"evidence/de486d7402550dfc3a98bd761307a92b753fdb40a63ba8b3b5491d152d560acc"},{"id":"calc_script","observed_at":"2026-12-18T22:20:00+00:00","provenance":"arithmetic script for review closes (simple returns, equal-weight baskets)","published_at":"2026-12-18T22:20:00+00:00","sha256":"67d8ef410dc0ba15b7dc9df556394716ff99e4a2777a02908ca2f792586dd15f","snapshot":"evidence/67d8ef410dc0ba15b7dc9df556394716ff99e4a2777a02908ca2f792586dd15f"},{"id":"web_search","observed_at":"2026-12-18T22:30:00+00:00","provenance":"web search result summaries for 2026-12-18 session (Reuters via investing.com/kfgo/finwire, Bloomberg, Yahoo Finance, gurufocus, ad-hoc-news, Benzinga, unusualwhales, CNBC, Advisor Perspectives, stockanalysis, fxstreet, dailypolitical); originals not opened (fetch blocked)","published_at":"2026-12-18T21:00:00+00:00","sha256":"38f7dc57ad3a1d7fdfd96e6998a7192066d6c679550c7fcf2fac8038884cb754","snapshot":"evidence/38f7dc57ad3a1d7fdfd96e6998a7192066d6c679550c7fcf2fac8038884cb754"},{"id":"news","observed_at":"2026-12-18T22:10:00+00:00","provenance":"excerpts of data/news/2026-12-18.json (CBS News, Fortune, BBC, CNBC; URLs per item)","published_at":"2026-12-18T21:00:00+00:00","sha256":"04e569848e45cea13e663d1254ab4f855be4b40474ab634049acce706889065f","snapshot":"evidence/04e569848e45cea13e663d1254ab4f855be4b40474ab634049acce706889065f"}],"status":"closed","type":"review"}
{"data_cutoff":"2026-12-18T22:32:00+00:00","direction":"undecidable","hash":"5b761c4343ed22fdde33f93685ec51c637683b6812611f6496661b45930da112","hypothesis_id":"us-2026-12-17-claims-cyber-distortion","id":"us-2026-12-18-review-claims-interim","input_hash":"5d1284c2bdfd2993afbeb263689c4f72bdacd438ead282a676feabaac842c153","market":"us","mechanism":"undecidable","performance":{"reason":"관찰 단계 가설로 포지션·실현 손익이 없다.","status":"unavailable"},"previous_hash":"a36b7258a4ddfac9e4d9f15c5820287ce6ccd6895abe9a351c3498680736db65","rationale":"중간 기록(판정 아님). 시험은 12/23 13:30Z~12/24 15:00Z 노동부 속보치로 한다. 새 증거: CBS News(12/18)가 월스트리트저널을 인용해 사이버 공격이 약 40개 주 실업보험 시스템에 영향을 미쳤다고 보도했고, 노동부는 피해 주 수를 확인하지 않았다. 코네티컷은 다음 주 화요일(12/22) 복구 예상, 메릴랜드는 12/18부터 시스템 밖 주간 신청 방법 3가지를 도입했다. 영향: 가설의 메커니즘 비교(접속 제한 7개 주 vs 나머지)는 나머지 지역에도 피해 주가 섞였을 수 있어 대조군이 오염될 수 있다. 사전 기준은 바꾸지 않는다 — 메커니즘 비교 결과를 해석할 때 이 한계를 기록한다. 방향 기준(188,000 이상 지지, 174,000 이하 약화)은 그대로다. 12/19주 청구 설문 예상은 아직 확보하지 못했다.","recorded_at":"2026-12-18T22:33:37.371394+00:00","report_date":"2026-12-18","sources":[{"id":"news","observed_at":"2026-12-18T22:10:00+00:00","provenance":"excerpts of data/news/2026-12-18.json (CBS News, Fortune, BBC, CNBC; URLs per item)","published_at":"2026-12-18T21:00:00+00:00","sha256":"04e569848e45cea13e663d1254ab4f855be4b40474ab634049acce706889065f","snapshot":"evidence/04e569848e45cea13e663d1254ab4f855be4b40474ab634049acce706889065f"}],"status":"open","type":"review"}
{"candidate_ids":["us-2026-12-18-micron-margin-plateau-vs-positioning"],"central_questions":["마이크론은 FQ1 실적과 FQ2 매출 가이던스(680억 달러)가 예상을 넘었는데도 12/18 -6.22%로 S&P 500(+1.46%)보다 7.67%p 뒤졌고 웨스턴디지털·시게이트도 밀렸지만, 같은 날 서울의 삼성전자·SK하이닉스는 거의 움직이지 않았다. 매출총이익률 87% 3분기 연속 횡보(원가가 가격 상승을 상쇄)가 마이크론 고유의 수익성 정점으로 재평가된 것인가, 반도체지수 2세션 +15.2% 뒤 분기 만기를 낀 포지션 정리인가 — 12/21~12/24 마이크론의 지수·저장장치 대비 성과","주가가 3일 연속 오르고 11개 업종이 모두 상승했지만 2년물은 4.815%(-0.2bp)로 멈췄고 1월 회의 뒤 내재금리는 4.35%(-1bp)였다. 미시간대 1년 기대인플레가 3.5%(11월 3.7%)로 내리고 일본은행이 1.50%로 올린 날이다. 1월 인상 기대(FedWatch 약 84~85% 보도)가 12/23 PCE·GDP와 12/24 실업수당 청구(사이버 공격 영향 약 40개 주 보도)로 바뀌는가"],"data_cutoff":"2026-12-18T22:32:00+00:00","hash":"ac4c37e030f0a58db34295d259d119028966ad65bd640551033ab6fd91f60e8e","id":"us-2026-12-18-daily-cycle","input_hash":"692a44d832a8ca80cc3bfaf68811311b7b306c2a13865e9d279a99b6e48cde45","market":"us","no_candidate_reason":"","previous_hash":"5b761c4343ed22fdde33f93685ec51c637683b6812611f6496661b45930da112","recorded_at":"2026-12-18T22:33:48.211248+00:00","report_date":"2026-12-18","reviewed_ids":["us-2026-12-18-review-ai-buildout-final","us-2026-12-18-review-nvidia-guarantor-final","us-2026-12-18-review-micron-print-final","us-2026-12-18-review-euro-final","us-2026-12-18-review-claims-interim"],"sources":[{"id":"market_data","observed_at":"2026-12-18T22:05:00+00:00","provenance":"data/market_data.json collect run 50395782899-1 report_date 2026-12-18, complete=true, commit bd56c0f4 (indices/stocks Yahoo daily close; yields naver 16:00 ET cut; FX/commodities close_1600_et)","published_at":"2026-12-18T22:01:53+00:00","sha256":"98a599a88c8734431430ab88d610bfa3e49252f45e751fcded3e50b0649d8fc3","snapshot":"evidence/98a599a88c8734431430ab88d610bfa3e49252f45e751fcded3e50b0649d8fc3"},{"id":"web_search","observed_at":"2026-12-18T22:30:00+00:00","provenance":"web search result summaries for 2026-12-18 session (Reuters via investing.com/kfgo/finwire, Bloomberg, Yahoo Finance, gurufocus, ad-hoc-news, Benzinga, unusualwhales, CNBC, Advisor Perspectives, stockanalysis, fxstreet, dailypolitical); originals not opened (fetch blocked)","published_at":"2026-12-18T21:00:00+00:00","sha256":"38f7dc57ad3a1d7fdfd96e6998a7192066d6c679550c7fcf2fac8038884cb754","snapshot":"evidence/38f7dc57ad3a1d7fdfd96e6998a7192066d6c679550c7fcf2fac8038884cb754"},{"id":"macro_lens","observed_at":"2026-12-18T22:05:00+00:00","provenance":"data/macro_lens.json report_date 2026-12-18 (ff_* fed funds futures rows, spread_de_2y; observed_at date only)","published_at":"2026-12-18T22:01:53+00:00","sha256":"32b09643fdd7dd6312f5ea74f68e92bda9078fbd51902bbf1a57cff8f60b0555","snapshot":"evidence/32b09643fdd7dd6312f5ea74f68e92bda9078fbd51902bbf1a57cff8f60b0555"},{"id":"news","observed_at":"2026-12-18T22:10:00+00:00","provenance":"excerpts of data/news/2026-12-18.json (CBS News, Fortune, BBC, CNBC; URLs per item)","published_at":"2026-12-18T21:00:00+00:00","sha256":"04e569848e45cea13e663d1254ab4f855be4b40474ab634049acce706889065f","snapshot":"evidence/04e569848e45cea13e663d1254ab4f855be4b40474ab634049acce706889065f"}],"type":"cycle","unresolved":[]}

Codex proposed macro book (review target):
{
  "report_date": "2026-12-18",
  "horizon": "3-6개월",
  "regime": {
    "growth": 0,
    "inflation": 1,
    "since": "2026-11-10",
    "thesis": "성장 점수는 -0.015로 보합이다. 고용 지표는 개선됐지만 생산과 주택 거래가 부진하고 11월까지 소비심리의 3개월 평균도 하락했다. 12월 심리 반등 보도는 이 추세가 이어지지 않을 가능성을 시사한다. 가용 지표 기준 물가 점수는 +0.637로 재가속을 가리켜 비용압박 국면을 유지한다."
  },
  "policy_path": {
    "stance": "향후 6개월 동결을 기본 전망으로 유지하되 확신은 낮다.",
    "timing": "12월 9일 25bp 인상으로 4.00~4.25%. 2027년 1월 27일과 3월 17일을 포함해 6월까지 동결이 기본 전망이다. 12월 연준 전망 중간값 4.6%는 2027년 말 기준이며 인상 시점을 특정하지 않는다.",
    "prob_status": "unverified",
    "prob_note": "12월 18일 미국장 마감 시점의 1월 27일 인상 확률은 CME FedWatch에서 직접 확인하지 못했다. 18일 확인한 보도는 Investing.com 약 84%, FXEmpire 85%로 관측 시각이 불명확하다. 16일 보도치는 80.4~81.5%였다.",
    "thesis": "12월 10일 근원 CPI 상승률 둔화로 바꾼 동결 전망을 유지한다. 미시간대 12월 소비심리가 회복됐지만 기대인플레이션은 낮아졌다는 보도가 나왔다. 가용 지표 기준 서비스 물가 압력과 낮은 실업률은 추가 인상 요인이다. 다만 고용 증가세 둔화와 실질임금 감소, 주택 경기 부진으로 상반기에 기업이 비용을 소비자에게 전가하기 어려워질 것으로 본다. 12월 23일 실질 소비와 근원 PCE 물가가 함께 강하면 동결 근거가 약해진다.",
    "falsifier": "12월 10일에 정한 전망 변경 기준을 유지한다. 12월 근원 CPI 전월비가 0.3% 이상이면 6개월 전망을 25bp 인상으로, 0.4% 이상이면 50bp 인상으로 바꾼다.",
    "outlook": {
      "horizon": "6개월",
      "direction": "동결",
      "change_bp": 0,
      "basis": "가용 지표 기준 10월 근원 PCE 3개월 연율 3.63%는 목표 2%를 웃돌고 11월 실업률 4.0%는 연준 장기 전망 4.2%보다 낮으며 실질 정책금리 0.83%도 중립 추정치 1.40%를 밑돌지만, 고용 증가세 둔화와 실질임금 감소, 주택 경기 위축이 상반기 수요와 가격 전가를 제약할 것으로 봐 6개월 동결을 예상한다.",
      "vs_market_bp": -55
    }
  },
  "transmission": {
    "equities": {
      "direction": 0,
      "since": "2026-08-17",
      "channel": "소비심리가 반등했고 소매판매 통제그룹도 견조하다. 다만 실질임금과 주택 거래가 줄어 경기민감주의 매출 회복은 고르지 않을 수 있다.",
      "confirm": "ISM 제조업 확장세 강화와 산업생산 반등 또는 10년물 4.5% 하회"
    },
    "bonds": {
      "direction": 1,
      "since": "2026-12-10",
      "channel": "가용 지표 기준 물가 재가속에도 상반기 동결 전망이 맞으면 6월물 내재금리와 현행 목표 범위 중간값의 격차 55bp가 줄며 중단기 국채 가격이 오를 여지가 있다.",
      "confirm": "12월 근원 CPI가 전월비 0.3% 이상이면 재검토하고 30년물이 5.4%를 넘어 5거래일 머물면 장기채 전망을 낮춘다."
    },
    "fx": {
      "direction": 0,
      "since": "2026-11-10",
      "channel": "미국과 독일의 2년물 금리차는 한 주간 확대됐으나 일본과의 격차는 줄었다. 미국의 추가 인상 기대가 약해지면 달러의 금리 매력도 줄어든다.",
      "confirm": "DXY 20일 -3% 이상 하락 또는 FedWatch 인하 확률 재등장 시 비우호, 1월 회의 50bp 인상 가능성이 선물에 나타나면 우호"
    },
    "energy": {
      "direction": 0,
      "since": "2026-08-17",
      "channel": "WTI 근월물 프리미엄은 한 주간 늘었지만 한 달 전보다 작다. 원유 수송에 실제 차질이 생기는지가 관건이다.",
      "confirm": "호르무즈 통항 차질 지속과 근월물 프리미엄 추가 확대 또는 운송 정상화"
    },
    "metals": {
      "direction": 0,
      "since": "2026-11-10",
      "channel": "실질금리가 내려가면 금 보유의 기회비용이 줄어든다. 미국의 긴축 기대와 달러 강세가 이어지면 금 가격은 압박을 받는다.",
      "confirm": "10Y 실질금리(TIPS) 추가 하락 또는 금 20일 수익률 +15% 상회"
    },
    "memory": {
      "direction": 1,
      "since": "2026-08-17",
      "channel": "마이크론의 다음 분기 매출 전망과 공급 제약은 수요를 뒷받침한다. 다만 생산비 상승으로 매출총이익률 개선이 제한돼 단기 주가에는 부담이다.",
      "confirm": "메모리 계약가격 상승세 둔화나 마이크론 매출총이익률 하락 시 재검토"
    },
    "ai_infra": {
      "direction": 0,
      "since": "2026-08-17",
      "channel": "반도체 구매 금융 협상은 수요를 뒷받침할 수 있어도 데이터센터 건설 자금 확보를 뜻하지 않는다. 공사 재개와 발주 시점이 관건이다.",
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
      "2026-10-01",
      3.84
    ],
    "Core PCE YoY": [
      "2026-10-01",
      3.26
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
