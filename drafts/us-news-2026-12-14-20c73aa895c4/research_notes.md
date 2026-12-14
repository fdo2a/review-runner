# research_notes — US 모닝브리프, 보고서 거래일 2026-12-14(월, 미국 세션)

- 시세 정본: `market_data.json`(collect run 49401747254-1, report_date 2026-12-14, complete=true, missing=[]), `intraday.json`, `macro_lens.json`, `movers.json`. 이 노트는 웹 리서치만 더한다. 재수집하지 않았다.
- 데이터 기준일: 주식·섹터 2026-12-14 종가(Yahoo), 국채 2026-12-14 16:00 ET 컷(naver, stamp 15:59, 전일 12/11·1주 전 12/07 같은 규칙), FX·원자재 16:00 ET 컷. FRED 실질금리·BEI·스프레드(yield_drivers)는 12/11 기준(T-1).
- 수익률 커브 차트: Actions가 만든 `yield_curve.png`가 이미 있다(재생성하지 않음).
- **웹 원문 접근 한계**: WebFetch가 이번 세션에서 외부 호스트 해석에 실패했다(vistapglobal.com, swissinfo.ch, news.quantosei.com 모두 ENOTFOUND). 아래 웹 근거는 전부 **검색 결과 요약**이며 기사 원문은 열지 못했다. 수치가 정본과 다르면 정본 파일 값을 쓴다.

---

## ① 시황 동인(장중 스윙 포함)

**결론**: 장 초반 상승이 오전 중 무너지고 저점에서 끝났다. S&P 500 -1.15%(6,984.58), 나스닥 -1.18%, 다우 -1.01%, 러셀 2000 -0.97%. 성장(IVW -1.41%)이 가치(IVE -0.85%)보다 약했다. 섹터는 커뮤니케이션(-1.92%)·기술(-1.85%)·소재(-1.52%)·금융(-1.20%)이 약했고, 유틸리티(+0.81%)와 경기소비재(+0.14%, 테슬라)만 올랐다.

- **장중 궤적(intraday.json, 30분봉)**: 세 지수 모두 고점이 09:30 봉, 저점이 15:30 봉. S&P 500 시가 대비 고점 +0.64%, 저점 -1.38%. 나스닥 시가 대비 고점 +1.20%, 저점 -1.36%. 엔비디아 시가 대비 +1.91% → -2.90%. 종가 위치는 세 지수 모두 「저점권 마감」(session.tape). 선물은 아시아 시간대에 「상승 출발」(갭 S&P +0.22%). 세 지수가 마지막 봉 저점에서 끝나, 장 막판 반등이 없었다.
- **반전 촉매(보도)**: 나스닥이 장 초반 최대 약 +1.4~1.5%였다가 반전했다는 보도(CNBC 라이브 "Dow drops nearly 500 points as tech and bank stocks flounder", coindesk 라이브, stocktitan 라이브). 반전 이유로는 ⓐ 은행주 약세 — AP는 금리 인상이 경기를 늦출 수 있다는 우려가 은행을 눌렀다고 보도했다(JPMorgan 약 -3%, BofA·웰스파고 각 약 -2%, cp24/AP "US stocks sink after early gains evaporate") ⓑ AI 인프라 자금조달 우려(엔비디아 10-Q, 아래 ③④) ⓒ 브로드컴의 장 초반 상승이 사라진 점이 꼽혔다(yahoo 라이브 "Nvidia, tech stocks lead sharp reversal lower"). 한 보도는 반전이 정오 전에 시작됐고 **뚜렷한 단일 촉매는 없었다**고 썼다(globaleye24 요약). → 반전의 단일 원인은 확인되지 않았다. 30분봉으로도 09:30 봉 이후 계속 내려가는 모양이라, 특정 시각의 뉴스 충격보다는 하루 내내 매도가 이어진 쪽에 가깝다.
- **은행주**: 금융 섹터 -1.20%. 은행주 약세 배경으로 AI 관련 사이버 위협에 대한 금융당국·은행 공동 대응 보도, 제프리스의 대형 은행 이익 추정 하향, 12/9 인상 뒤 2027년 추가 인상 전망이 거론됐다(검색 요약). KRE가 12/11까지 사상 최장 10거래일 연속 하락이라는 서술은 단일 출처다. 「대형 은행 11거래일 연속 하락」은 **확인하지 못했다**(쓰지 않는다). fund_board 은행 테마 3개월 상대수익률 -8.09%p(24개 중 23위).
- **장 마감 뒤 오라클 FQ2 FY27**(CNBC 2026-12-14 21:50Z, gurufocus·meyka·stocktitan 요약): 매출 221억 달러(+38%), 클라우드 143억 달러(+80%, 추정 133억), OCI +146%. RPO 6,380억 달러는 전 분기 6,640억에서 약 4% 줄었고 StreetAccount 컨센서스 6,918억 달러를 밑돌았다. 신규 OCI 계약 420억 달러(구글·메타 등). 분기 설비투자 308억 달러(블룸버그 집계 예상 약 202억), FY27 설비투자 가이던스 900~950억 달러 유지, 분기 잉여현금흐름 -244억 달러, 부채 약 1,350억 달러, CFO는 차환 외에 2030 회계연도까지 추가 자본 조달 계획이 없다고 말했다. 주가는 시간외 약 +4~6%(출처마다 다름) — 정규장 종가에는 반영되지 않았다.
- 주간 맥락: 직전 주 다우·S&P 500이 3% 넘게, 나스닥이 약 2.5% 내렸다는 보도(fa-mag). 시장 국면(fund_board): 「단기 약세」 20세션째(2026-11-16부터, 가격 기준).
- 해외: 닛케이 +1.94%, 항셍 +0.47%, DAX +0.17%, FTSE100 -0.31%.

