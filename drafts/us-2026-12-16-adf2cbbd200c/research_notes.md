# research_notes — US 2026-12-16 (수) 정규장

데이터 기준: 주식·지수·섹터 2026-12-16 종가(Yahoo), 국채 2026-12-16 16:00 ET 컷(naver, basis cut_1600_et; 전일·1주 전 같은 규칙), FX·원자재 2026-12-16 16:00 ET 30분봉 컷(close_1600_et). `market_data.json` report_date 2026-12-16, complete=true, run 49913729246-1. 시세는 Actions 수집분을 그대로 썼고 다시 수집하지 않았다. `yield_curve.png`는 수집분을 그대로 쓴다(재생성 안 함).

**웹 원문 접근 한계(오늘 전체에 적용):** WebFetch가 fxstreet·sedaily·iux24·newsquawk·pmi.spglobal.com 등 모든 시도 호스트에서 이 환경의 DNS 단계에서 막혔다. 아래 뉴스·해석 항목은 **검색 결과 요약**(원문 미열람)이다. 출처명은 요약에 나온 매체명이다. 근거 사본: `.research-drafts/us/2026-12-16/web_search.md`(원장 evidence에 저장됨).

---

## ① 시황 동인 (장중 스윙 포함)

- **종가:** 나스닥 23,448.50(+1.48%), S&P 500 6,974.08(+1.17%), 다우 47,916.42(+0.43%), 러셀 2000 2,606.77(+0.82%). 성장(IVW) +1.66% vs 가치(IVE) +0.44%. 기술 업종(XLK) +2.99%가 1위, 경기소비재 -0.29%, 필수소비재 -0.21%, 소재 -0.13%만 하락. 변동 크기 밴드는 지수 모두 「보통」(S&P 0.88배), VIX -1.63pt 「미미」. VIX 24 부근(CNBC Options Action 요약).
- **주 동인 — 반도체·메모리 급반등(보도):** ① 애플이 마이크론 버지니아 매너서스 공장에서 85억 달러어치 메모리를 사기로 한 계약 발표(CNBC; 애플 자체 5G 모뎀용 특수 메모리, 2028년 생산 시작, 3,100개 넘는 일자리; 마이크론은 공장 용량에 10억 달러 넘게 추가 투자, Yahoo/fool 요약). ② 트럼프 대통령이 도럴 만찬에서 시진핑 주석에게 대중 칩 수출 확대 의향을 밝혔다는 신화통신 보도(CNBC, 12/16 07:58 UTC). 대상 칩·규제 변경 여부는 미공개. 필라델피아 반도체 지수 약 +6%, AMD +9.3%, 퀄컴 +7.7%, 인텔 +4.5%, 브로드컴 +3.1%(fxstreet·sedaily·world-today-news 요약). 한 매체는 TSMC의 226억 달러 텍사스 공장 계획도 거론했지만 단일 출처(밀라노피난차 인용)라 쓰지 않는 것을 권한다.
- **연속 하락 종료:** 다우 5거래일 연속 하락 종료, 12/3 이후 처음으로 3대 지수 동반 상승(AP/bnnbloomberg·fxstreet 요약). 나스닥·다우는 전날 연초 대비 상승분을 모두 반납한 상태였다(AP 요약).
- **장중 궤적(intraday.json, 30분봉, ET):** S&P 500 시가 6,929.51 → 11:00 봉 저점 6,885.91(시가 대비 -0.63%) → 13:30 봉 고점 6,993.77(+0.93%) → 종가 부근 6,969.90. 나스닥 11:00 저점(시가 대비 -1.28%) → 15:00 고점(+0.84%). 엔비디아 11:00 저점(-2.70%) → 15:30 고점(+2.39%). 즉 **오전 11시 무렵 저점 후 오후 반등**이 이날 형태다.
  - 오전 약세의 촉매: 다우는 개장 직후 하락 전환(Yahoo 라이브 요약), 「초반 변동성 뒤 회복」(invezz). 소매판매 발표가 국채금리를 잠깐 끌어내렸다가 금리가 되올라 상승 마감(CNBC 국채 기사 요약). 9:45 ET S&P 글로벌 PMI 속보 부진(아래 ⑩)과 달러지수 21개월 최고가 겹친 시간대지만, **오전 저점의 특정 원인을 단정할 출처는 없다** — 「확인된 재료 없음」으로 처리하고 시간대 일치만 적을 것.
- **은행주 약세 지속(CNBC 12/16):** SPDR S&P 은행 ETF(KBE) 12거래일 연속 하락·이 기간 -13%로 약세장 진입, 지역은행 ETF(KRE) 12일 연속 하락은 역대 최장. 사유로 곡선 평탄화(2s10s 약 0.20%p, 기사 기준)와 사이버 위험을 꼽음. 금융 업종(XLF)은 이날 +0.68%.
- **정치·규제(뉴스 파일 요약):** 뉴욕주 법무장관 엔비디아 민사 조사 착수(AP, CEO 관련; 초기 단계). 4개 주 법무장관이 알파벳·앤트로픽·오픈AI·메타 등을 상대로 고위험 AI 개발 중단 소송(TechCrunch). G20 도럴 선언 — 호르무즈 등 항로 안전 명시, 「초지능」 용어 채택(CNBC).

## ② 채권·금리 맥락

- **16:00 ET 컷:** 2년 4.706%(+2.5bp), 5년 4.716%(+5.4bp), 10년 4.889%(+5.8bp), 30년 5.291%(+5.8bp). 2s10s 18.3bp(전일 15.0bp, 동일 기준일 naver), 5s30s 57.5bp. **베어 스티프닝**. 1주 전(12/9) 대비 2년 -9.0bp, 10년 -7.2bp, 30년 -4.0bp.
- 보도: 10년물이 오후 초 약 4.89%로 +5.2bp, 30년물 비슷한 폭(CNBC 요약). 소매판매가 잠시 금리를 끌어내린 뒤 되올랐다(같은 요약).
- **정책 경로(macro_lens, 일 단위):** 1월 27일 회의 뒤 연방기금 선물 내재금리 4.34%(1주 +0.01), 목표 중간 대비 +21.5bp(ff_gap_m1). 3개월 4.42%(+29.5bp), 6개월 4.63%(+50.5bp, 1주 -3.5bp). 목표 범위 4.00~4.25%.
- **FedWatch/확률(검색 요약, 같은 시각 비교 불가):** 1월 인상 확률 약 80~81.5%, 오전과 거의 같음(fxstreet 81.5%, finimize 80.4% CME FedWatch; 발표 전후 관측 시각 불분명). 예측시장(Kalshi·Polymarket) 약 78%(defirate, 12/16). 직전 관측(12/15 한 장 마감 요약 82.7%)과는 시각이 맞지 않아 변화폭을 계산하지 않는다.
- **분해(yield_drivers):** FRED T-1(12/15) 기준이라 오늘의 움직임을 설명하지 못한다. 12/15 10년 -2bp는 실질 -1·기대인플레 -1(동반), 5년 -4bp는 기대인플레 주도. 오늘 분해는 공백.
- **입찰:** 오늘 없음(auctions.json today=[]). 12/17 4주·8주 단기물 입찰(calendar.json).
- 미국-독일 2년물 금리차 173.6bp(1주 -1.2bp), 미국-일본 2년물 287.9bp(1주 -8.9bp) — 미국 16:00 ET 컷과 각국 현지 마감이 섞인 값(macro_lens note).

## ③ 메모리/DRAM 뉴스 (뉴스·산업 브리프 재료)

- **마이크론 801.79달러 +7.875%**: 애플 85억 달러 계약(CNBC). 모뎀용 특수 메모리이며 공급 부족이 심한 주력 메모리가 아니라는 점을 CNBC가 명시. 댄 아이브스는 「핵심 부품의 확정 공급 확보」로 평가(24/7 Wall St 제목). 실적은 12/17(목) 장 마감 뒤(CNBC 「목요일 실적」 서술). 9/30 회사 가이던스: 1분기 매출 615억 달러 ±15억, 총이익률 약 86.25%(검색 요약). 컨센서스는 출처마다 다르고 날짜 불명 — 쓰지 말 것.
- 샌디스크 +11.87%, 웨스턴디지털 +11.06%(347.80), 시게이트 +11.14%(567.56)(movers.json). 24/7 Wall St: 샌디스크는 계약 당사자가 아니지만 계약이 메모리 공급 부족 신호로 읽히며 동반 상승, 한 달 전보다는 17% 낮음.
- 삼성전자 174,000원 +1.34%, SK하이닉스 1,176,000원 +1.82%(서울 12/16 종가 — 미국 장 이전 세션).
- 애플 -0.34%(movers g2): 「소폭 하락」만 보도(CNBC). 원인 서술 출처 없음.

## ④ AI 인프라 뉴스 (뉴스·산업 브리프 재료)

- 마벨 159.15 +6.70%, 코히런트 258.98 +3.10%, 루멘텀 630.44 +7.72%, GE 버노바 767.07 +8.63%, 버티브 181.13 +7.67%.
- **GE 버노바:** 분기 배당 두 배(주당 1.00달러)·자사주 매입 200억 달러 확대(12/15 발표; gurufocus·seekingalpha 요약), fool.com 「4pm 기준 +8.4% 이상」. cryptobriefing은 자빌 실적(매출 125억 달러, AI 가이던스 상향)이 AI 인프라 둔화 우려를 덜었다고 귀속 — **자빌 실적은 두 번째 출처 미확인**, 쓰려면 「한 매체는」으로 한정.
- 코어위브 +7%(CNBC Options Action). 앤트로픽 옵션에서 정오까지 프리미엄 약 4.5억 달러, 그중 3억 달러 콜(SpotGamma 집계, CNBC).
- 엔스케일 자금조달 마감·엔비디아 브리지론 보증 합의 보도는 찾지 못함.
- 엔비디아 123.28 +3.41%: 반도체 지수(약 +6%)·AMD보다 덜 오름. 12/17 러트닉 상무장관 상원 은행위 증언(엔비디아 칩의 중국 유입 관리; benzinga·bytewire 요약), 상원의원 4명이 엔비디아 대중 수출 허가 중단 요구.

## ⑤ 당일 경제지표 발표 (scheduled_releases: retail-sales, industrial-production, sp_flash)

