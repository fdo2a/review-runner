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

## 2026-12-14 당시 검색 요약 research/us/evidence/5d23af8ecdc430da5bf6bc0c6d9565fa071cdec22601e319dc58b6f6f547914a
Web search result summaries, observed 2026-12-14 21:40-22:05 UTC (WebSearch tool; article pages NOT opened - WebFetch blocked: host resolution fails in this session). Report date 2026-12-14 (US Monday session).

[Market wrap]
- Reuters (via search summary): S&P 500 -82.48 (-1.17%) 6,983.69; Nasdaq -280.48 (-1.19%) 23,307.48; Dow -495.85 (-1.01%) 48,498.03. Chipmakers/AI-linked shares under pressure after last week's selloff; tied to Nvidia flagging AI financing risks and Nscale funding problem (West Virginia data center pause). Oracle +~4% after hours on FQ2 revenue $22.09B above expectations. Micron reports later in week; inflation data Tuesday. (finance.yahoo.com "Wall Street falls with chip stocks; AI concerns linger"; tipranks "U.S. Stocks Give Up Early Gains Ahead of Oracle Earnings"; squawknews)
- Nasdaq up as much as ~1.4-1.5% early, then reversed; S&P 500 -1.15% to 6,984.58; banks among biggest drags: JPMorgan ~-3%, BofA and Wells Fargo ~-2% each (CNBC "Dow drops nearly 500 points as tech and bank stocks flounder", cnbc.com/2026/12/13/stock-market-today-live-updates.html; kalkinemedia ASX wrap 15 Dec; archynewsy; coindesk live 2026-12-14).
- Reversal reasons reported: AP - worries that higher rates slow the economy weighed on banks; AI infrastructure financing concerns; Broadcom early gain faded; one report: reversal began before noon with no single catalyst (cp24 / AP "US stocks sink after early gains evaporate"; globaleye24; yahoo live "Nvidia, tech stocks lead sharp reversal lower"; stocktitan live).
- Banks: worries about cyberattacks on the financial system / AI-linked cyber threats; Jefferies cut earnings forecasts for major US banks; KRE record 10-session losing streak through Dec 11 (single source); JPM ~19% below August record (search summaries; "11 straight sessions" claim NOT confirmed).
- Prior week: Dow and S&P 500 weekly losses >3%, Nasdaq ~2.5%, on AI spending concerns and prospect of further Fed hikes (fa-mag "Stocks Hit By AI Funding Fears On Fed-Hike Wagers").

[Rates / Fed]
- CNBC "Treasury yields slide as equities fall again to start the week" (cnbc.com/2026/12/14/treasury-yields-bonds-fed.html): yields fell as investors sought safety amid another equity selloff; 10Y 4.853%, 2Y 4.734% (time of quote not given in summary). Fed raised 25bp Wednesday (Dec 9) to 4.00-4.25%. Traders see >80% chance of another quarter-point hike (January), per CME FedWatch.
- Investing.com analysis "The Fed Is Doing the Dollar's Heavy Lifting": FedWatch 85% at 07:00 GMT vs 69% a week earlier (date of 07:00 GMT reading not confirmed as Dec 14).
- Consensus (fxbrokertrust / e8markets / newsbeep week-ahead previews): Nov PPI (Tue Dec 15) headline -0.2% m/m vs +0.3% prior; core PPI +0.2% vs +0.3% prior. Nov retail sales (Wed Dec 16) 0.0% m/m vs +0.2% prior. (Preview sites, not survey originals.)
- Lisa Cook: White House closed-door hearing Monday on firing for cause; Cook did not attend (Yahoo/NPR/Semafor); Hassett letter says no active DOJ criminal investigation (CNBC 2026-12-14). No outcome reported in results; no market reaction found.

[Nvidia / AI financing]
- Nvidia flagged AI financing risks in a delayed filing released shortly before Monday's session - first official acknowledgment (search summary of tokenpost / cryptobriefing / invezz). 10-Q language (sec.gov search summary): commitments, guarantees and commercial arrangements expose Nvidia to financial, counterparty and execution risks; if AI clouds do not sell committed capacity to third parties Nvidia has agreed to purchase that capacity; guarantees tied to leases; customer guarantees total up to $118B (single source, beinsure/gazewire).
- Evercore ISI cut NVDA PT to $151 from $184 (In Line), citing neocloud financing difficulties (Lambda 352MW Beacon Point Phase 2 contract termination risk; Nscale 1.37GW Monarch lacking complete financing); neocloud revenue contribution 2028 cut to $64B from $177B (investing.com, gurufocus, yahoo). BofA cut PT to $180 from $280, keeps Buy (stocktwits; rationale single secondary source).
- Same-day reports put SOX -1.1%, Intel -3.7%, Qualcomm -3.9% at some intraday point (single source; differs from close data).