## ② 채권·금리 맥락

**결론**: 국채는 주식 매도 속에 전 구간이 4~5bp 내렸다. 2년물 4.719%(-4.2bp), 5년물 4.689%(-5.3bp), 10년물 4.849%(-4.4bp), 30년물 5.233%(-4.5bp), 2s10s 13.0bp(전일 13.2bp), 5s30s 54.4bp. 1주 전(12/7) 대비 2년 -7.7bp, 5년 -14.3bp, 10년 -15.1bp, 30년 -13.1bp. 곡선은 거의 평행으로 내렸다.

- CNBC("Treasury yields slide as equities fall again to start the week", 2026-12-14): 주식 재매도 속 안전자산 수요로 금리가 내렸다고 보도. 보도 시점의 10년물 4.853%, 2년물 4.734%(정본 16:00 ET 컷과 시각이 다르다 — 정본 수치를 쓴다).
- **연방기금 선물(macro_lens, 12/14 관측, 일 단위)**: 1월 27일 회의 뒤 내재 금리 4.35%(목표 범위 중간 4.125% 대비 +22.5bp, 1주 +3.5bp), 3월 17일 회의 뒤 4.516%(+39.1bp), 3개월 뒤 월물 4.425%(+30.0bp), 6개월 뒤 월물 4.635%(+51.0bp, 1주 변화 0.0). 12/11 값(1월 4.34%, 6개월 4.64%)과 비교하면 1월은 +1bp, 6개월은 -0.5bp. **2년물이 4.2bp 내렸는데 1월 회의 가격은 오히려 조금 올랐다** — 2년물 하락이 정책 경로 완화가 아니라 안전자산 수요·기간 프리미엄 쪽에서 나왔다는 설명과 맞는다(시각이 다른 일 단위 관측이라 확정은 아니다).
- 연준 배경: 12/9 FOMC가 25bp 인상해 목표 범위 4.00~4.25%(복수 보도, 파일 fed/fomc-statement-20261209.txt 원문 있음). 오늘 신규 tier-1 연준 이벤트 없음(fed/events.json 의 두 건 모두 fresh=false) → ⑨절 생략.
- **리사 쿡 이사 해임 청문회**: 백악관이 12/14 비공개 청문회를 열었고 쿡은 불참했다는 보도(Yahoo/NPR/Semafor 요약). 해싯 위원장 서한은 법무부의 형사 수사가 없다고 밝혔다(CNBC 2026-12-14, news 파일에도 있음). 청문회 결과나 국채 반응을 다룬 보도는 **찾지 못했다**. 장기물이 단기물보다 더 오르는 등 독립성 프리미엄을 시사하는 곡선 변화는 정본에 없다(30년 -4.5bp ≈ 2년 -4.2bp).
- 입찰: 12/14 13주·26주 단기물만(13주 4.387%, 응찰률 2.72 / 26주 4.600%, 2.76). 쿠폰 입찰 없음. 12/15 6주물 900억 달러 예정(calendar.json).
- FRED 보조(12/11 기준, yield_drivers): 10년 실질 2.79%, 10년 BEI 2.09%, HY 스프레드 3.80%(5일 +25bp), IG 0.99%(5일 +5bp). 오늘 충격을 설명하는 값이 아니다(T-1).
- 달러지수 +0.38%(105.91), 금 -1.60%(3,683.2), WTI +0.52%(77.41), 브렌트 +0.07%, 천연가스 -2.35%. USD/JPY 161.76(+0.23%).