| 지표 | 기준월 | 실제 | 직전 | 컨센서스(확인 범위) | 발표 |
|---|---|---|---|---|---|
| 소매판매 MoM (Census, 속보) | 2026-11 | 0.0%(FRED 0.01) | 0.3%(10월 수정, 0.2%→0.3%; FRED 0.29) | 0.0%(12/14 미리보기·보도 「부합」) | 12/16 08:30 ET |
| 소매판매 통제그룹 | 2026-11 | +0.7%(보도; Census 표 1로 우리 계산 0.73%) | — | 0.4%(보도) | 같음 |
| 산업생산 MoM (연준 G.17) | 2026-11 | -0.1%(FRED -0.12) | -0.4%(FRED -0.39) | 확인 못함 | 12/16 09:15 ET |
| 설비가동률 | 2026-11 | 76.7% | — | 확인 못함 | 같음 |
| S&P 글로벌 종합 PMI(속보) | 2026-12 | 51.3 | 53.7 | 확인 못함 | 12/16 09:45 ET |
| S&P 글로벌 서비스 PMI(속보) | 2026-12 | 51.7 | 53.8 | 54.5(newsquawk 제목) | 같음 |
| S&P 글로벌 제조업 PMI(속보) | 2026-12 | 52.2 | 53.8 | 「예상 하회」 보도, 수치 미확인 | 같음 |

출처: 실제·직전은 `econ_indicators.json`(FRED)·`macro_lens.json`(PMI, released_at 2026-12-16, stage flash, release_doc sp_flash). 컨센서스는 검색 요약.

## ⑥ 시장 해석·FedWatch

- 통제그룹 +0.7%가 4개월 연속 증가로 예상(0.4%)을 웃돌아 1월 인상 기대를 유지시켰다는 해석이 주류(spokesman/AP·financefeeds·fxbrokertrust·e8markets 요약). BMO 스콧 앤더슨: 연준의 물가 초점을 유지시키고 1월 추가 인상 가능성을 높인다(요약).
- 1월 인상 확률 약 80~81.5%(FedWatch 인용 포함), 오전과 거의 같음. 예측시장 약 78%. 비교 가능한 발표 전 관측 없음 → 「발표 전후 변화」는 쓰지 않는다.
- 달러: 로이터(marketscreener)는 매파적 연준 전망과 미국 지표로 달러지수가 2025년 3월 이후 최고라고 보도. financialmarkets.com: 유로·파운드 2026년 최저, 「세 중앙은행 결정 몇 시간 전」. 유로존 종합 PMI 속보 51.3(11월 51.9, 예상 52.0), 서비스 50.9(6개월 최저), 독일·프랑스 부진, 프랑스 정치·재정 위험 언급.
- ECB 12/17(목): 로이터 설문 73명 전원 예금금리 2.50→2.75% 인상 예상, 파생상품 내재 99.1%(morningstar·rankiapro 등 요약). 쟁점은 2027년 3월 추가 인상. 영란은행도 같은 날 결정(단일 프리뷰, 미검증).
- 유가: IRGC가 호르무즈 인근 유조선 4척 폭발·화재라고 발표, 미 중부사령부는 표적된 선박 없다고 반박(아나돌루 요약). 브렌트는 장중 4개월 최저에서 반등. 2027년 공급 과잉 전망(IEA·은행) 지속. 컷 기준 WTI 78.88(+4.01%), 브렌트 85.02(+4.14%), 천연가스 +1.58%. 금 3,677.9(-1.24%, 장중 11:30 저점).

## ⑦ 미확정 항목

- 오전 11시 무렵 지수 저점의 특정 원인: 출처 없음(시간대 일치만).
- S&P 글로벌 PMI 세부(신규주문·고용·가격 지수 수치): 원문 PDF 접근 불가, 검색 요약에도 수치 없음.
- 산업생산 컨센서스: 미확인. G.17 사본 첫 문단(헤드라인 문장)이 사본에 없어 헤드라인은 FRED 값으로만 확인.
- 제조업 PMI 컨센서스 수치: 미확인.
- 자빌 실적 세부: 단일 출처.
- TSMC 텍사스 226억 달러 계획: 단일 출처.
- 일라이릴리 -1.21% 원인: 확인된 재료 없음.
- 델 +8.18% 원인: 확인된 재료 없음(저장장치 묶음과 같은 날 상승).
- 금리 분해(실질·기대인플레): FRED T-1이라 오늘 공백.
- FedWatch 발표 전후 비교: 같은 시각 관측 없음.

## ⑧ 신규 발표 해부

releases/index.json: report_date 2026-12-16, status complete(수집 잡 collect 필드는 CPI YoY 결측으로 partial이지만 오늘 두 발표문 행은 모두 ok·verified). 두 원문 모두 검증 사본을 읽었다.

### 소매판매 — Census Advance Monthly Retail Trade, 2026년 11월 (원문 도달)
- 원문: https://www.census.gov/retail/marts/www/marts_current.pdf (U.S. Census Bureau, 2026-12-16 08:30 ET)
- 헤드라인: 소매·외식 매출 7,487억 달러, 전월비 **0.0%**(「90% 신뢰구간이 0을 포함」 — 통계적으로 0과 구분 불가). 10월은 **0.2%→0.3%로 상향 수정**(원문: "The September 2026 to October 2026 percent change was revised from up 0.2 percent (±0.4 percent)* to up 0.3 percent (±0.2 percent)."). 9~11월 합계 전년비 +6.6%(±0.5%).
- 원문 표 2 세부(11월 전월비, %): 자동차 제외 0.0, **주유소 제외 +0.5, 자동차·주유소 제외 +0.7**, 주유소 **-5.3**, 무점포(온라인) +0.9, 외식 +0.8, 전자·가전 +1.1, 의류 +1.8, 스포츠·취미·서적 +1.9, 건강·개인용품 +1.0, 식료품 +0.6, 일반상품 0.0, 자동차·부품 0.0, 건축자재 -0.1.
- 기여도(원문 표 1, 계절조정 백만 달러로 우리 계산): 총매출 변화 +45백만 달러 중 주유소 -3,594백만 달러 — 휘발유 가격 하락이 헤드라인을 0으로 누른 셈. 통제그룹(총계−자동차·부품−주유소−건축자재−외식) 407,974 vs 405,008 → **+0.73%**(보도된 +0.7%와 일치). 계산: `.research-drafts/us/2026-12-16/retail_calc.py`, 출력 `retail_out.txt`.
- 특이 요인: 원문은 계절·휴일·영업일 조정만 했고 가격 조정은 하지 않는다 — 명목 기준이라 주유소 감소는 물량이 아니라 가격(11월 CPI 휘발유 하락, 12/10 기록)을 반영할 가능성이 크다(추론). 원문의 추가 서술(파업·기상 등)은 없다.
- `headline_releases` components: 빈 목록(anatomy_reason no_verified_text) — 두 원천이 함께 확인한 구성 수치가 없으므로 위 세부는 원문 서술·표로만 다룬다.
- 시장·연준 관점: 헤드라인 0.0%는 에너지 가격 효과이고, 휘발유를 뺀 소비는 +0.5~0.7%로 견조하다. 상품 소비가 강하다는 신호라 1월 인상 기대(약 80%)를 꺾지 못했고, 2년물이 되오른 것과 맞는다.

### 산업생산·설비가동률 — 연준 G.17, 2026년 11월 (원문 도달)
- 원문: https://www.federalreserve.gov/releases/g17/current/ (Federal Reserve Board, 2026-12-16 09:15 ET; "Last Update: December 16, 2026")
- 헤드라인: 산업생산 전월비 -0.1%(FRED -0.12; 사본에 헤드라인 문장 없음), 10월 -0.4%(FRED -0.39). 설비가동률 76.7%.
- 원문 세부(인용): "Manufacturing output declined 0.2 percent in November, with a decline in durable manufacturing output more than offsetting an increase in nondurable manufacturing output." 내구재 제조 -0.6%(목재, **컴퓨터·전자제품**, 전기장비·가전·부품, 자동차·부품, 가구가 각각 1.0% 넘게 감소), 비내구재 +0.2%. "Mining output climbed 2.1 percent", 유틸리티 -2.2%(전력·가스 모두 감소).
- 시장 그룹: 소비재 -0.5%, **기업 설비 -1.1%(운송장비·정보처리장비 각각 -2.1%)**, 국방·우주 -0.4%, 기업용 소모품 -0.4%; 건설자재 +0.6%, 원자재 +0.3%.
- 가동률: 제조업 77.1%(1972~2025 장기 평균보다 1.1%p 낮음), 광업 85.2%(+1.6%p, 평균 +0.1%p), 유틸리티 67.4%(-1.8%p).
- 수정: 11/24 연례 개정(기준연도 2022, AIES 2023·2024 반영)으로 11/17 발표치는 대체됐다 — 이전 발표와 수준 비교 금지. 월간 수정폭 서술은 사본에 없다.
- components(FRED·원문 일치 확인분): 제조업 -0.2, 광업 2.1, 유틸리티 -2.2, 설비가동률 76.7.
- 시장·연준 관점: 제조업이 두 달째 줄고 정보처리장비 생산이 -2.1%로 감소해 AI 설비 붐이 미국 내 장비 생산으로 이어지지 않는다. 다만 광업 증가와 유틸리티 감소는 날씨·에너지 요인이라 경기 판단에서 비중이 작다. 시장 반응은 소매판매 통제그룹에 가려 금리에 남은 흔적을 확인할 수 없다.

## ⑨ 연준 이벤트 반응
해당 없음 — `fed/events.json`에 fresh·tier 1 이벤트 없음.

## ⑩ 민간 설문 발표