[Movers]
- Boeing: GE Aerospace said a proposed fix for GE9X (777X engine) seal durability issue failed validation; pursuing alternative design; first 777X deliveries may be at risk; securities class action filed same day re 737 production targets; reports of ~2,500 job cuts (yahoo "Boeing stock down on 777X engine setback"; gurufocus; asktraders; investing.com "Why is Boeing stock sliding today"). US-Vietnam trade deal including Boeing 777 purchase announced same day (ABC/AP) did not offset.
- Tesla: up ~4-5%; Musk said Dec 13 all AI4-hardware vehicles can become robotaxis; Cybercab public rides in Miami from Dec 10; FSD supervised subscription expansion into China reported; Stifel PT cut to $426 from $491, Buy (invezz "Why Tesla shares are up 5% on Monday"; investing.com movers).
- Texas Instruments -5.08% close (finviz quote); no article explaining Dec 14 move found.
- Apple: tickeron auto write-ups only (Citi PT raise to $400 failed to lift; technical support break); no major-outlet cause.
- Amazon: no Dec 14 article found.
- Intel: no specific Dec 14 cause beyond chip-sector selling.
- GE Vernova: Citi upgraded to Buy from Neutral (Andrew Kaplowitz), PT cut to $988 from $1000; "discounting materially slower growth than we expect"; shares down ~18% prior week (tikr / yahoo / seekingalpha / fool "Why Shares in GE Vernova Popped Today").
- Storage/memory: WDC rose 6.99% to $325.13 at 9:55 ET on a research note raising 2030 memory market forecast to $2T (el-fondo, single source); intraday SanDisk +7%, WDC and Micron >4%, Seagate >3% (tokenpost) - Micron later closed down (canonical close). Micron earnings Thu Dec 17 (after close per prior reporting).
- Oracle FQ2 FY27 (after close Dec 14): revenue $22.1B (+38%), cloud $14.3B (+80%), OCI +146%; RPO $638B vs $664B prior quarter (-4%) and StreetAccount consensus $691.83B; $42B new OCI contracts (Google, Meta); quarterly capex $30.8B vs ~$20.2B expected (Bloomberg data via Yahoo); FY27 capex guide $90-95B reaffirmed; FCF -$24.4B; debt ~$135B; CFO: no additional capital raising planned through FY2030 excluding refinancing; shares ~+4-6% after hours (cnbc.com/2026/12/14/oracle-orcl-q2-earnings-report-2027.html; gurufocus; meyka; stocktitan).
- Marvell: a Finimize snapshot describes a $115B all-stock Lumentum acquisition - NOT confirmed elsewhere; not used.

[Collected news file data/news/2026-12-14.json - not re-searched]
- CNBC 12/14: Texas audit (ERCOT/PUC) - data center interconnection requests imply 184GW peak by 2032 vs 91GW summer record; 67% of facilities lack compute customers; >half changed/changing owners.
- TechCrunch 12/14: Perplexity raised at $35B valuation with Nvidia participation.
- ABC/AP 12/14: US-Vietnam trade deal (Boeing 777s, near-total tariff removal on US goods).
- CNBC 12/14: Stellantis idles 9 North American plants 1-8 weeks; US shares -8.1% to $3.07 record low.
- CNBC 12/12-14: CNBC survey - Trump inflation approval record low (73% disapprove).
- Al Jazeera 12/14: OPEC Al Ghais rejects IEA 2027 surplus (IEA 12/12 report: 2.5 mb/d surplus, cut from 3.8).


## 2026-12-15 당시 검색 요약 research/us/evidence/f7c51cae36b2982a28669cdf67dd7361443989aaae82fac1192e7bc5f641f8ff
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


전일 전망의 조건은 data/macro.json의 policy_path.falsifier, 이력은 data/history/macro.jsonl, 산업생산의 세부 항목은 data/releases/industrial-production.txt, 소매판매는 data/releases/retail-sales.txt에 있다.