## ③ 메모리/DRAM 뉴스 (둘째 글 「뉴스·산업 브리프」 재료)

- 정본: 마이크론 -2.26%(739.65), 웨스턴디지털 +3.77%, 시게이트 +3.17%, 삼성전자 -0.23%, SK하이닉스 +2.23%(한국 12/14 종가).
- 저장장치 강세: 웨스턴디지털이 09:55 ET 무렵 +6.99%(325.13달러)까지 올랐고, 2030년 메모리 시장 전망을 2조 달러로 올린 리서치 노트가 재료로 거론됐다(el-fondo, **단일 출처**, 발행사 미확인). 장중 샌디스크 최대 +7%, 웨스턴디지털·마이크론 +4% 넘게, 시게이트 +3% 넘게(tokenpost 요약). 마이크론은 장중 상승을 모두 반납하고 -2.26%로 끝났다 — 반전의 이유는 확인하지 못했다(시장 전반 반전과 같은 시간대라는 것만 확인).
- 마이크론 실적: 12/17(목) 발표 예정(보도). 장 마감 뒤인지는 직전 글·연구 기록의 「12월 17일 장 마감 뒤」를 따른다.

## ④ AI 인프라 뉴스 (둘째 글 재료)

- 정본: 마벨 -0.91%, 코히런트 -1.45%, 루멘텀 +0.05%, GE 버노바 +2.72%, 버티브 -0.99%, 엔비디아 -3.07%.
- **엔비디아 10-Q**: 장 시작 직전 늦게 낸 분기보고서에서 AI 클라우드 관련 약정·보증·상업 계약이 금융·거래상대방·실행 위험을 만든다고 밝혔고, AI 클라우드가 약정 용량을 제3자에게 못 팔면 그 용량을 사들이기로 했다고 적었다(sec.gov 10-Q 검색 요약, tokenpost·cryptobriefing 요약 — 「회사가 이 위험을 처음 공식 인정」이라는 표현은 보도 표현). 고객 보증 총액 최대 1,180억 달러라는 수치는 **단일 출처**(beinsure/gazewire)라 쓰지 않는 편이 안전하다.
- **증권사 목표가 하향(12/14)**: 에버코어 ISI 184→151달러(In Line 유지) — 네오클라우드 자금조달 곤란을 근거로 람다의 352MW 비컨포인트 2단계 계약 해지 위험, 엔스케일 1.37GW 모나크(웨스트버지니아) 미완결 자금조달을 지목, 2028년 네오클라우드 매출 기여 추정을 1,770억→640억 달러로 낮췄다(investing.com·gurufocus·yahoo 요약). BofA 280→180달러(매수 유지) — 이유는 단일 2차 출처(경영·재무 보고 관련 점검)라 원인으로 쓰지 않는다.
- **GE 버노바 +2.72%**: 씨티(앤드루 캐플로위츠)가 중립→매수 상향, 목표가 1,000→988달러, 「주가가 우리 예상보다 훨씬 느린 성장을 반영하고 있다」(tikr·yahoo·seekingalpha·fool 요약). 직전 주 약 -18%였다는 보도.
- 텍사스 감사(CNBC 2026-12-14, news 파일): ERCOT·주 공익사업위원회 의뢰 감사에서 데이터센터 연결 신청 시설의 2032년 최대 전력 수요 184GW(지난여름 최고치 91GW의 두 배), 시설의 67%가 컴퓨팅 고객과 미계약, 절반 이상 소유주 변경(예정). 투자 계획 약 4조 달러.
- 퍼플렉시티 350억 달러 가치 투자 유치, 엔비디아 참여(TechCrunch, news 파일).
- 마벨이 루멘텀을 1,150억 달러 주식 교환으로 인수한다는 서술(Finimize 스냅샷)은 다른 출처로 **확인되지 않아** 쓰지 않는다.

## 움직인 종목의 이유 (movers.json 묶음별)