### S&P Global Flash US PMI — 2026년 12월 속보치 (발표 2026-12-16 09:45 ET, 단계: flash)
- 행 대조: macro_lens sp_composite 51.3(직전 53.7), sp_services 51.7(53.8), sp_manufacturing 52.2(53.8), released_at 2026-12-16, ref_period 「2026년 12월 속보치」, release_doc sp_flash. 검색 요약(stockanalysis·kitco·newsquawk·thecompanychronicle·mlq.ai)의 헤드라인 51.3/51.7/52.2와 **일치**.
- **원문 PDF 미열람:** pdf_url `https://www.pmi.spglobal.com/Public/Home/PressRelease/9e5e9db6495843b681ec4d76ec8be53c` 와 `pmi.spglobal.com` 호스트 모두 이 환경에서 접속 불가(DNS 차단). publisher_url 목록도 같은 호스트라 열 수 없었다. 공식 HTML·배포본도 확보 못함.
- 그래서 **세부 수치(신규사업·고용·투입비용·판매가격 지수)는 쓰지 않는다.** 검색 요약에 나온 정성 서술만 참고(원문 확인 전이므로 발행 시 「보도에 따르면」으로 한정하거나 생략): 종합 9개월 최저, 제조업 생산 감소(thestreet 제목), 윌리엄슨 「추가적인 뚜렷한 냉각」, 유가·가스 하락에도 다른 비용 상승으로 투입비용 상승이 가속, 경쟁 탓에 판매가격 전가는 제한, 연율 GDP 약 1.0%·4분기 1.9%에 해당. 확정치: 제조업 1/4, 서비스·종합 1/6(요약).
- 판단에서 달라지는 점: 성장 쪽은 PMI(설문)와 산업생산(실측)이 함께 둔화, 소비 쪽은 통제그룹 강세 — 성장 지표가 갈렸다. 물가 쪽은 투입비용 가속·판매가격 전가 제한이라는 요약이 맞다면 마진 압박 신호지만 원문 확인 전이다. 설문 둔화를 실제 지출 둔화로 읽지 않는다.

## 움직인 종목의 이유 (movers.json, §12)

- **g1 반도체(상승: 엔비디아 +3.41, 마이크론 +7.87, AMD +9.30, 마벨 +6.70, 퀄컴 +7.69, TI +5.49):** 마이크론-애플 85억 달러 메모리 계약과 트럼프의 대중 칩 수출 확대 의향 보도(신화통신)로 반도체 전반 반등 — CNBC, fxstreet·sedaily 요약.
- **g2 애플(하락 -0.34):** 확인된 재료 없음(마이크론 계약 뒤 「소폭 하락」 서술만 있음, 원인 서술 없음 — CNBC).
- **g3 일라이릴리(하락 -1.21):** 확인된 재료 없음.
- **g4 저장장치·하드웨어(상승: 샌디스크 +11.87, 웨스턴디지털 +11.06, 시게이트 +11.14, 델 +8.18):** 샌디스크·WDC·STX는 마이크론-애플 계약이 메모리 공급 부족 신호로 읽히며 동반 상승(24/7 Wall St 2026-12-16). 델은 확인된 재료 없음.
- **g5 반도체 장비(상승: 램리서치 +7.94, 어플라이드 +5.09):** 확인된 재료 없음(반도체 반등과 같은 날; TSMC 텍사스 계획은 단일 출처라 원인으로 쓰지 않음).

---

## 운용 판단 브리핑

**오늘의 큰 그림:** 반도체·메모리·AI 하드웨어가 개별 재료(마이크론-애플 계약, 대중 칩 수출 확대 보도, GE 버노바 주주환원)로 일제히 반등해 지수를 끌어올렸다. 그러나 거시 쪽에서는 소비 강세(통제그룹 +0.7%)가 1월 인상 기대(약 80%)를 유지시켰고, 2년물이 되오르고 곡선이 가팔라졌다. 달러는 21개월 최고, 원/달러 +1.04%(「큼」). 주식 반등과 금리·달러의 매파적 가격이 동시에 나타난 날이다. 커버리지 공백: PMI 원문, 오전 저점 원인, 오늘 금리 분해.

### 질문 1 — 정책 경로는 지표가 아니라 가이던스에 고정돼 있는가 (금리·정책)
- 관측: 2년물 4.706%(+2.5bp), 12/10 컷(4.769%) 대비 -6.3bp. 1월 회의 뒤 내재금리 4.34%(12/10 4.32%). 소매판매 통제그룹 +0.7%(예상 0.4%), PPI 근원 +0.4%(12/15, 예상 0.2%). 같은 날 PMI 9개월 최저, 산업생산 -0.1%.
- 기대 근거(일자 명시): 선물 1월 인상 약 80~81.5%(12/16, 보도), 1월 회의 뒤 내재금리 목표 중간 대비 +21.5bp(macro_lens 12/16).
- 해석: 12/10 가설(지표 둔화 → 1월 인상 가격 후퇴 → 2년물 9.5bp 이상 하락)은 오늘 결론일에 **방향·메커니즘 모두 판정 불가로 닫혔다**(사유: 전제 미충족 — 지표가 경로를 오히려 확인). 12/10 이후 2년물 하락분은 12/14~15 주식 매도기의 안전자산 수요 패턴과 겹쳤고, 주가가 반등한 오늘 일부 되돌았다.
- 대안: 성장 지표(PMI·산업생산) 둔화가 앞으로 1월 인상 가격을 깎을 수 있다 — 오늘은 소비 강세가 이를 압도.
- 촉매·기한: 12/17 신규 실업수당·필라델피아 연은, 12/18 미시간대, **12/23 PCE·GDP**(calendar.json). 확인할 값: 1월 회의 뒤 내재금리(4.34%)와 2년물 컷.
- 운용 관련성: macro.jsonl 12/15 정책 경로 판단은 「동결 중심 — 6개월 동안 추가 인상 없음」인데, 선물(6개월 +50.5bp)·지표 모두 반대쪽이다. 작성 담당은 이 판단을 유지할 근거가 약해졌다는 점을 반드시 다뤄야 한다(유지/수정은 작성·매크로 판단 몫). 판단 변경 조건을 명시할 것.
- 원장: `us-2026-12-10-ppi-retail-vs-front-loaded-path` → 리뷰 `us-2026-12-16-review-ppi-retail-final`(closed, direction undecidable, mechanism undecidable).

### 질문 2 — 유로 약세는 금리차인가, 성장·에너지인가 (FX, 신규 가설)
- 관측: 유로/달러 1.0670(-0.93%), 12/9 이후 -2.06%; 달러지수 106.59(+0.76%, 12/9 이후 +1.91%); 미국-독일 2년물 금리차 1주 -1.2bp(유로에 유리하게 좁아짐). 유로존 종합 PMI 속보 51.3(예상 52.0). 브렌트 +4.14%(호르무즈 유조선 피격 보도, 미군 부인).
- 기대: ECB 12/17 인상 파생 내재 99.1%·설문 73/73(보도). 유로/달러 방향 기대 지표는 없음 — 미상.
- 우리 해석: 금리차 밖의 요인(성장 둔화·에너지 교역조건)이 주된 원인 → 가격에 이미 든 ECB 인상은 유로를 받치지 못하고 12/18 16:00 ET 컷이 1.0630 이하.
- 대안: 미국 쪽 달러 전반 강세(1월 인상 약 80%, 파운드도 2026년 최저)와 회의 전 포지션 정리 → ECB가 추가 인상 여지를 남기면 1.0711 이상 반등.
- 구분 관측: 12/18 유로 방향 × 미국-독일 2년물 금리차 변화 × 브렌트 방향. 금리차가 좁아지는데 유로가 내리면 성장·에너지 쪽, 금리차와 같이 움직이면 금리차 쪽.
- 운용 관련성: 원화 현금 비중을 가진 해외주식 펀드라 달러 강세는 원화 환산 수익에 직결(원/달러 +1.04%, 「큼」). 유럽 지역 유닛 후보의 가격 근거에도 관련. 특정 상품·헤지 비율은 제시하지 않는다(독자 노출 미제공). 관찰·대기 단계.
- 한계: 금리차는 미국 16:00 ET와 독일 현지 마감 혼합값. 비교 기점(12/16 컷) 이후 기록 시점까지 약 2시간의 아시아 초반 움직임은 관측하지 않았다. 영란은행 결정 동시 발생.
- 원장: `us-2026-12-16-euro-growth-energy-vs-rate-gap`(신규, prospective, 시험 2026-12-17T13:15Z~2026-12-18T21:00Z). 주가 비교가 아니므로 us_comparison_v1 파일 없음.

### 기존 AI 하드웨어 판단 (오늘 근거 변화)
- `us-2026-12-11-ai-buildout-vs-chips-split`(전력 설비 부진 전망): 12/11→12/16 전력 2종 +8.562% vs 광학·네트워크 3종 +5.943%, 차이 **+2.619%p** — 견해 반대쪽, 약화 문턱 +6.55%p까지 3.93%p. 전력 쪽 상승은 GE 버노바 주주환원(종목 고유)·자빌 실적 보도(단일 출처). 건설 자금 재료 없음. 결론 12/18. 리뷰 `us-2026-12-16-review-ai-buildout-interim`.
- `us-2026-12-14-nvidia-guarantor-financing-risk`(엔비디아 상대 약세): 12/14→12/16 엔비디아 -0.275% vs S&P 500 -0.150%, 차이 **-0.125%p**(12/15 -2.255%p에서 후퇴). 공급망 8종 +7.763%로 엔비디아보다 훨씬 높아 「엔비디아 집중」 조건은 충족 중. 오늘 엔비디아 재료는 대중 수출 보도·뉴욕주 조사로 보증 경로가 아니다. 결론 12/18(12/17 러트닉 증언·마이크론 실적, 12/18 분기 만기). 리뷰 `us-2026-12-16-review-nvidia-guarantor-interim`.
- `us-2026-12-15-micron-print-vs-memory-peak`: 시험 창 전. 마이크론 실적 전날 +7.875%(S&P 대비 +6.705%p)로 기점이 높아짐 — 「이미 반영」 반응 위험 증가. 기준·기한 불변. 리뷰 `us-2026-12-16-review-micron-print-pre`.
- 테마 연결: 반도체·AI 하드웨어 유닛 후보의 가격 근거는 오늘 강화됐지만, 재료가 개별 계약·정책 보도·주주환원이라 수요 확인(마이크론 가이던스 12/17)이 남았다. 은행주 12일 연속 하락(금융 테마 약화, CNBC)도 별도로 다룰 가치가 있다.

### 판단 변경 조건 요약 (작성 담당용)
- 금리: 1월 회의 뒤 내재금리가 4.27% 이하로 내려와야 정책 경로 후퇴로 읽는다. 12/23 PCE가 핵심.
- FX: 12/18 컷 유로/달러 1.0630 이하 지지 / 1.0711 이상 약화.
- AI 하드웨어: 12/18 판정 3건(위 기준).

---

## 학습·복기