| id | 묶음(정본 등락) | 원인 | 출처 |
|---|---|---|---|
| g1 | 반도체 하락 — 엔비디아 -3.07%, 인텔 -5.11%, 텍사스인스트루먼트 -5.08% | 엔비디아: 10-Q의 AI 클라우드 용량 매입·보증 위험 공시와 에버코어(184→151달러)·BofA(280→180달러) 목표가 하향. 인텔·TI: 종목별 재료 **확인된 재료 없음** — 반도체 전반 약세 속 하락이라는 보도만 있음(TI는 finviz 종가만 확인) | investing.com·gurufocus·stocktwits·tokenpost 요약; finviz |
| g2 | 애플 -1.77% | 확인된 재료 없음(자동 생성 사이트의 기술적 지지선 이탈·씨티 목표가 400달러 상향에도 하락 서술뿐) | tickeron 요약 |
| g3 | 테슬라 +3.84% | 머스크가 12/13 AI4 하드웨어 차량 전부 로보택시 전환 가능하다고 언급, 마이애미 사이버캡 공개 운행(12/10~), 중국 FSD 구독 확대 보도. 스티펠 목표가 491→426달러(매수 유지) | invezz "Why Tesla shares are up 5% on Monday", investing.com 요약 |
| g4 | 아마존 +0.35% | 확인된 재료 없음 | — |
| g5 | 보잉 -5.44% | GE 에어로스페이스가 777X용 GE9X 엔진 씰 내구성 개선안이 검증 시험에서 실패해 다른 설계를 추진한다고 밝혀 777X 첫 인도 지연 우려. 같은 날 737 생산 목표 관련 증권 집단소송 제기, 약 2,500명 감원 보도. 같은 날 미·베트남 무역협정(보잉 777 20여 대 구매 포함, ABC/AP)은 낙폭을 막지 못했다 | yahoo "Boeing stock down on 777X engine setback", gurufocus, asktraders, investing.com 요약 |

## ⑤ 당일 경제지표 발표

`macro_lens.json` 의 `scheduled_releases` 가 비었고 `macro_metrics.json` 의 `headline_releases` 도 비었다 — 12/14 미국 발표 없음. 이 절 생략.

다가오는 일정(calendar.json, ET): 12/15 08:30 PPI(11월), 12/15 11:30 6주물 입찰 / 12/16 08:30 소매판매, 09:15 산업생산, 09:45 S&P Global PMI 속보 / 12/17 08:30 실업수당·주택착공·필라델피아 연은 / 12/18 10:00 미시간대, 쿼드러플 위칭.
컨센서스(미리보기 사이트 요약, 설문 원문 아님 — fxbrokertrust·e8markets·newsbeep): PPI 전월비 -0.2%(전월 +0.3%), 근원 +0.2%(+0.3%); 소매판매 0.0%(+0.2%).

## ⑥ 시장 해석·FedWatch

- CME FedWatch 1월 25bp 추가 인상 확률: 「80% 넘음」(CNBC 12/14 금리 기사), 「85%(07:00 GMT), 1주 전 69%」(investing.com 분석 — 관측일이 12/14인지 확인 못 함). CME 원자료 아님. 같은 날짜·시각의 비교 쌍이 없어 변화폭은 쓰지 않는다. 정본 정책 경로 수치는 macro_lens 연방기금 선물(②절).
- 정치·물가: CNBC 설문(12/4~8, 유권자 1,000명)에서 트럼프의 물가 대응 반대 73%·찬성 24%로 역대 최저(news 파일). 시장 가격과의 연결은 확인되지 않았다.
- 원유: OPEC 사무총장이 IEA의 2027년 공급 과잉 전망(12/12 보고서, 하루 250만 배럴, 이전 380만 배럴에서 하향)을 반박(Al Jazeera, news 파일). 이날 WTI +0.52%로 움직임은 「미미」 구간.

## ⑦ 미확정 항목

- 반전의 단일 촉매: 확인 못 함(보도도 「단일 촉매 없음」).
- 「대형 은행 11거래일 연속 하락」: 확인 못 함 — 쓰지 않는다.
- 인텔·텍사스인스트루먼트·애플·아마존의 종목별 원인: 확인된 재료 없음.
- 엔비디아 보증 총액 1,180억 달러: 단일 출처.
- BofA 목표가 하향 이유: 단일 2차 출처.
- 웨스턴디지털 「2030년 메모리 2조 달러」 노트의 발행사: 미확인(단일 출처).
- 마이크론이 장중 상승분을 반납한 이유: 미확인.
- FedWatch 확률: 관측 시각 불일치로 비교 불가.
- 리사 쿡 청문회 결과·시장 반응: 보도 없음.
- 마벨-루멘텀 인수 서술: 미확인, 사용하지 않음.
- 모든 웹 근거는 검색 요약이며 원문을 열지 못했다(WebFetch 호스트 해석 실패).

## ⑧ 신규 발표 해부 — 해당 없음(`headline_releases` 비어 있음, 0건)
## ⑨ 연준 이벤트 반응 — 해당 없음(fresh tier-1 이벤트 없음)
## ⑩ 민간 설문 발표 — 해당 없음(`scheduled_releases` 비어 있음, 12/14 ISM·S&P Global·컨퍼런스보드·ADP·뉴욕 연은 발표 없음)

---

## 운용 판단 브리핑

**cycle id: `us-2026-12-14-daily-cycle`** — 가설 3건: 새로 세운 `us-2026-12-14-nvidia-guarantor-financing-risk`, 중간 점검한 `us-2026-12-11-ai-buildout-vs-chips-split`(review `us-2026-12-14-review-ai-buildout-interim`), `us-2026-12-10-ppi-retail-vs-front-loaded-path`(review `us-2026-12-14-review-ppi-retail-interim`). 미해결 사유로 남긴 건 없음(열린 두 건 모두 오늘 review 있음). 오늘 결론 난 건 없음.
연구 기록 입력·근거: `.research-drafts/us/2026-12-14/`(h1.json, r1.json, r2.json, cycle.json, calc.py, calc_out.txt, web_search.txt, 정본 사본). 원장: `research/us/ledger.jsonl` + `research/us/evidence/`.

### 오늘의 넓은 그림과 자료 공백
장 초반 상승이 오전에 무너져 세 지수가 저점에서 끝났다. 기술·커뮤니케이션·은행이 약했고, 국채는 전 구간 4~5bp 내렸지만 연방기금 선물의 1월 인상 가격은 조금 올랐다. 장 마감 뒤 오라클 실적이 나왔다. 공백: 웹 원문 미열람, 반전 촉매 미확인, FedWatch 시각 불일치, 옵션·OIS 등 시장 내재 기대 자료 없음.

### 질문 1 — AI 자금조달 위험의 무게가 엔비디아로 옮겨 가는가 (새 가설 `us-2026-12-14-nvidia-guarantor-financing-risk`)
- **관측**: 엔비디아 -3.07%(정본) vs S&P 500 -1.15% → 차이 -1.91%p. 12/7 종가 이후 엔비디아 -5.54%, S&P 500 -3.30%, 공급망 8종(MU·WDC·STX·MRVL·COHR·LITE·GEV·VRT) 같은 비중 +2.72%. 오늘 8종 +0.51%. 저장장치(WDC +3.77%, STX +3.17%)와 GE 버노바(+2.72%)는 올랐다.
- **기대(날짜 있는 근거)**: 시장 내재 지표 없음 → 기대 격차는 모른다. 서술: 12/14 에버코어·BofA 목표가 하향(네오클라우드 자금조달 위험) vs 같은 날 저녁 오라클 클라우드 +80%·시간외 상승(AI 수요 견조).
- **해석**: 10-Q가 확인한 용량 매입·보증 약정은 네오클라우드 자금조달 실패를 엔비디아 재무제표로 되돌린다. 그래서 가격 부담이 공급망 여러 층보다 엔비디아에 집중된다고 본다.
- **대안**: 금리 인상 우려 속 고베타 기술주 매도와 두 증권사 목표가 하향이 겹친 하루짜리 흐름이다. 보증 구조는 12/9 엔스케일 보도 이후 이미 알려졌다.
- **구별 증거·시험**: 12/14 종가 → 12/18 종가 (NVDA − S&P 500) ≤ -4.78%p면 지지, ≥ +4.78%p면 약화, 사이는 보류. 메커니즘 지지에는 같은 기간 8종 같은 비중 수익률 > 엔비디아도 필요하다. S&P 500 누적 |변화| ≥ 5%면 메커니즘 판정 불가. 기준폭 = 9/21~12/14에 끝나는 60개 4세션 창 차이 절댓값 평균 4.776%p(중앙값 3.684%p).
- **촉매·기간**: 12/15 오라클 정규장 반응, 12/17 장 마감 뒤 마이크론 실적, 12/18 분기 만기. 엔스케일 자금조달 마감이나 엔비디아 보증 합의 소식.
- **투자 관련성**: 반도체·AI 하드웨어 테마(fund_board 3개월 상대수익률 -15.78%p, 24위)는 테마 안에서도 엔비디아와 공급망의 가격 근거가 갈리고 있다. 「엔비디아 대비 공급망」 상대 가치 아이디어로 만들기에는 바스켓 구성·차입 비용·옵션 자료가 없어 관찰에 그친다(execution_status: watch). 독자의 보유 내역은 모른다.
- **이전 판단과의 관계**: 12/11 판단(자금조달 제약은 건설·전력 고리에 남는다)과 경쟁한다. 오늘은 전력 설비가 아니라 엔비디아에 부담이 실렸다. 다만 GE 버노바 상승은 씨티 상향이라는 종목 고유 재료라, 12/11 판단을 약화시키는 근거로 쓰지 않는다(아래 학습·복기).