**1. 직전 질문** — 직전 글 `posts/2026-12-15.html`(2026-12-15), `data-research-cycle="us-2026-12-15-daily-cycle"`(요약 파일 `prev_post.html`, commit 8cf6908e). 시험 조건·출발 값·기한은 원장 `research/us`에서 옮김:
- `us-2026-12-10-ppi-retail-vs-front-loaded-path` — 출발 2년물 컷 4.769%(12/10), 지지 ≤4.674% & 메커니즘 ff_post_m1 ≤4.27%, 약화 ≥4.864%, 기한 2026-12-16 16:00 ET. **오늘 결과:** 4.706% → 방향 판정 불가, 메커니즘 판정 불가(내재금리 4.34%), 전제 미충족, **closed**.
- `us-2026-12-11-ai-buildout-vs-chips-split` — 12/11 종가 기점, 전력 2종 − 광학 3종 ≤ -6.55%p 지지 / ≥ +6.55%p 약화, 기한 12/18 16:00 ET. 현재 +2.619%p, open.
- `us-2026-12-14-nvidia-guarantor-financing-risk` — 12/14 종가 123.62달러·S&P 6,984.58 기점, ≤ -4.78%p 지지 / ≥ +4.78%p 약화, 메커니즘엔 공급망 8종 > 엔비디아 필요, 기한 12/18 16:00 ET. 현재 -0.125%p, open.
- `us-2026-12-15-micron-print-vs-memory-peak` — 12/17 종가→12/18 종가 마이크론−S&P ≥ +3.95%p 지지 / ≤ -3.95%p 약화, 가이던스가 직전 분기 실적 초과 또는 가격 상승 지속 언급 필요, 기한 12/18 16:00 ET. 시험 전, open.

**2. 오늘의 질문** — 유로 약세(관측: 1.0670, 1주 -2.06%, 금리차 1주 -1.2bp) / 가설: 성장·에너지 교역조건 / 대안: 달러 전반 강세·포지션 정리 / 구분: 12/18 유로 × 금리차 × 브렌트. (운용 판단 브리핑 질문 2)

**3. 계산(재현 가능)** — 실행: `python3 .research-drafts/us/2026-12-16/calc.py`(입력 `data/history/market.jsonl`, 12/16 행 포함; 출력 `calc_out.txt`, 원장 evidence 저장).
- 2년물 12/10→12/16: (4.706 − 4.769) × 100 = **-6.3bp** (둘 다 16:00 ET 컷, naver).
- 2s10s 12/16: (4.889 − 4.706) × 100 = **18.3bp**(market_data spread_2s10s_bp 18.3과 일치), 전일 15.0bp.
- 엔비디아 12/14→12/16: (123.28 ÷ 123.62 − 6,974.08 ÷ 6,984.58) × 100 ≈ **-0.125%p**(엔비디아 -0.275%, S&P -0.150%).
- 전력 2종 − 광학 3종(12/11→12/16, 동일가중 단순수익률): 8.562% − 5.943% = **+2.619%p**.
- 마이크론 − S&P 500(12/16 하루): 7.875% − 1.170% = **+6.705%p**.
- 유로/달러 기준폭: 16:00 ET 컷 기준(10/12 이후) 2세션 변화 절댓값 평균 0.384%(45개 창, 중앙값 0.28%) → 문턱 1.0670 × (1 ∓ 0.0038) = 1.0630 / 1.0711. 12/9→12/16 유로 (1.0670 ÷ 1.0894 − 1) × 100 = -2.06%.
- 소매 통제그룹(Census 표 1, 계절조정 백만 달러): (407,974 ÷ 405,008 − 1) × 100 = **+0.73%** (`retail_calc.py`).
- 날짜·기준 정렬: 금리·FX는 같은 16:00 ET 컷 규칙, 주가는 Yahoo 일간 종가. 금리 분해(FRED)는 12/15라 오늘 계산에 쓰지 않음.

**4. 다음 확인** — 12/17: ECB 결정(발표 시각은 출처로 확인하지 못함 — 원장 시험 시작은 통상 시각 14:15 CET=13:15 UTC로 잡음) 뒤 유로/달러, 신규 실업수당·필라델피아 연은(08:30 ET), 러트닉 증언, 마이크론 실적(장 마감 뒤). 12/18 16:00 ET: AI 하드웨어 3건·유로 가설 판정, 분기 만기. 12/23 08:30 ET: PCE·GDP와 1월 회의 뒤 내재금리.

**원장 기록 (작성 담당 전달):** cycle `us-2026-12-16-daily-cycle` — candidate `us-2026-12-16-euro-growth-energy-vs-rate-gap`; reviewed `us-2026-12-16-review-ppi-retail-final`(closed), `us-2026-12-16-review-ai-buildout-interim`, `us-2026-12-16-review-nvidia-guarantor-interim`, `us-2026-12-16-review-micron-print-pre`; unresolved 없음. 「판단 기록」 표에는 위 5개 가설 ID가 모두 있어야 한다(오늘 닫힌 ppi 포함). `validate` valid, 263 records.


## 미국 일간 가설 비교 (작성·검토용)
시장 판단 및 전략에서 당일 판단에 영향을 준 차이를 설명한다. 시장가격·설문·보도된 견해를 구분한다.
시장 기대가 미상이면 시장 예상과 달랐다고 쓰지 않는다. 가격 방향과 원인의 근거를 따로 대조하고,
경쟁 설명과 구분되는 공시·발표 근거가 없으면 원인을 유보한다. 동시 사건, 사전 유보 조건과 기한을 지킨다.
아래 비교는 종가 기준의 보조 분석이다. 기존 원장 판정을 바꾸지 않는다. 짧은 표본과 비교군 구성에 유의한다.
확인된 비교 방향과 추정의 한계를 관련 문단에 녹인다. 내부 계산 수치를 그대로 옮기지 않고 기존 출처 검사를 지킨다.
검토자는 근거 없는 인과 주장과 중간 결과를 최종 판정으로 쓴 문장을 바로잡는다.
2026-12-11~2026-12-16 미국 종가, 복수 종목은 동일가중. 전력설비 2종목의 수익률은 S&P 500 대비 우위, 광학·네트워킹 3종목 대비 우위. 20거래일 시장 베타 조정 후 우위, 일간 등락률 절댓값이 가장 큰 날(2026-11-23)을 추정에서 빼면 우위. 40거래일 시장 베타 조정 후 우위, 일간 등락률 절댓값이 가장 큰 날(2026-11-04)을 추정에서 빼면 우위.
2026-12-14~2026-12-16 미국 종가, 복수 종목은 동일가중. 엔비디아의 수익률은 S&P 500 대비 열위, 기술 업종 대비 열위. 기술 업종 ETF에 대상 종목이 포함될 수 있다. 20거래일 시장 베타 조정 후 우위, 일간 등락률 절댓값이 가장 큰 날(2026-11-23)을 추정에서 빼면 우위. 40거래일 시장 베타 조정 후 우위, 일간 등락률 절댓값이 가장 큰 날(2026-11-23)을 추정에서 빼면 우위.
2026-12-14~2026-12-16 미국 종가, 복수 종목은 동일가중. 엔비디아의 수익률은 S&P 500 대비 열위, 엔비디아 제외 공급망 8종목 대비 열위. 20거래일 시장 베타 조정 후 우위, 일간 등락률 절댓값이 가장 큰 날(2026-11-23)을 추정에서 빼면 우위. 40거래일 시장 베타 조정 후 우위, 일간 등락률 절댓값이 가장 큰 날(2026-11-23)을 추정에서 빼면 우위.

STEP 1 research ledger (source material):
{"alternative":"12/16 유로 하락은 미국 쪽 요인(통제그룹 호조로 1월 인상 확률 약 80% 유지, 21개월 최고 달러)과 ECB 회의 전 포지션 정리가 겹친 달러 전반 강세다. 그렇다면 ECB가 인상과 함께 추가 인상 여지를 남기면 금리차가 좁혀지며 유로가 12/18까지 0.38% 이상 반등(1.0711 이상)한다. 같은 날 파운드도 2026년 최저라는 보도는 유로 고유 요인보다 달러 전반 요인을 시사한다.","data_cutoff":"2026-12-16T22:44:00+00:00","deadline":"2026-12-18T21:00:00+00:00","difference":"시장은 ECB 인상을 거의 확실하게 반영했고(99.1%), 보도 서술은 달러 강세를 연준의 매파적 전망과 미국 지표로 설명한다. 우리는 1주간 2년물 금리차가 유로에 유리하게 좁혀졌는데도 유로가 2% 넘게 내린 점을 들어 금리차 밖의 요인(성장·에너지)을 주된 원인으로 본다. 다만 금리차는 미국 16:00 ET와 독일 현지 마감이 섞인 값이고, 유로/달러 옵션 등 가격 기대 지표는 없다.","execution_status":"watch","expectation":{"description":"ECB 12/17 예금금리 2.50→2.75% 인상: 파생상품 내재 확률 99.1%, 로이터 설문 73명 전원 인상 예상(검색 요약, 원문 미열람). 논쟁은 2027년 3월 추가 인상 여부. 유로/달러 자체의 방향 기대는 측정하지 않았다(옵션 위험반전 등 미수집).","horizon":"2026-12-17 ECB 회의","instrument":"ECB 예금금리 파생상품 내재 인상 확률(12/17 회의)","kind":"market_price","source_ids":["web_search"]},"hash":"e0db9515c37187f60c279a535479a0912c1a57347996f8b82679818e468e9914","id":"us-2026-12-16-euro-growth-energy-vs-rate-gap","input_hash":"1f41e937c5824a0179b6bf9eb4d424c918b3e9fed460b26abf819e7a56553709","invalidation":"같은 컷이 1.0711 이상(+0.38% 이상)이면 견해가 약해지고 달러 전반 강세·포지션 정리 대안이 지지된다. 그 사이는 판정 불가. 12/18 컷이 없거나 basis가 close_1600_et가 아니면 판정 불가. ECB가 12/17에 인상하지 않으면 전제가 바뀌어 판정 불가. 유로가 기준폭 이상 내려도 2년물 금리차가 5bp 이상 벌어졌으면 금리차 경로와 구분되지 않아 메커니즘은 판정 불가. 영란은행 결정(같은 날 보도)과 12/18 미시간대 소비자심리, 미국 쪽 재료는 보정하지 않고 기록한다. 비교 기점은 12/16 16:00 ET 컷이고 기록 시점(약 2시간 뒤)까지의 아시아 장 초반 움직임은 관측하지 않았다. 금리차는 미국 16:00 ET와 독일 현지 마감이 섞인 값이다.","market":"us","mechanism":"유로존은 에너지 순수입 지역이라 유가가 오르면 교역조건과 성장 전망이 함께 나빠진다. PMI가 둔화하면 ECB의 2027년 추가 인상 기대가 낮아지고 성장 차이가 유로 매도를 정당화한다. 이 경로라면 ECB가 인상해도 3월 추가 인상 신호가 약하면 유로는 계속 밀리고, 금리차가 좁혀져도 유로가 내린다. 반대로 금리차 경로라면 매파적 ECB가 금리차를 좁힐 때 유로가 반등한다.","observation":"12/16 16:00 ET 컷: 유로/달러 1.0670(-0.928%), 달러지수 106.588(+0.756%, 60일 기준 2.34배 '큼'), 원/달러 1354.76(+1.04%), 엔/달러 162.20(+0.24%), 브렌트 85.02(+4.14%), WTI 78.88(+4.01%), 금 -1.24%. 12/9→12/16 유로 -2.06%, 달러지수 +1.91%. 미국-독일 2년물 금리차 173.6bp(1주 -1.2bp, 1개월 +3.7bp; 미국 16:00 ET 컷 vs 독일 현지 마감), 10년물 금리차 178.9bp(1주 +1.2bp). 미국 2년물 4.706%(+2.5bp), 1월 회의 뒤 연방기금 선물 내재금리 4.34%. 같은 날 미국 11월 소매판매 0.0%·통제그룹 +0.7%(예상 0.4%, 보도), 미국 S&P 글로벌 종합 PMI 속보 51.3(9개월 최저). 보도: 유로존 종합 PMI 51.3(11월 51.9, 예상 52.0), 서비스 50.9(6개월 최저), 독일·프랑스 부진, 프랑스 정치·재정 위험 언급. 유로/달러 2세션(16:00 ET 컷 기준) 변화 절댓값 평균 0.384%(중앙값 0.28%, 10/12 이후 45개 창).","our_view":"유로 약세는 금리차 확대가 아니라 유로존 성장 둔화와 에너지 가격 반등에 따른 교역조건 악화를 반영한다. ECB 인상은 이미 가격에 있어 회의 자체는 유로를 받치지 못하고, 12/18 16:00 ET 유로/달러 컷은 12/16 컷 1.0670보다 0.38% 이상 낮은 1.0630 이하가 된다.","previous_hash":"3a17b4e547fd8261bb9582d7ec449aff2561aa2822474d842e4bbf4914cfb71f","prospective":true,"question":"12/16 16:00 ET 유로/달러는 1.0670(-0.93%)으로 2026년 최저, 달러지수는 106.59(+0.76%)로 21개월 최고(보도)였다. 12/9 컷 이후 유로는 -2.06%인데 같은 기간 미국-독일 2년물 금리차는 173.6bp로 1주 -1.2bp 좁아졌다. 유로 약세가 금리차가 아니라 유로존 성장 둔화(12월 유로존 종합 PMI 속보 51.3, 예상 52.0 하회)와 에너지 교역조건 악화(같은 날 브렌트 +4.14%, 호르무즈 유조선 피격 보도)를 반영한다면, 이미 99% 가격에 든 12/17 ECB 25bp 인상은 유로를 받치지 못하는가?","recorded_at":"2026-12-16T22:44:14.887313+00:00","report_date":"2026-12-16","sources":[{"id":"market_data","observed_at":"2026-12-16T22:00:00+00:00","provenance":"data/market_data.json collect run 49913729246-1 report_date 2026-12-16, complete=true (indices/stocks Yahoo daily close; yields naver 16:00 ET cut; FX/commodities close_1600_et)","published_at":"2026-12-16T21:52:00+00:00","sha256":"53d8bfc4c36c9f11272f462b83d01ebb578bf4e6e5fdc0d80362cb0d3a2c5c64","snapshot":"evidence/53d8bfc4c36c9f11272f462b83d01ebb578bf4e6e5fdc0d80362cb0d3a2c5c64"},{"id":"macro_lens","observed_at":"2026-12-16T22:00:00+00:00","provenance":"data/macro_lens.json report_date 2026-12-16 (fed funds futures ff_* rows, spread_de_2y 16:00 ET cut vs German local close, S&P Global flash PMI rows; observed_at date only)","published_at":"2026-12-16T21:54:29+00:00","sha256":"e050109681b9e380359dec5f073d22526ba3b09ee7dfd44e29b184433eba83b8","snapshot":"evidence/e050109681b9e380359dec5f073d22526ba3b09ee7dfd44e29b184433eba83b8"},{"id":"history","observed_at":"2026-12-16T22:00:00+00:00","provenance":"data/history/market.jsonl daily rows 2026-07-13..2026-12-16 (collect run 49913729246-1)","published_at":"2026-12-16T21:52:00+00:00","sha256":"926c710164e1c242d4ffd6ec80fe6fa59cea618134e0932c8d84c6f936a74b20","snapshot":"evidence/926c710164e1c242d4ffd6ec80fe6fa59cea618134e0932c8d84c6f936a74b20"},{"id":"web_search","observed_at":"2026-12-16T22:40:00+00:00","provenance":"web search result summaries for 2026-12-16 session (fxstreet, sedaily, world-today-news, AP/bnnbloomberg, invezz, Yahoo, CNBC, spokesman/AP, financefeeds, fxbrokertrust, finimize, defirate, financialmarkets.com, marketscreener/Reuters, morningstar/rankiapro ECB previews, Anadolu via ua.news, stockanalysis/kitco/newsquawk PMI, 24/7 Wall St, fool, gurufocus, cryptobriefing, benzinga); originals not opened (fetch blocked)","published_at":"2026-12-16T21:50:00+00:00","sha256":"d17dcdf2a3f840782f32f75e7ca14733b64e570de2df63f8608bf09255c96b17","snapshot":"evidence/d17dcdf2a3f840782f32f75e7ca14733b64e570de2df63f8608bf09255c96b17"},{"id":"calc_script","observed_at":"2026-12-16T22:41:00+00:00","provenance":"arithmetic script; inputs data/history/market.jsonl incl. 2026-12-16 row","published_at":"2026-12-16T22:41:00+00:00","sha256":"03ab8315814fa55f9932ae3f9c607fc352b0f0745b3adcfa45ce7f80b62f2da5","snapshot":"evidence/03ab8315814fa55f9932ae3f9c607fc352b0f0745b3adcfa45ce7f80b62f2da5"},{"id":"calc_out","observed_at":"2026-12-16T22:41:00+00:00","provenance":"output of calc.py","published_at":"2026-12-16T22:41:00+00:00","sha256":"db7493ccdc866a845b33e44418e38042cdcf555ba3627aa6b0de5df45faa342d","snapshot":"evidence/db7493ccdc866a845b33e44418e38042cdcf555ba3627aa6b0de5df45faa342d"}],"stage":"insight","support":"12/18 16:00 ET 유로/달러 컷이 12/16 컷 1.0670보다 0.38% 이상 낮으면(1.0630 이하) 견해를 지지한다. 기준폭 0.38%는 10/12~12/16 16:00 ET 컷 기준 2세션 변화 절댓값 평균(0.384%, 45개 창). 메커니즘 지지에는 같은 날 macro_lens 미국-독일 2년물 금리차가 12/16 값 173.6bp 이하(금리차가 유로에 불리하게 벌어지지 않음)이면서 브렌트 16:00 ET 컷이 12/16 85.02달러 이상이라는 확인이 함께 필요하다.","test_start_at":"2026-12-17T13:15:00+00:00","title":"유로 약세의 원인 — 12월 17일 ECB 인상 뒤에도 유로가 밀리는가","type":"hypothesis"}
{"data_cutoff":"2026-12-16T22:44:00+00:00","direction":"undecidable","hash":"85b6526c09ed850d0acebce8478f53aeb03b7e549cc286f7a72e7055f8c07d1b","hypothesis_id":"us-2026-12-10-ppi-retail-vs-front-loaded-path","id":"us-2026-12-16-review-ppi-retail-final","input_hash":"f2a2696973c699860708c25cef6334b24b87d3ec7b86881f3bec6a57fd72baf4","market":"us","mechanism":"undecidable","performance":{"reason":"관찰 단계 가설로 포지션·실현 손익이 없다.","status":"unavailable"},"previous_hash":"e0db9515c37187f60c279a535479a0912c1a57347996f8b82679818e468e9914","rationale":"결론일(12/16 16:00 ET) 판정. 사전 기준을 그대로 적용한다. 12/16 16:00 ET 2년물 컷 4.706%(basis cut_1600_et, +2.5bp)는 12/10 컷 4.769% 대비 -6.3bp로 지지 문턱 4.674%(-9.5bp)에 3.2bp 못 미치고 약화 문턱 4.864%와도 멀어 방향은 판정 불가다. 메커니즘 지지 조건인 1월 회의 뒤 내재금리 4.27% 이하도 충족하지 못했다: 4.34%(12/10 4.32%, 12/15 4.345%), 6개월 월물 4.63%(12/10과 같음, 목표 중간 대비 +50.5bp). 판정 불가 사유는 '전제 미충족'이다 — 견해는 'PPI와 소매판매가 앞당긴 경로를 새로 확인해 주지 않으면'을 전제로 했는데, 11월 PPI 근원(식품·에너지 제외) +0.4%는 예상 0.2%를 웃돌았고(12/15 기록), 11월 소매판매는 헤드라인 0.0%(Census, 휘발유 주유소 -5.3%)였지만 통제그룹은 +0.7%로 예상 0.4%를 웃돌았다(보도; Census 표 1로 우리가 계산한 값 0.73%). 지표가 경로를 오히려 확인했고, 선물 1월 인상 확률은 발표 뒤 약 80~81.5%로 오전과 거의 같았다(보도). 따라서 12/10 이후 2년물 하락분(-6.3bp)은 정책 경로 완화가 아니라 12/14~15 주식 매도기의 안전자산 수요 패턴과 겹치며(12/15 블룸버그 요약), 주가가 반등한 12/16에 2년물은 +2.5bp, 10·30년 +5.8bp로 되돌았다 — 대안(가이던스에 고정된 경로, 위험회피 하락의 되돌림)과 같은 방향이나 대안의 약화 문턱까지 오르지는 않았다. S&P 500 12/10 종가 대비 -1.03%로 ±5% 조건 밖. 다음에 확인할 자료: 12/23 PCE·GDP와 1월 회의 뒤 내재금리(ff_post_m1). 이 가설을 닫는다. 동결 중심의 6개월 정책 전망은 원장 밖 매크로 판단에서 재검토가 필요하다.","recorded_at":"2026-12-16T22:44:15.024851+00:00","report_date":"2026-12-16","sources":[{"id":"market_data","observed_at":"2026-12-16T22:00:00+00:00","provenance":"data/market_data.json collect run 49913729246-1 report_date 2026-12-16, complete=true (indices/stocks Yahoo daily close; yields naver 16:00 ET cut; FX/commodities close_1600_et)","published_at":"2026-12-16T21:52:00+00:00","sha256":"53d8bfc4c36c9f11272f462b83d01ebb578bf4e6e5fdc0d80362cb0d3a2c5c64","snapshot":"evidence/53d8bfc4c36c9f11272f462b83d01ebb578bf4e6e5fdc0d80362cb0d3a2c5c64"},{"id":"macro_lens","observed_at":"2026-12-16T22:00:00+00:00","provenance":"data/macro_lens.json report_date 2026-12-16 (fed funds futures ff_* rows, spread_de_2y 16:00 ET cut vs German local close, S&P Global flash PMI rows; observed_at date only)","published_at":"2026-12-16T21:54:29+00:00","sha256":"e050109681b9e380359dec5f073d22526ba3b09ee7dfd44e29b184433eba83b8","snapshot":"evidence/e050109681b9e380359dec5f073d22526ba3b09ee7dfd44e29b184433eba83b8"},{"id":"history","observed_at":"2026-12-16T22:00:00+00:00","provenance":"data/history/market.jsonl daily rows 2026-07-13..2026-12-16 (collect run 49913729246-1)","published_at":"2026-12-16T21:52:00+00:00","sha256":"926c710164e1c242d4ffd6ec80fe6fa59cea618134e0932c8d84c6f936a74b20","snapshot":"evidence/926c710164e1c242d4ffd6ec80fe6fa59cea618134e0932c8d84c6f936a74b20"},{"id":"retail","observed_at":"2026-12-16T22:00:00+00:00","provenance":"Census Advance Monthly Retail Trade November 2026, https://www.census.gov/retail/marts/www/marts_current.pdf (verified Actions copy data/releases/retail-sales.txt)","published_at":"2026-12-16T13:30:00+00:00","sha256":"ea29a84352487608101299382737d1743ce48cb542f6da5357eff7ff89ac6bd0","snapshot":"evidence/ea29a84352487608101299382737d1743ce48cb542f6da5357eff7ff89ac6bd0"},{"id":"web_search","observed_at":"2026-12-16T22:40:00+00:00","provenance":"web search result summaries for 2026-12-16 session (fxstreet, sedaily, world-today-news, AP/bnnbloomberg, invezz, Yahoo, CNBC, spokesman/AP, financefeeds, fxbrokertrust, finimize, defirate, financialmarkets.com, marketscreener/Reuters, morningstar/rankiapro ECB previews, Anadolu via ua.news, stockanalysis/kitco/newsquawk PMI, 24/7 Wall St, fool, gurufocus, cryptobriefing, benzinga); originals not opened (fetch blocked)","published_at":"2026-12-16T21:50:00+00:00","sha256":"d17dcdf2a3f840782f32f75e7ca14733b64e570de2df63f8608bf09255c96b17","snapshot":"evidence/d17dcdf2a3f840782f32f75e7ca14733b64e570de2df63f8608bf09255c96b17"},{"id":"calc_script","observed_at":"2026-12-16T22:41:00+00:00","provenance":"arithmetic script; inputs data/history/market.jsonl incl. 2026-12-16 row","published_at":"2026-12-16T22:41:00+00:00","sha256":"03ab8315814fa55f9932ae3f9c607fc352b0f0745b3adcfa45ce7f80b62f2da5","snapshot":"evidence/03ab8315814fa55f9932ae3f9c607fc352b0f0745b3adcfa45ce7f80b62f2da5"},{"id":"calc_out","observed_at":"2026-12-16T22:41:00+00:00","provenance":"output of calc.py","published_at":"2026-12-16T22:41:00+00:00","sha256":"db7493ccdc866a845b33e44418e38042cdcf555ba3627aa6b0de5df45faa342d","snapshot":"evidence/db7493ccdc866a845b33e44418e38042cdcf555ba3627aa6b0de5df45faa342d"}],"status":"closed","type":"review"}
{"data_cutoff":"2026-12-16T22:44:00+00:00","direction":"undecidable","hash":"a1449717b672e4d0b993cb8215bae52a3553f83c9b3beb579df3cd6b4186531b","hypothesis_id":"us-2026-12-11-ai-buildout-vs-chips-split","id":"us-2026-12-16-review-ai-buildout-interim","input_hash":"1b8a7c39b16f1818c7fd2fe49f585eca33fd6b1f08cdb1120331e94ca51c3743","market":"us","mechanism":"undecidable","performance":{"reason":"관찰 단계 가설로 포지션·실현 손익이 없다.","status":"unavailable"},"previous_hash":"85b6526c09ed850d0acebce8478f53aeb03b7e549cc286f7a72e7055f8c07d1b","rationale":"중간 점검(결론일 12/18 16:00 ET 유지). 12/11 종가→12/16 종가 누적: 전력 2종 같은 비중 +8.562%(GE 버노바 +11.992%, 버티브 +5.131%), 광학·네트워킹 3종 +5.943%(마벨 +6.913%, 코히런트 +1.231%, 루멘텀 +9.684%), 차이 +2.619%p로 견해 반대쪽이며 약화 문턱 +6.55%p까지 3.93%p 남았다. 12/16 하루는 전력 +8.150% vs 광학 +5.838%(차이 +2.312%p). 전력 쪽 상승 재료: GE 버노바의 분기 배당 두 배(1.00달러)·자사주 매입 200억 달러 확대(12/15 발표, 검색 요약)라는 종목 고유 재료와, 자빌 실적의 AI 가이던스 상향이 AI 인프라 둔화 우려를 덜었다는 보도(cryptobriefing 단일 출처, 미확인). 엔스케일 자금조달 마감·엔비디아 보증 합의 보도는 여전히 없어 건설 자금 경로 자체의 새 증거는 없다. S&P 500 12/11 종가 대비 -1.303%로 5% 조건 밖. 같은 날 반도체 전반 반등(필라델피아 반도체 약 +6%, 보도)과 함께 전력 설비가 더 크게 올라, 12/10 전력 설비 낙폭이 고베타 위험회피 매도였다는 대안 쪽으로 기울었다 — 결론은 12/18.","recorded_at":"2026-12-16T22:44:15.132896+00:00","report_date":"2026-12-16","sources":[{"id":"market_data","observed_at":"2026-12-16T22:00:00+00:00","provenance":"data/market_data.json collect run 49913729246-1 report_date 2026-12-16, complete=true (indices/stocks Yahoo daily close; yields naver 16:00 ET cut; FX/commodities close_1600_et)","published_at":"2026-12-16T21:52:00+00:00","sha256":"53d8bfc4c36c9f11272f462b83d01ebb578bf4e6e5fdc0d80362cb0d3a2c5c64","snapshot":"evidence/53d8bfc4c36c9f11272f462b83d01ebb578bf4e6e5fdc0d80362cb0d3a2c5c64"},{"id":"history","observed_at":"2026-12-16T22:00:00+00:00","provenance":"data/history/market.jsonl daily rows 2026-07-13..2026-12-16 (collect run 49913729246-1)","published_at":"2026-12-16T21:52:00+00:00","sha256":"926c710164e1c242d4ffd6ec80fe6fa59cea618134e0932c8d84c6f936a74b20","snapshot":"evidence/926c710164e1c242d4ffd6ec80fe6fa59cea618134e0932c8d84c6f936a74b20"},{"id":"web_search","observed_at":"2026-12-16T22:40:00+00:00","provenance":"web search result summaries for 2026-12-16 session (fxstreet, sedaily, world-today-news, AP/bnnbloomberg, invezz, Yahoo, CNBC, spokesman/AP, financefeeds, fxbrokertrust, finimize, defirate, financialmarkets.com, marketscreener/Reuters, morningstar/rankiapro ECB previews, Anadolu via ua.news, stockanalysis/kitco/newsquawk PMI, 24/7 Wall St, fool, gurufocus, cryptobriefing, benzinga); originals not opened (fetch blocked)","published_at":"2026-12-16T21:50:00+00:00","sha256":"d17dcdf2a3f840782f32f75e7ca14733b64e570de2df63f8608bf09255c96b17","snapshot":"evidence/d17dcdf2a3f840782f32f75e7ca14733b64e570de2df63f8608bf09255c96b17"},{"id":"calc_script","observed_at":"2026-12-16T22:41:00+00:00","provenance":"arithmetic script; inputs data/history/market.jsonl incl. 2026-12-16 row","published_at":"2026-12-16T22:41:00+00:00","sha256":"03ab8315814fa55f9932ae3f9c607fc352b0f0745b3adcfa45ce7f80b62f2da5","snapshot":"evidence/03ab8315814fa55f9932ae3f9c607fc352b0f0745b3adcfa45ce7f80b62f2da5"},{"id":"calc_out","observed_at":"2026-12-16T22:41:00+00:00","provenance":"output of calc.py","published_at":"2026-12-16T22:41:00+00:00","sha256":"db7493ccdc866a845b33e44418e38042cdcf555ba3627aa6b0de5df45faa342d","snapshot":"evidence/db7493ccdc866a845b33e44418e38042cdcf555ba3627aa6b0de5df45faa342d"}],"status":"open","type":"review"}
{"data_cutoff":"2026-12-16T22:44:00+00:00","direction":"undecidable","hash":"4d0a070f5d077e84785352669e25ed0eaf2fa553b43a115a423dddb54b310fd5","hypothesis_id":"us-2026-12-14-nvidia-guarantor-financing-risk","id":"us-2026-12-16-review-nvidia-guarantor-interim","input_hash":"6ead601b0d83efafae094eb7d000eea22a6bf958fe56b495ba03e8be9701ad88","market":"us","mechanism":"undecidable","performance":{"reason":"관찰 단계 가설로 포지션·실현 손익이 없다.","status":"unavailable"},"previous_hash":"a1449717b672e4d0b993cb8215bae52a3553f83c9b3beb579df3cd6b4186531b","rationale":"중간 점검(결론일 12/18 16:00 ET 유지). 12/14 종가 123.62→12/16 종가 123.28달러: 엔비디아 -0.275%, S&P 500 -0.150%(6,984.58→6,974.08), 차이 -0.125%p로 지지 문턱 -4.78%p에서 멀어졌다(12/15 -2.255%p). 12/16 하루 엔비디아 +3.405%, S&P 500 +1.170%. 공급망 8종 같은 비중 12/14→12/16 +7.763%로 엔비디아(-0.275%)보다 훨씬 높아 '엔비디아에 위험 집중' 조건은 충족 중이지만, 방향 기준(S&P 500 대비)은 판정 범위 안이다. 12/16 엔비디아 고유 재료는 보증·자금조달이 아니다: 트럼프 대통령이 시진핑 주석에게 대중 칩 수출 확대 의향을 밝혔다는 신화통신 보도(CNBC)가 반도체 전반을 올렸고, 뉴욕주 법무장관이 CEO 관련 민사 조사에 착수했다는 AP 보도가 나왔다. 엔비디아(+3.4%)는 필라델피아 반도체 지수(약 +6%, 보도)·AMD(+9.3%)보다 덜 올랐다. 엔스케일 브리지론 보증 합의 등 보증 관련 새 재료는 없다. 12/17 러트닉 상무장관 상원 은행위 증언(대중 수출 관리), 12/17 마이크론 실적, 12/18 분기 만기가 남았다. S&P 500 누적 -0.150%로 5% 조건 밖.","recorded_at":"2026-12-16T22:44:15.236395+00:00","report_date":"2026-12-16","sources":[{"id":"market_data","observed_at":"2026-12-16T22:00:00+00:00","provenance":"data/market_data.json collect run 49913729246-1 report_date 2026-12-16, complete=true (indices/stocks Yahoo daily close; yields naver 16:00 ET cut; FX/commodities close_1600_et)","published_at":"2026-12-16T21:52:00+00:00","sha256":"53d8bfc4c36c9f11272f462b83d01ebb578bf4e6e5fdc0d80362cb0d3a2c5c64","snapshot":"evidence/53d8bfc4c36c9f11272f462b83d01ebb578bf4e6e5fdc0d80362cb0d3a2c5c64"},{"id":"history","observed_at":"2026-12-16T22:00:00+00:00","provenance":"data/history/market.jsonl daily rows 2026-07-13..2026-12-16 (collect run 49913729246-1)","published_at":"2026-12-16T21:52:00+00:00","sha256":"926c710164e1c242d4ffd6ec80fe6fa59cea618134e0932c8d84c6f936a74b20","snapshot":"evidence/926c710164e1c242d4ffd6ec80fe6fa59cea618134e0932c8d84c6f936a74b20"},{"id":"movers","observed_at":"2026-12-16T22:00:00+00:00","provenance":"data/movers.json report_date 2026-12-16 (S&P 500 top-60 dollar volume, Yahoo)","published_at":"2026-12-16T21:54:00+00:00","sha256":"4810f5f18a26d2be50e5cebd7a70111d1174563423a8c6fe65a91bbc5f6f84de","snapshot":"evidence/4810f5f18a26d2be50e5cebd7a70111d1174563423a8c6fe65a91bbc5f6f84de"},{"id":"web_search","observed_at":"2026-12-16T22:40:00+00:00","provenance":"web search result summaries for 2026-12-16 session (fxstreet, sedaily, world-today-news, AP/bnnbloomberg, invezz, Yahoo, CNBC, spokesman/AP, financefeeds, fxbrokertrust, finimize, defirate, financialmarkets.com, marketscreener/Reuters, morningstar/rankiapro ECB previews, Anadolu via ua.news, stockanalysis/kitco/newsquawk PMI, 24/7 Wall St, fool, gurufocus, cryptobriefing, benzinga); originals not opened (fetch blocked)","published_at":"2026-12-16T21:50:00+00:00","sha256":"d17dcdf2a3f840782f32f75e7ca14733b64e570de2df63f8608bf09255c96b17","snapshot":"evidence/d17dcdf2a3f840782f32f75e7ca14733b64e570de2df63f8608bf09255c96b17"},{"id":"calc_script","observed_at":"2026-12-16T22:41:00+00:00","provenance":"arithmetic script; inputs data/history/market.jsonl incl. 2026-12-16 row","published_at":"2026-12-16T22:41:00+00:00","sha256":"03ab8315814fa55f9932ae3f9c607fc352b0f0745b3adcfa45ce7f80b62f2da5","snapshot":"evidence/03ab8315814fa55f9932ae3f9c607fc352b0f0745b3adcfa45ce7f80b62f2da5"},{"id":"calc_out","observed_at":"2026-12-16T22:41:00+00:00","provenance":"output of calc.py","published_at":"2026-12-16T22:41:00+00:00","sha256":"db7493ccdc866a845b33e44418e38042cdcf555ba3627aa6b0de5df45faa342d","snapshot":"evidence/db7493ccdc866a845b33e44418e38042cdcf555ba3627aa6b0de5df45faa342d"}],"status":"open","type":"review"}
{"data_cutoff":"2026-12-16T22:44:00+00:00","direction":"undecidable","hash":"4deb00e50e1563f54f57fe5a08391a3d7d0b5eed4c2d8a18302dec307a423e32","hypothesis_id":"us-2026-12-15-micron-print-vs-memory-peak","id":"us-2026-12-16-review-micron-print-pre","input_hash":"97ac9b93733c5609c73a0cfe6fec66f5a755f7af37496775dc89130451d07bf7","market":"us","mechanism":"undecidable","performance":{"reason":"관찰 단계 가설로 포지션·실현 손익이 없다.","status":"unavailable"},"previous_hash":"4d0a070f5d077e84785352669e25ed0eaf2fa553b43a115a423dddb54b310fd5","rationale":"시험 창 전 기록(시험은 12/17 종가→12/18 종가, 결론일 12/18 16:00 ET 유지). 12/16 마이크론은 801.79달러 +7.875%(S&P 500 대비 +6.705%p)로 실적 전날 크게 올랐다. 재료는 애플이 마이크론 버지니아 매너서스 공장에서 85억 달러어치 메모리를 사기로 한 계약(CNBC; 2028년 생산 시작, 애플 자체 5G 모뎀용 특수 메모리이며 주력 DRAM·HBM이 아니다)과 트럼프-시진핑 칩 협력 보도다. 같은 날 샌디스크 +11.87%, 웨스턴디지털 +11.06%, 시게이트 +11.14%(movers.json)로 저장장치가 더 올랐다. 실적 전 상승폭이 커져 시험 기점(12/17 종가)이 높아졌고, 가이던스가 기대에 그치면 '이미 반영' 반응이 나올 여지가 커졌다 — 기준과 기한은 바꾸지 않는다. 9/30 회사 가이던스(1분기 매출 615억 달러 ±15억, 총이익률 약 86.25%, 검색 요약)가 비교 기준이며 컨센서스 수치는 출처마다 달라 쓰지 않는다. 실적 발표 시각(12/17 장 마감 뒤)은 CNBC '목요일 실적' 서술로만 확인했다.","recorded_at":"2026-12-16T22:44:15.340532+00:00","report_date":"2026-12-16","sources":[{"id":"market_data","observed_at":"2026-12-16T22:00:00+00:00","provenance":"data/market_data.json collect run 49913729246-1 report_date 2026-12-16, complete=true (indices/stocks Yahoo daily close; yields naver 16:00 ET cut; FX/commodities close_1600_et)","published_at":"2026-12-16T21:52:00+00:00","sha256":"53d8bfc4c36c9f11272f462b83d01ebb578bf4e6e5fdc0d80362cb0d3a2c5c64","snapshot":"evidence/53d8bfc4c36c9f11272f462b83d01ebb578bf4e6e5fdc0d80362cb0d3a2c5c64"},{"id":"history","observed_at":"2026-12-16T22:00:00+00:00","provenance":"data/history/market.jsonl daily rows 2026-07-13..2026-12-16 (collect run 49913729246-1)","published_at":"2026-12-16T21:52:00+00:00","sha256":"926c710164e1c242d4ffd6ec80fe6fa59cea618134e0932c8d84c6f936a74b20","snapshot":"evidence/926c710164e1c242d4ffd6ec80fe6fa59cea618134e0932c8d84c6f936a74b20"},{"id":"movers","observed_at":"2026-12-16T22:00:00+00:00","provenance":"data/movers.json report_date 2026-12-16 (S&P 500 top-60 dollar volume, Yahoo)","published_at":"2026-12-16T21:54:00+00:00","sha256":"4810f5f18a26d2be50e5cebd7a70111d1174563423a8c6fe65a91bbc5f6f84de","snapshot":"evidence/4810f5f18a26d2be50e5cebd7a70111d1174563423a8c6fe65a91bbc5f6f84de"},{"id":"web_search","observed_at":"2026-12-16T22:40:00+00:00","provenance":"web search result summaries for 2026-12-16 session (fxstreet, sedaily, world-today-news, AP/bnnbloomberg, invezz, Yahoo, CNBC, spokesman/AP, financefeeds, fxbrokertrust, finimize, defirate, financialmarkets.com, marketscreener/Reuters, morningstar/rankiapro ECB previews, Anadolu via ua.news, stockanalysis/kitco/newsquawk PMI, 24/7 Wall St, fool, gurufocus, cryptobriefing, benzinga); originals not opened (fetch blocked)","published_at":"2026-12-16T21:50:00+00:00","sha256":"d17dcdf2a3f840782f32f75e7ca14733b64e570de2df63f8608bf09255c96b17","snapshot":"evidence/d17dcdf2a3f840782f32f75e7ca14733b64e570de2df63f8608bf09255c96b17"},{"id":"calc_script","observed_at":"2026-12-16T22:41:00+00:00","provenance":"arithmetic script; inputs data/history/market.jsonl incl. 2026-12-16 row","published_at":"2026-12-16T22:41:00+00:00","sha256":"03ab8315814fa55f9932ae3f9c607fc352b0f0745b3adcfa45ce7f80b62f2da5","snapshot":"evidence/03ab8315814fa55f9932ae3f9c607fc352b0f0745b3adcfa45ce7f80b62f2da5"},{"id":"calc_out","observed_at":"2026-12-16T22:41:00+00:00","provenance":"output of calc.py","published_at":"2026-12-16T22:41:00+00:00","sha256":"db7493ccdc866a845b33e44418e38042cdcf555ba3627aa6b0de5df45faa342d","snapshot":"evidence/db7493ccdc866a845b33e44418e38042cdcf555ba3627aa6b0de5df45faa342d"}],"status":"open","type":"review"}
{"candidate_ids":["us-2026-12-16-euro-growth-energy-vs-rate-gap"],"central_questions":["11월 소매판매는 헤드라인 0.0%였지만 통제그룹 +0.7%(예상 0.4%)로 1월 인상 확률이 약 80%에 머물렀고, 2년물은 4.706%(+2.5bp)로 되올라 12/10 이후 하락분 일부를 되돌렸다. 같은 날 S&P 글로벌 종합 PMI 속보는 51.3(9개월 최저), 산업생산은 -0.1%로 성장 지표가 갈렸다. 정책 경로는 지표 둔화가 아니라 연준 가이던스에 고정돼 있는가 — 12/23 PCE·GDP까지 1월 회의 뒤 내재금리(4.34%)가 움직이는가","달러지수가 21개월 최고(106.59, +0.76%), 유로가 2026년 최저(1.0670, -0.93%)로 움직였는데 미국-독일 2년물 금리차는 1주 -1.2bp 좁아졌다. 유로 약세가 금리차가 아니라 유로존 성장 둔화와 유가 반등(브렌트 +4.14%, 호르무즈 유조선 피격 보도)을 반영한다면 12/17 ECB 인상(가격 99%) 뒤에도 유로는 밀리는가 — 같은 날 반도체·메모리 급반등(마이크론-애플 85억 달러 계약, 대중 칩 수출 확대 보도)과 별개로 원/달러 +1.04%는 원화 현금 비중의 환산 수익에 직접 걸린다"],"data_cutoff":"2026-12-16T22:44:00+00:00","hash":"f733e834553ead9955cae530a0a4ced08309ef33fd9f62e6b79cc94c5eb03a6a","id":"us-2026-12-16-daily-cycle","input_hash":"79875d1f9b44cf38b720c3535d64bb04f49c8b0381b4ed17248830c5536cc84b","market":"us","no_candidate_reason":"","previous_hash":"4deb00e50e1563f54f57fe5a08391a3d7d0b5eed4c2d8a18302dec307a423e32","recorded_at":"2026-12-16T22:44:24.166106+00:00","report_date":"2026-12-16","reviewed_ids":["us-2026-12-16-review-ppi-retail-final","us-2026-12-16-review-ai-buildout-interim","us-2026-12-16-review-nvidia-guarantor-interim","us-2026-12-16-review-micron-print-pre"],"sources":[{"id":"market_data","observed_at":"2026-12-16T22:00:00+00:00","provenance":"data/market_data.json collect run 49913729246-1 report_date 2026-12-16, complete=true (indices/stocks Yahoo daily close; yields naver 16:00 ET cut; FX/commodities close_1600_et)","published_at":"2026-12-16T21:52:00+00:00","sha256":"53d8bfc4c36c9f11272f462b83d01ebb578bf4e6e5fdc0d80362cb0d3a2c5c64","snapshot":"evidence/53d8bfc4c36c9f11272f462b83d01ebb578bf4e6e5fdc0d80362cb0d3a2c5c64"},{"id":"web_search","observed_at":"2026-12-16T22:40:00+00:00","provenance":"web search result summaries for 2026-12-16 session (fxstreet, sedaily, world-today-news, AP/bnnbloomberg, invezz, Yahoo, CNBC, spokesman/AP, financefeeds, fxbrokertrust, finimize, defirate, financialmarkets.com, marketscreener/Reuters, morningstar/rankiapro ECB previews, Anadolu via ua.news, stockanalysis/kitco/newsquawk PMI, 24/7 Wall St, fool, gurufocus, cryptobriefing, benzinga); originals not opened (fetch blocked)","published_at":"2026-12-16T21:50:00+00:00","sha256":"d17dcdf2a3f840782f32f75e7ca14733b64e570de2df63f8608bf09255c96b17","snapshot":"evidence/d17dcdf2a3f840782f32f75e7ca14733b64e570de2df63f8608bf09255c96b17"}],"type":"cycle","unresolved":[]}