### 질문 2 — 2년물 하락은 정책 경로인가 안전자산 수요인가 (기존 `us-2026-12-10-ppi-retail-vs-front-loaded-path`, 중간 점검)
- **관측**: 2년물 4.719%(-4.2bp), 12/10 컷 대비 -5.0bp. 1월 회의 뒤 내재 금리 4.35%(12/10 4.32%, 12/11 4.34%), 6개월 4.635%.
- **기대**: 연방기금 선물(12/14 관측) — 1월 +22.5bp, 6개월 +51.0bp(목표 중간 대비). FedWatch 1월 인상 80% 넘음(CNBC, 시각 미상). PPI·소매판매 컨센서스는 미리보기 사이트 요약(②·⑤).
- **해석**: 방향은 견해 쪽(2년물 하락)으로 기울었지만, 같은 날 선물 경로가 오른 것은 하락이 정책 경로가 아니라 주식 매도 속 안전자산 수요였다는 대안 쪽 근거다. 가설에 미리 적은 「2년물이 내려도 1월 회의 가격이 4.27% 초과면 메커니즘 판정 불가」 패턴이 하루치 나타났다.
- **촉매**: 12/15 08:30 ET PPI, 12/16 08:30 ET 소매판매. 결론은 12/16 16:00 ET.
- **투자 관련성**: 2년물·단기 금리 경로. 실행 아이디어는 내지 않는다.

### 이전 판단 변화 요약
- `us-2026-12-11-ai-buildout-vs-chips-split`: 첫날 차이 +1.64%p(견해 반대쪽), 판정 범위 안, 결론 보류. 전력 쪽 상승은 GE 버노바 씨티 상향이 대부분이다.
- `us-2026-12-10-ppi-retail-vs-front-loaded-path`: 방향은 지지 문턱까지 4.5bp, 메커니즘은 반대쪽으로 약한 근거, 결론 보류.

---

## 학습·복기

### 1. 직전 질문 (bootstrap 아님)
- 직전 글: `posts/2026-12-11.html`(2026-12-11), `data-research-cycle="us-2026-12-11-daily-cycle"`. 요약 파일 `/home/user/ws/prev_post.html` 로 읽었다.
- 시험 조건·출발 값·기한은 연구 원장(`research/us`)의 해당 기록에서 옮겼다:
  - **`us-2026-12-11-ai-buildout-vs-chips-split`**(prospective, insight, watch): 12/11 종가 → 12/18 종가 전력 2종(GE 버노바·버티브) 같은 비중 − 광학·네트워킹 3종(마벨·코히런트·루멘텀) 같은 비중 ≤ -6.55%p 지지 / ≥ +6.55%p 약화 / 사이 보류. S&P 500 누적 |변화| ≥ 5%면 메커니즘 판정 불가. 출발 차이(12/11 하루) -4.461%p, 12/7 이후 -8.088%p. test_start 2026-12-14T14:30Z, deadline 2026-12-18T21:00Z.
    - **오늘(12/14) 점검**: 전력 +0.865%(GE 버노바 +2.723%, 버티브 -0.993%), 광학 -0.770%(마벨 -0.907%, 코히런트 -1.450%, 루멘텀 +0.047%), 차이 **+1.635%p**. 지지까지 -8.19%p 더 필요, 약화까지 4.92%p. S&P 500 12/11 이후 -1.155%. → 방향·메커니즘 모두 판정 불가, 열린 상태 유지. 전력 쪽 상승은 씨티 상향(종목 고유)이며 건설 자금 재료는 나오지 않았다.
  - **`us-2026-12-10-ppi-retail-vs-front-loaded-path`**(prospective, insight, watch): 12/16 16:00 ET 2년물 컷 ≤ 4.674%(12/10 4.769% 대비 -9.5bp) 지지, ≥ 4.864% 약화. 메커니즘 지지에는 1월 회의 뒤 내재 금리 ≤ 4.27% 필요. S&P 500 12/10 종가 대비 ±5% 이상이면 메커니즘 판정 불가. deadline 2026-12-16T21:00Z.
    - **오늘(12/14) 점검**: 2년물 4.719%(12/10 대비 -5.0bp), 지지까지 4.5bp, 약화까지 14.5bp. 1월 회의 뒤 4.35%(12/10 대비 +3bp, 기준 4.27%에서 멀어짐). S&P 500 12/10 이후 -0.880%. → 판정 불가, 열린 상태 유지. 방향은 견해 쪽이지만 메커니즘 조건은 반대쪽.
  - 12/7 가설 `us-2026-12-07-ai-supplier-capex-reset-vs-clustered-catalysts`는 12/11에 종결(약화)됐다. 재론하지 않는다.

### 2. 오늘의 질문
엔비디아 10-Q·목표가 하향 날 엔비디아만 시장보다 더 내리고 공급망 8종은 오른 「위험의 무게중심 이동」(새 가설 `us-2026-12-14-nvidia-guarantor-financing-risk`, 위 운용 판단 브리핑 질문 1). 대안: 고베타 기술주 매도 + 목표가 하향 일회성. 구별 증거: 4세션 엔비디아−S&P 500 차이와 8종 대비 상대 성과.

### 3. 계산 (재현 가능)
- 입력: `market_data.json`(12/14 종가·16:00 ET 국채 컷), `macro_lens.json` rows `ff_*`(12/14 관측), `data/history/market.jsonl`(일간 종가 2026-07-13~2026-12-14, 정본과 12/14 값 대조 일치: NVDA 123.62, S&P 500 6,984.58, GEV 703.58).
- 명령: `cd site && python3 .research-drafts/us/2026-12-14/calc.py` → `.research-drafts/us/2026-12-14/calc_out.txt`.
- 결과:
  - 전력 2종 − 광학 3종(12/11→12/14 종가, 같은 비중 단순수익률): 0.865 − (−0.770) = **+1.635%p**.
  - 2년물: 4.719 − 4.769 = **−5.0bp**(12/10 컷 대비, 두 값 모두 16:00 ET 컷). 지지 문턱까지 (4.719 − 4.674) × 100 = 4.5bp.
  - 1월 회의 뒤 내재 금리: 4.35 − 4.32 = **+3.0bp**(12/10 대비, 일 단위 관측).
  - 2s10s = (4.849 − 4.719) × 100 = **13.0bp**(정본 `spread_2s10s_bp`, 같은 날 같은 기준).
  - 엔비디아 − S&P 500(12/11→12/14): −3.066 − (−1.155) = **−1.911%p**. 12/7→12/14: −5.540 − (−3.295) = −2.245%p. 8종 같은 비중 12/14 1일 +0.513%, 12/7 이후 +2.716%.
  - 기준폭: 4세션 (NVDA − S&P 500) 차이 절댓값 평균 **4.776%p**(9/21~12/14에 끝나는 60개 겹치는 창, 중앙값 3.684%p). S&P 500 4세션 절댓값 평균 1.693%.
- 한계: 기준폭은 엔비디아와 지수의 변동성 차이(베타)를 보정하지 않은 원가격 차이다. 일간 종가 비교라 장중 반응은 재지 않는다.

### 4. 다음 시험
- 12/16 16:00 ET: 2년물 컷과 1월 회의 뒤 내재 금리(12/10 가설 결론). 12/15 08:30 ET PPI, 12/16 08:30 ET 소매판매(calendar.json, BLS·Census 일정).
- 12/18 16:00 ET 종가: 전력 2종 − 광학 3종(12/11 가설), 엔비디아 − S&P 500 및 8종 대비(12/14 가설). 12/17 장 마감 뒤 마이크론 실적과 12/18 분기 만기는 보정 없이 기록한다.
- 출처 URL·관측 시각: `.research-drafts/us/2026-12-14/web_search.txt`(관측 2026-12-14 21:40~22:05 UTC).