Codex proposed macro book (review target):
{
  "report_date": "2026-12-16",
  "horizon": "3-6개월",
  "regime": {
    "growth": 0,
    "inflation": 1,
    "since": "2026-11-10",
    "thesis": "성장 점수는 -0.06으로 보합이다. 유류비를 제외한 소비는 견조하지만 산업생산은 두 달 연속 감소했다. 가용 지표 기준 물가 점수는 +0.60으로 재가속을 가리켜 비용압박 국면을 유지한다."
  },
  "policy_path": {
    "stance": "동결 중심 — 향후 6개월 추가 인상 없음, 확신은 낮아짐",
    "timing": "12월 9일 25bp 인상으로 4.00~4.25%. 2027년 1월 27일과 3월 17일을 포함해 6월까지 동결을 예상한다.",
    "prob_status": "unverified",
    "prob_note": "12월 16일 마감 시점의 1월 인상 확률은 CME FedWatch에서 직접 확인하지 못했다. 16일 보도는 80.4%(Finimize 인용), 81.5%(FXStreet)로 집계 시각이 다를 수 있다.",
    "thesis": "12월 16일 2년물이 4.706%로 기존 수정 조건 4.864%에 못 미쳤다. 가용 지표 기준 물가 재가속과 예상을 웃돈 근원 PPI·소매판매 통제그룹은 인상 근거다. 그러나 고용과 실질임금, 설비 생산 부진이 가계와 기업 지출을 제약해 연준이 추가 긴축을 하반기로 미룰 가능성을 더 높게 본다.",
    "falsifier": "12월 근원 CPI 전월비가 0.3% 이상이면 6개월 전망을 25bp 인상으로, 0.4% 이상이면 50bp 인상으로 바꾼다.",
    "outlook": {
      "horizon": "6개월",
      "direction": "동결",
      "change_bp": 0,
      "basis": "가용 지표 기준 10월 근원 PCE 3개월 연율 3.63%는 2%를 웃돌고 11월 실업률 4.0%는 연준 장기 전망 4.2%보다 낮으며 실질 정책금리도 중립 추정치보다 낮지만 고용 감소와 구매력 약화, 저신용 기업의 차환 부담으로 상반기 중 추가 인상은 어려울 것으로 본다.",
      "vs_market_bp": -51
    }
  },
  "transmission": {
    "equities": {
      "direction": 0,
      "since": "2026-08-17",
      "channel": "소비가 견조해도 설비 생산 감소와 높은 차환 비용이 경기민감주의 이익 회복을 제약한다.",
      "confirm": "ISM 제조업 확장세 강화와 설비 생산 반등 또는 10년물 4.5% 하회"
    },
    "bonds": {
      "direction": 1,
      "since": "2026-12-10",
      "channel": "가용 지표 기준 물가 재가속으로 확신은 약하지만 동결 시 6월물에 반영된 50.5bp 인상 기대가 약해져 중단기 금리가 하락할 여지가 있다.",
      "confirm": "12월 근원 CPI가 전월비 0.3% 이상이면 재검토하고 30년물이 5.4%를 넘어 5거래일 머물면 장기채 전망을 낮춘다."
    },
    "fx": {
      "direction": 0,
      "since": "2026-11-10",
      "channel": "미국의 단기 금리 우위와 유럽의 에너지 수입 부담이 달러를 지지하나 독일·일본과의 금리차는 한 주간 축소됐다.",
      "confirm": "DXY 20일 -3% 이상 하락 또는 FedWatch 인하 확률 재등장 시 비우호, 1월 회의 50bp 인상 가능성이 선물에 나타나면 우호"
    },
    "energy": {
      "direction": 0,
      "since": "2026-08-17",
      "channel": "호르무즈 통항 위험에도 WTI 근월물 프리미엄이 줄어 단기 공급난이 오래갈지는 불확실하다.",
      "confirm": "호르무즈 통항과 공급 차질 지속 여부, 운송 정상화 확인"
    },
    "metals": {
      "direction": 0,
      "since": "2026-11-10",
      "channel": "실질금리가 하락하면 금 보유의 기회비용이 줄지만 달러 강세와 추가 인상 가능성이 제약이다.",
      "confirm": "10Y 실질금리(TIPS) 추가 하락 또는 금 20일 수익률 +15% 상회"
    },
    "memory": {
      "direction": 1,
      "since": "2026-08-17",
      "channel": "클라우드 신규 계약이 서버용 수요를 뒷받침한다. 애플 모뎀용 계약만으로는 주력 메모리의 가격 상승 지속 여부를 판단하기 어렵다.",
      "confirm": "12월 17일 마이크론의 차기 분기 매출 전망이 직전 분기 실적을 웃도는지, 메모리 가격 상승이 이어지는지 점검한다."
    },
    "ai_infra": {
      "direction": 0,
      "since": "2026-08-17",
      "channel": "클라우드 신규 계약에도 자금조달 부담으로 데이터센터 착공과 전력설비 발주가 지연될 위험이 있다.",
      "confirm": "30Y가 5.4% 상회로 추가 상승하는지 또는 하이퍼스케일러 4분기 capex 가이던스"
    }
  },
  "last_seen": {
    "JOLTS Job Openings": [
      "2026-10-01",
      7739.0
    ],
    "Initial Jobless Claims": [
      "2026-12-05",
      193000.0
    ],
    "Initial Claims 4-wk MA": [
      "2026-12-05",
      191750.0
    ],
    "Continuing Jobless Claims": [
      "2026-11-28",
      1661000.0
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
      "2026-10-01",
      1309.0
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
      "2026-11-01",
      6.3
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
    "Labor": "보합",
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