## 출처(검색 요약, 원문 미열람)
- [Wall Street falls with chip stocks; AI concerns linger (Yahoo/Reuters)](https://finance.yahoo.com/markets/stocks/articles/us-stock-futures-muted-ai-111120884.html)
- [CNBC — Dow drops nearly 500 points as tech and bank stocks flounder](https://cnbc.com/2026/12/13/stock-market-today-live-updates.html)
- [CNBC — Treasury yields slide as equities fall again to start the week](https://www.cnbc.com/2026/12/14/treasury-yields-bonds-fed.html)
- [cp24/AP — US stocks sink after early gains evaporate](https://cp24.com/news/money/2026/12/14/us-stocks-remain-relatively-steady-following-last-weeks-sell-off)
- [Yahoo live — Nvidia, tech stocks lead sharp reversal lower](https://finance.yahoo.com/news/live/stock-market-today-dow-sp-500-nasdaq-wipe-out-gains-in-sharp-reversal-lower-as-nvidia-slides-143553691.html)
- [globaleye24 — Wall Street reverses lower from morning highs](https://globaleye24.com/news/wall-street-reverses-lower-from-morning-highs-as-ai-selloff-worries-mount-5397)
- [CNBC — Oracle Q2 earnings report](https://www.cnbc.com/2026/12/14/oracle-orcl-q2-earnings-report-2027.html), [gurufocus](https://www.gurufocus.com/news/9255553/oracle-q2-fy2027-earnings-revenue-of-22089-million-beats-estimates-gaap-eps-of-158-tops-153-forecast), [meyka](https://meyka.com/blog/oracle-earnings-q2-fiscal-2027/)
- [investing.com — Evercore cuts Nvidia price target](https://www.investing.com/news/stock-market-news/evercore-cuts-nvidia-price-target-on-rising-neocloud-financing-risks-5084321), [stocktwits — Evercore, BofA cut](https://stocktwits.com/news-articles/markets/equity/nvda-stock-price-targets-cut-by-evercore-bof-a-amid-neocloud-funding-concerns-rising-scrutiny/cN5vv6nR96I), [tokenpost](https://www.tokenpost.com/news/investing/74840)
- [Yahoo — GE Vernova rises on Citi upgrade](https://finance.yahoo.com/markets/stocks/articles/ge-vernova-rises-4-citi-155448903.html), [fool](https://www.fool.com/investing/2026/12/14/why-shares-in-ge-vernova-popped-today-hint-the-ai-infrastructure-market-is-far-from-in-decline/)
- [Yahoo — Boeing stock down on 777X engine setback](https://finance.yahoo.com/markets/stocks/article/boeing-stock-down-on-777x-engine-setback-as-first-deliveries-may-be-at-risk-171214296.html), [asktraders](https://www.asktraders.com/analysis/boeing-shares-fall-4-6-after-ge-engine-fix-for-777x-fails/)
- [invezz — Why Tesla shares are up 5% on Monday](https://invezz.com/news/2026/12/14/why-tesla-shares-are-up-5-on-monday/)
- [el-fondo — Western Digital jumps on AI outlook](https://www.el-fondo.com/en/news/western-digital-shares-jump-699-to-32513-on-ai-outlook), [tokenpost — Sandisk, Seagate, WDC, Micron gain](https://www.tokenpost.com/news/investing/74595)
- [fxbrokertrust — Market preview Dec 14-18](https://www.fxbrokertrust.com/insights/market-preview-dec-1418-us-retail-sales-and-three-central-bank-decisions), [e8markets](https://blog.e8markets.com/article/two-us-data-releases-that-could-move-markets-this-week)
- [investing.com — The Fed Is Doing the Dollar's Heavy Lifting](https://www.investing.com/analysis/the-fed-is-doing-the-dollars-heavy-lifting-200693533)
- [NPR — White House hearing on Lisa Cook](https://www.npr.org/2026/12/14/nx-s1-6073526/white-house-to-hold-hearing-on-charges-against-lisa-cook), [Semafor](https://www.semafor.com/article/12/14/2026/white-house-proceeds-with-fed-hearing)
- [fa-mag — Stocks hit by AI funding fears on Fed-hike wagers](https://www.fa-mag.com/news/stocks-hit-by-ai-funding-fears-on-fed-hike-wagers-89547.html)
- [finviz — TXN](https://finviz.com/stock?t=TXN)
