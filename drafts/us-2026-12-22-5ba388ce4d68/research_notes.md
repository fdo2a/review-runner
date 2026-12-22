# research_notes — US 모닝브리프 2026-12-22(화) 정규 세션

- 데이터: 커밋된 Actions 수집(run 51179063943-1, report_date 2026-12-22, complete=true, missing 없음). 재수집하지 않았다.
- 주식·섹터·종목 기준일 2026-12-22(야후 일간 종가). 국채 2026-12-22 뉴욕 16:00 ET 컷(naver, 전일·1주 전 같은 규칙, 1주 전 = 2026-12-15). FX·원자재 2026-12-22 16:00 ET 컷. FRED 대조 금리 T-1(2026-12-21).
- `yield_curve.png` 있음(week_ago 전 만기 존재, 생략 없음).
- 웹 원문 열람 불가: WebFetch가 cnbc.com, conference-board.org, financefeeds.com, fedprimerate.com 모두 호스트 미해석으로 실패. 아래 웹 출처는 전부 **검색 결과 요약**이며 원문을 직접 읽지 않았다. 수집 잡의 `news/2026-12-22.json` `summary_ko`(원문을 읽고 만든 요약)를 1차 근거로 썼다.
- 12/21(월) 세션의 미국 데일리는 발행되지 않았다. 12/21 종가는 `data/history/market.jsonl` 행으로만 확인한다(S&P 500 7,349.16, 마이크론 800.00, 엔비디아 141.44, 코히런트 284.54).

---

## ① 시황 동인 (장중 스윙 포함)

**한 줄**: 의회의 대중 반도체 수출통제 패키지 최종 통과(12/21 월 하원 331-0)와 S&P의 엔비디아 등급 하향(12/22)이 반도체·AI 인프라주를 개장 갭으로 끌어내렸고, 장중 추가 하락은 없었다. 경기방어·에너지·커뮤니케이션은 올랐다. S&P 500은 5거래일 만에 처음 하락했다(4일 연속 상승 종료, AP).

- 지수(정본 `market_data.json`): 나스닥 24,745.98(-1.08%), S&P 500 7,318.07(-0.42%), 다우 49,781.23(-0.04%), 러셀2000 2,676.87(-0.70%). S&P 500 성장 ETF(IVW) -1.06%, 가치(IVE) +0.22%.
- 섹터: 기술(XLK) -2.28%, 산업재 -0.19%만 하락. 에너지 +1.49%, 커뮤니케이션 +0.87%, 필수소비재 +0.80%, 부동산 +0.68%, 유틸리티 +0.58%, 금융 +0.55%, 임의소비재 +0.46%, 헬스케어 +0.27%, 소재 +0.08%.
- 장중 궤적(`intraday.json`, 30분봉 ET): 나스닥 시가 24,741.2 → 고점 10:00(시가 대비 +0.21%) → 저점 12:30(시가 대비 -0.73%) → 종가 24,742.2(시가와 거의 같음). S&P 500도 12:30 저점(-0.50%) 뒤 15:30 고점으로 끝났다. 선물 기준 개장 갭은 나스닥 -1.10%, S&P 500 -0.48%, 러셀 -0.13%(`session.futures.gap`). **즉 하루 낙폭은 전부 개장 갭에서 나왔고 정규장 중에는 되돌렸다**. S&P 500 종가 위치는 일중 범위의 85%(고점권 마감), 나스닥 78%.
  - 정오 무렵 저점을 만든 개별 뉴스는 확인하지 못했다. 반도체지수는 오전 중반 약 -5.6%까지 밀렸다는 보도(mlq.ai)가 있다 — 반도체지수 종가는 수집 파일에 없다.
- 촉매 1 — 수출통제 패키지: 하원이 12/21(월) '수출통제 현대화법 2026'(Overwatch·원격접속보안·Chip Security·MATCH·BLADE 법안 묶음)을 규칙 정지 절차로 331-0 통과(101명 불참), 상원은 전날 주말 회의에서 만장일치. 대통령 서명 대기, 백악관은 "검토 중", 중국 상무부는 "악랄하다"며 보복 시사, ASML은 공급난 심화와 중국 국산화 가속을 경고(CNBC 12/21·12/22, The Hill, ABC 보도 — 검색 요약; 수집 요약 CNBC "Chip stocks fall after House passes bill…"). MATCH 법안은 일본·네덜란드 등 동맹국이 150일 안에 장비 통제를 미국에 맞추지 않으면 미국 통제를 적용하고, ASML의 중국 내 구형 장비 판매·유지보수도 제한한다(Fortune 12/22, CNBC 수집 요약).
  - 표결 시각: 월요일(12/21) 표결로 보도됐고 12/21 미국 정규장 종가에는 반영되지 않은 것으로 보인다(12/21 S&P 500 +0.66%, 엔비디아 +0.16%). 정확한 표결 시각(ET)은 확인하지 못했다 → ⑦.
  - 개장 전: 엔비디아 -4.7%, AMD -4.8%(stockanalysis.com), 램리서치 -6.8%(unusualwhales) 프리마켓 하락 보도.
- 촉매 2 — S&P 글로벌, 엔비디아 장기 신용등급 AA → AA-(12/22, 전망 부정적). 사유: 수출통제 위반 가능성과 연방·주 당국 조사, 경영진 감독·내부통제 결함. 사업·재무 기초는 견조하다고 평가, 추가 하향 가능성 언급. 11/25 '부정적 관찰대상' 지정(90일 창)의 후속 조치(CNBC "Nvidia credit rating cut by S&P…", investinglive, stockanalysis — 검색 요약; 수집 요약 CNBC). 조사에서 위반이 확인된 것은 아니며 엔비디아는 내부통제 약점이 재무 오기재로 이어지지 않았다고 밝혔다(investinglive 요약).
- 아시아(12/22, 미국 표결 뒤 열린 세션): 닛케이 -0.69%, 상해 -0.58%, 항셍 +0.07%. 서울 SK하이닉스 -5.21%, 삼성전자 -3.61%, 삼성전기 -5.70%(`memory`, `mlcc`). AP는 서울·도쿄가 AI 관련주 압박으로 내렸다고 전했다. 유럽 DAX +0.59%, FTSE +0.45%, 유로스톡스50 +0.21%.
- 유가: WTI 84.42달러(+3.32%), 브렌트 91.33달러(+3.03%), 16:00 ET 컷. 보도된 원인은 후티 반군의 사우디 에너지 시설 공격 주장과 이란의 호르무즈 인근 유조선 공격(aa.com.tr, investinglive, oilprice.com — 검색 요약, 일부 세부는 단일 출처). 브렌트 5거래일 연속 상승·3주 고점 보도(검색 요약의 약 93.26달러는 시각·월물이 다른 값이며 정본은 91.33달러). 2027년 공급 과잉 우려가 상쇄 요인이라는 분석도 함께 보도. WTI 장중(30분봉): 00:30 저점 81.27 → 08:30 고점 85.08 — 상승은 뉴욕 정규장 전에 대부분 나왔다.
- 금: 3,616.7달러(-0.50%). 장중 08:00 저점, 09:30 고점.
- 소비: 비자 집계 11/1~12/20 연말 소매 매출 전년 대비 +5%(작년 +2.5%), 실질 +1.7%, 마스터카드 +5.7%(PBS 12/22, 수집 요약). 같은 날 컨퍼런스보드 심리는 급락 — 심리와 지출이 엇갈린 날이다(⑩).
- 기타 수집 요약 중 시장 연결 가능 항목: 코스트코의 관세 환급금 가격 인하(Fox Business), 중국 10년물 사상 최저 1.5% 안팎(CNBC), 영국 11월 순차입 87억 파운드로 예상 하회(BBC), 이스라엘 새 총리-트럼프 첫 회담 12/22 17:00 ET(CNBC).

## ② 채권·금리 맥락

- 16:00 ET 컷(`market_data.yields`): 2년 4.850%(-1.2bp), 5년 4.856%(-0.9bp), 10년 5.016%(-0.4bp), 30년 5.413%(+0.9bp). 1주 전(12/15) 대비 2년 +16.9bp, 5년 +19.4bp, 10년 +18.5bp, 30년 +18.0bp. 2s10s 16.6bp(동일 원천·동일자), 5s30s 55.7bp.
- CNBC(수집 요약): 10년 5.011%로 5%대 유지, 30년 5.409%, 2년 4.848%. 투자자는 12/23 11월 PCE를 기다렸다. 10년물 종가 기준 5% 위 마감은 12/8 이후 처음이라는 보도(aktiencheck, 검색 요약) — 수치 기준이 달라 본문 인용 시 출처를 붙일 것.
- 정책 경로: CME FedWatch 1월 25bp 인상(4.25~4.50%) 확률 85%(CNBC 12/22, 수집 요약; 다른 보도 83~85%). 연방기금 선물(`macro_lens`): 1월 27일 회의 뒤 내재금리 4.35%(1주 +0.5bp, 1개월 +10.5bp), 3월 회의 뒤 4.538%, 6월물 4.695%(목표 범위 중간 대비 +57bp, 1주 +6.5bp). 정책금리 4.00~4.25%, 실효 4.14%(12/21).
- 국채 20년물 재발행 130억 달러(13:00 ET): 응찰률 2.80(최근 6회 평균 2.64), 딜러 6.3%(평균 12.7%), 간접 61.6%, 낙찰금리 5.440%. 테일은 WI 원천이 없어 미산출(`auctions.json`, "수요 강함" 분류). 12/23 5년 TIPS(240억)·2년 FRN(280억) 재발행.
- 소비자신뢰 급락(10:00 ET)에도 2년물 하락폭이 1.2bp에 그쳤다. 발표 직후 국채 반응은 장중 금리 데이터가 없어 확인하지 못한다(일간 16:00 컷만 있음).
- FRED T-1(12/21) 대조: 10년 기대인플레 2.15%(5일 +7bp), 10년 실질 2.87%(5일 +9bp), 하이일드 스프레드 3.57%(5일 -28bp). 이들은 12/21까지의 창을 설명하며 12/22 충격을 설명하지 않는다.
- 다음 주요 일정: 12/23(수) 08:30 ET 11월 개인소득·지출(PCE)과 3분기 GDP(3차), 12/24(목) 08:30 ET 신규 실업수당 청구(12/19주, financecalendar 단일 출처), 12/24 주식시장 13:00 ET 조기 폐장, 12/25 휴장.

## ③ 메모리/DRAM 뉴스 (뉴스·산업 브리프 재료)

- 종가: 마이크론 773.92달러(-3.26%), 웨스턴디지털 351.50(-4.08%), 시게이트 588.95(-3.72%), 샌디스크 86.34(-6.00%, movers), 삼성전자 178,900원(-3.61%), SK하이닉스 1,182,000원(-5.21%).
- 12/22 메모리 고유 뉴스는 찾지 못했다. Panews는 광모듈·반도체·메모리가 폭넓게 하락했다고 요약(검색 요약). 마이크론 하락은 수출통제 법안 당일 반도체 동반 하락과 겹친다.
- 배경(실적 후속 보도, 12/21 이전): 마이크론 1분기 매출 636.1억 달러(전년 대비 +366%), DRAM 가격 전분기 대비 +10%, DRAM이 2027~28년 2026년보다 빠듯할 것, 2027년 HBM 완판(benzinga 12/21, fourweekmba). 반대 서술: 트렌드포스는 이르면 2028년 1분기 계약가 하락, 옴디아는 2028년 DRAM 가격 -12% 가능성 제시(Yahoo, 검색 요약). 12/21 종가 800달러, 6/25 사상 최고 종가 1,213.56달러 대비 약 29% 낮다는 보도.

## ④ AI 인프라 뉴스 (뉴스·산업 브리프 재료)

- 종가: 마벨 161.53달러(-7.64%), 코히런트 248.63(-12.62%), 루멘텀 632.87(-8.12%), GE 버노바 799.20(-2.79%), 버티브 181.71(-6.85%), 엔비디아 134.93(-4.60%).
- 코히런트: 종가 기준 약 -12.9% 보도(장중 -12~-14%), 지난주 BofA(비벡 아리아) '매수' 상향·목표가 325달러 직후의 급락, 12월 강세 뒤 이틀째 차익 실현이라는 서술(Yahoo Finance, kalkine, gazewire — 검색 요약). 정본 등락률은 -12.62%.
- 루멘텀 약 -8%, 어플라이드 옵토일렉트로닉스 약 -8~-10%(benzinga, 24/7 Wall St. 12/22 — 검색 요약). Reuters 서술: 새 준수 요건이 매출 제한·마진 압박·중국의 대체재 개발을 부를 수 있다(검색 요약 재인용).
- 마벨: 12/22 고유 기사는 찾지 못했다. 마벨은 11월 루멘텀을 약 1,150억 달러 주식 교환으로 인수하기로 했다는 보도(11/16~17, 검색 요약) — 두 종목 주가가 인수 차익거래로 묶여 있을 수 있다(미확인 추론, 본문 단정 금지).
- GE 버노바: 화타이증권이 '추가 매수'에서 '매도'로 하향(목표가 498달러), 장중 -2.6%(marketbeat 12/22, 검색 요약). 버티브: 장중 -5.9%, 이튼 -2.3%, 콴타 -0.8%와 함께 AI 관련 전력주 순환매로 서술(kalkine, 단일 출처).
- 짐 크레이머가 시스코·아리스타를 AI 데이터센터와 보안 수요 겸용 종목으로 평가(CNBC 12/21, 수집 요약) — 시장 영향은 확인 안 됨.

## 움직인 종목의 이유 (`movers.json`, 등락률은 파일 값이 정본)

- **g1 반도체(하락: 엔비디아 -4.60%, 브로드컴 -2.71%, AMD -5.80%, 마벨 -7.64%, 모놀리식파워 -7.46%)**: 의회의 대중 반도체 수출통제 패키지 최종 통과(하원 12/21 331-0)와 S&P의 엔비디아 등급 AA- 하향. 엔비디아가 지수 하락의 최대 요인(AP). 출처: CNBC 12/22(수집 요약), AP via Toledo Blade, stockanalysis.com. 모놀리식파워·브로드컴의 종목 고유 재료는 확인하지 못했다.
- **g2 아마존(+1.19%)**: 확인된 재료 없음. 검색된 '메타-AWS 계약' 기사는 날짜를 확인할 수 없어 쓰지 않는다.
- **g3 메타(+1.32%)**: 확인된 재료 없음(위와 같은 이유).
- **g4 샌디스크(-6.00%)**: 종목 고유 재료는 확인된 것 없음. 같은 날 메모리·저장장치 전반 하락(Panews 검색 요약: 광모듈·반도체·메모리 폭넓게 하락)과 같은 방향.
- **g5 반도체 장비(램리서치 -5.78%, 어플라이드 -5.60%, KLA -5.88%)**: 수출통제 패키지의 MATCH 법안(동맹국 장비 통제 정렬, '적대국' 기업에 대한 장비 판매 금지). 램리서치 프리마켓 -6.8%, 장비주가 하락 주도(unusualwhales 12/22, seekingalpha, mlq.ai — 검색 요약; CNBC 수집 요약).

## ⑤ 당일 경제지표 발표

`scheduled_releases`: `adp`, `cb_confidence`. `macro_metrics.headline_releases` 비어 있음(FRED 신규 발표 없음). 세부는 ⑩.

| 지표 | 기준 | 실제 | 직전 | 컨센서스 | 발표 |
|---|---|---|---|---|---|
| 컨퍼런스보드 소비자신뢰지수 | 2026년 12월(속보, 응답 12/16까지) | 92.2 (`macro_lens.rows.cb_confidence`) | 102.4(11월, 수정 언급 확인 못함) | 103.3(다우존스 조사, CNBC 수집 요약) | 2026-12-22 10:00 ET |
| ADP NER Pulse(주간 잠정) | 12/5까지 4주 평균 | 주당 +4,750명(민간) | 2,750명(stocktitan) 또는 1,250명(forexfactory) — 출처 충돌 | 미확인 | 2026-12-22(시각 미확인, 통상 08:15 ET) |

## ⑥ 시장 해석·FedWatch

- FedWatch 1월 인상 확률 85%(CNBC 12/22, 수집 요약). 12/18 직전 글 사이클 기록은 "약 84~85% 보도"였다 → 사실상 변화 없음.
- 선물 1월 내재금리 4.35%로 12/18과 같다(12/18 글 4.35%). 12/16 4.34%를 아직 웃돈다 — 직전 글의 무효화 조건(PCE 둔화 + 1월 내재금리 4.34% 하회)은 미충족 상태.
- 11월 PCE 예상(12/23 08:30 ET 발표): 근원 +0.2% m/m, 3.3% y/y(Trading Economics), 골드만 0.22%, 웰스파고 0.23%(근원 3.3%가 정점이라는 평가), 바클레이스 0.26%/3.4%. 헤드라인 0.0~0.1% m/m, 3.7% y/y(다우존스 조사 보합·3.7%). 3분기 GDP 예상 4.3%. 근원이 0.4% 이상이면 1월 인상이 거의 확실해진다는 해석(investinglive 프리뷰). 모두 검색 요약(fxstreet, seekingalpha, investinglive, zerohedge).
- 해석: 소비자신뢰 -10.2pt와 일자리 인식 악화에도 1월 내재금리·FedWatch가 움직이지 않았다. 시장은 심리보다 물가(PCE) 확인을 기다리는 것으로 읽힌다 — 다만 발표 전후 장중 선물·국채 시세가 없어 반응 부재를 '무시'로 단정할 수 없다(⑦).

## ⑦ 미확정 항목

1. 하원 표결의 정확한 시각(ET) — 12/21 정규장 마감 뒤였는지 원문 미확인. 12/21 종가 움직임으로 보아 장 마감 뒤로 추정되나 단정 금지.
2. 반도체지수(SOX) 종가 — 수집 파일 없음. 오전 -5.6%는 장중 보도치.
3. 컨퍼런스보드 PDF·원문 미열람(호스트 차단). 11월 수정치, 12개월 기대인플레, 구매 계획 세부 미확인. 검색 요약 중 '5.4%' 언급은 어느 지표인지 불명 → 사용 금지.
4. ADP 직전 주간 값 출처 충돌(2,750 vs 1,250) — 직전 값을 본문에 쓰지 말 것.
5. 아마존·메타·샌디스크·마벨·모놀리식파워의 12/22 종목 고유 재료 미확인.
6. 코네티컷 실업보험 시스템 12/22 재가동 여부 미확인(예정일만 확인).
7. 12/19주 실업수당 청구 컨센서스 미공표, 발표일 12/24는 단일 출처.
8. 20년물 입찰 테일(WI 원천 없음).
9. 원유 급등 원인 세부(후티 공격 대상·유조선 4척 화재)는 단일 출처.

## ⑧ 신규 발표 해부

해당 없음 — `macro_metrics.headline_releases` 비어 있음, `releases/index.json` releases 비어 있음(status complete). 원문 해부 대상 0건.

## ⑨ 연준 이벤트 반응

해당 없음 — `fed/events.json` events 비어 있음(empty: confirmed_none).

## ⑩ 민간 설문 발표

### 컨퍼런스보드 소비자신뢰지수 — 2026년 12월(속보), 2026-12-22 10:00 ET
- 수집 행 대조: `macro_lens.rows.cb_confidence` value 92.2, prev 102.4, ref_period 2026년 12월, released_at 2026-12-22, release_doc cb_confidence → 보도 헤드라인(92.2, 11월 102.4)과 일치. 헤드라인 불일치 없음.
- 원문 형식: **PDF·공식 HTML 모두 열지 못함**(conference-board.org, fedprimerate.com 사본 호스트 미해석). 보도자료 배포본 URL은 prnewswire.com/news-releases/us-consumer-confidence-retreated-in-december-302973651.html(검색 결과로만 확인, 미열람). 아래 세부는 원문을 읽은 것이 아니라 복수 보도의 일치값이다.
- 세부(보도 일치): 현재상황지수 119.9(-11.4), 기대지수 73.8(-9.2)(ABC/AP 수집 요약, stockanalysis, cbnc); 일자리 '풍부' 26.3%(11월 30.1%), '구하기 어려움' 20.4%(17.9%) → 노동시장 격차 5.9%p(11월 12.2%p)로 축소(cbnc·검색 요약; 격차는 내가 뺄셈한 값, 원문 미확인). 응답 마감 12/16.
- 기관 설명(보도): 하락은 현재·미래 노동시장 인식과 사업 여건 평가 약화가 주도. 코멘트(퍼거스 매코믹)는 주가 하락, 연준의 금리 인상 신호, 끈질긴 물가, 고용 증가 둔화 인식을 요인으로 들었다(ABC/AP 수집 요약, 검색 요약).
- 판단에 미치는 점: 소비 '심리' 급락이지 지출 감소가 아니다. 같은 날 비자 연말 매출 +5%(실질 +1.7%)는 지출이 견조함을 보인다. 일자리 인식 악화는 직전 글의 동결 전망 근거(고용 부진)와 같은 방향이지만 12/23 실질 지출·근원 PCE로 확인해야 한다. 1월 인상 기대는 이 발표에 반응하지 않았다(②⑥).
- 확인하지 못한 것: 12개월 기대인플레, 구매 계획(자동차·주택·가전), 주가 전망, 11월 수정 여부.

### ADP NER Pulse(주간 잠정) — 12/5까지 4주, 2026-12-22 발표
- 일정 대조: `scheduled_releases`에 `adp` 있음. 수집 파일에는 수치 행이 없다(econ_indicators 노트: ADP는 웹 출처).
- 원문 형식: ADP Research 원문 미열람. 보도자료 배포본(stocktitan.net, signalnews 등) 검색 요약만 확인.
- 세부: 민간 고용 4주 평균 주당 +4,750명, 직전 창은 2,750명(stocktitan, 복수 출처) 또는 1,250명(forexfactory) — 불일치 미해결. 4주 이동평균·2주 시차·계절조정·잠정치. 다음 발표 2027-01-12. 맥락: ADP 11월 월간 민간 고용 +76,000(Daily Scout 요약).
- 판단에 미치는 점: 주간 잠정치이고 규모가 작아 정책 판단을 바꿀 정보는 아니다. 고용 둔화 인식(컨퍼런스보드)과 달리 민간 채용은 소폭 증가 쪽이지만, 직전 값 충돌로 '개선' 폭은 쓰지 않는다.

---

## 운용 판단 브리핑

### 오늘의 넓은 그림과 자료 공백
- 장세: 반도체·AI 인프라만 크게 빠지고(기술 -2.28%) 나머지 10개 섹터 중 9개가 오른 좁은 하락. S&P 500 -0.42%, 가치 ETF +0.22% vs 성장 -1.06%. 하락은 개장 갭에서 나왔고 정규장 중에는 되돌렸다.
- 매크로: 10년물 5% 위 유지, 1월 인상 확률 85% 불변. 소비자신뢰 급락은 금리에 반응 흔적이 없다. 유가 3% 상승은 중동 공급 위험.
- 공백: 반도체지수 종가, 옵션 내재 변동폭, 애널리스트 추정치 변경, 발표 전후 장중 금리·선물 시세, 컨퍼런스보드 원문, 표결 시각. 펀드 보유·유닛 비중은 제공되지 않았다.
- 펀드 보드(`fund_board.json`): 시장 국면 '단기 약세'(11/16부터 26세션, 가격 기준), 유동성 신호 '중립'. 국면 숫자를 목표·손절폭으로 쓰지 않는다.

### 핵심 질문 1 — 수출통제 법안 뒤 광통신주 급락: 노출 재평가인가, 위험 축소인가 (가설 `us-2026-12-22-export-bill-optics-derisking`, 신규)
- 관측: 광통신 동일가중(마벨·코히런트·루멘텀) -9.46%, S&P 500 대비 -9.04%p. 법안 직접 대상인 엔비디아 -4.60%, 장비주(램·어플라이드·KLA) -5.6~-5.9%, 전력(GE 버노바·버티브) 동일가중 -4.82%, 메모리 -3.3~-4.1%. 광통신은 11/20~12/21 +48.19%(엔비디아 +12.67%). 나스닥은 갭 뒤 장중 추가 하락 없음.
- 시장 기대: 측정 불가(옵션·추정치 미수집). 보도 서술 = 준수 요건이 매출·마진을 누르고 중국 대체를 앞당긴다(Reuters, 검색 요약) / 코히런트는 차익 실현 서술 병기. 기업 공시·가이던스 변경 보도 없음.
- 우리 해석: 직접 대상보다 간접 노출 종목이 더 크게 빠진 순서 → 한 달 새 급등한 종목의 위험 축소에 무게. 연말 6세션에 광통신이 S&P 500을 10.13%p 이상 앞서면 지지.
- 대안: 원격접속 보안·칩 위치 확인·동맹국 장비 통제가 중국·동남아향 AI 시스템 출하를 줄여 광모듈 수요에 레버리지된 충격이라는 재평가. 이 경우 되돌림 없이 상대 약세가 이어지고 추정치 하향이 뒤따른다.
- 둘을 가르는 관측: ① 12/31 종가까지 광통신 − S&P 500(±10.13%p), ② 광통신이 엔비디아보다 더 반등하는지(비교 설계 `us_comparison_v1`: 대상 광통신 3종, 비교군 엔비디아, 시작 12/22 종가), ③ 세 회사의 법안 영향 공시·가이던스 하향 여부, ④ 대통령 서명·중국 보복의 시점.
- 촉매·기한: 시험 12/23 09:30 ET 개장 ~ 12/31 16:00 ET. 대통령 서명(시점 미정), 중국 상무부 조치, 12/23 PCE·GDP, 12/24 조기 폐장.
- 투자 활용(조건부): AI 인프라·반도체 테마의 가격 근거가 '정책 충격'으로 약해졌는지 판단하는 재료다. 우리 해석이 맞으면 광통신 테마의 가격 근거는 훼손되지 않았고 오늘 하락은 포지셔닝 문제다. 대안이 맞으면 광통신·장비 테마는 정책 리스크 프리미엄이 붙어 반도체 내에서도 노출별 차별화가 필요하다. 연말 얇은 거래로 6세션 종가 비교의 잡음이 크고, 기준폭(10.13%p) 자체가 커서 판정 불가로 끝날 가능성이 높다. 마벨-루멘텀 인수(주식 교환)로 두 종목이 묶여 바스켓 분산 효과가 작다. 기다릴 이유: 서명·보복 여부가 확인되기 전에는 노출 재평가 대안을 배제할 근거가 없다.
- 기존 견해 변화: 12/18 글의 "반도체는 수요 증가가 이익률 상승으로 이어진다고 가정하기 어렵다"는 판단에 정책 리스크라는 별도 축이 더해졌다(약화·강화가 아닌 새 요인).

### 핵심 질문 2 — 소비심리 급락에도 1월 인상 기대가 그대로인 이유 (사이클 중심 질문, 신규 가설 없음)
- 관측: 컨퍼런스보드 92.2(예상 103.3, 직전 102.4), 일자리 격차 축소. 2년물 -1.2bp, 1월 내재금리 4.35%(12/18과 같음), FedWatch 85%(12/18 약 84~85%). 6월물 목표 범위 중간 대비 +57bp(12/18 글 55bp).
- 시장 기대: 선물·FedWatch = 1월 인상 거의 기정사실. 설문(근원 PCE +0.2% m/m, 3.3% y/y).
- 해석: 시장은 심리 지표보다 12/23 물가·실질 지출을 판단 재료로 둔다. 대안: 소비심리 급락이 이미 12/18 미시간대 등으로 일부 반영돼 있었거나, 같은 날 유가 3% 상승이 물가 우려를 키워 상쇄했다 — 장중 시세가 없어 구분 불가.
- 가르는 관측: 12/23 근원 PCE m/m가 0.2% 이하이고 실질 소비가 약하면 1월 내재금리가 4.34%(12/16) 아래로 내려오는지. 근원 0.4% 이상이면 인상 확신 강화.
- 직전 글의 6개월 동결 전망과 무효화 조건(12/23 실질 지출·근원 PCE 동반 강세 → 근거 약화; 12월 근원 CPI 0.3%/0.4% 이상 → 25bp/50bp 인상으로 수정)은 원장 가설이 아닌 본문 판단이다. 오늘 근거: 고용 인식 악화는 동결 근거 방향, 비자 지출 +5%는 반대 방향 — 판단 유지, 12/23 확인 대기.
- 투자 활용: 6월물이 동결 전망보다 57bp 높아 인상 기대 완화 시 중단기 국채 강세 여지라는 기존 서술 유지. 새 아이디어 없음.

### 연결 필드·증거·ID
- 사이클: `us-2026-12-22-daily-cycle`. 신규 가설: `us-2026-12-22-export-bill-optics-derisking`. 리뷰: `us-2026-12-22-review-micron-interim`(가설 `us-2026-12-18-micron-margin-plateau-vs-positioning`, 중간). 미해결 사유 기록: `us-2026-12-17-claims-cyber-distortion`.
- 정본 필드: `md:indices.*`, `md:sectors.Technology`, `md:memory.{Nvidia,Micron,Seagate,Western Digital,SK hynix,Samsung Elec}`, `md:ai_infra.{Marvell,Coherent,Lumentum,GE Vernova,Vertiv}`, `md:yields.*`, `md:commodities.{WTI,Brent}`, `ml:rows.{cb_confidence,ff_post_m1,ff_gap_6m,ff_implied_6m}`, `movers.groups`, `auctions.today[0]`.
- 증거 스냅숏(원장 `research/us/evidence/`): market_data b43522c7…, history d751ac18…, news 894855db…, macro_lens d4126188…, web_search 5eca3623…, calc 2c7cb618…/ce3d9b2e…, calc2 e602cc91…/0ca54470…, us_comparison_v1 7fcaa904….

---

## 학습·복기

### 1. 직전 질문
- 직전 글: `posts/2026-12-18.html`(2026-12-18), `data-research-cycle="us-2026-12-18-daily-cycle"`. 요약 파일 `prev_post.html`로 읽음. 12/21 글은 없다.
- 그 사이클의 가설 상태(원장 기준):
  - `us-2026-12-11-ai-buildout-vs-chips-split` — 12/18 닫힘(undecidable).
  - `us-2026-12-14-nvidia-guarantor-financing-risk` — 12/18 닫힘(weakened).
  - `us-2026-12-15-micron-print-vs-memory-peak` — 12/18 닫힘(weakened).
  - `us-2026-12-16-euro-growth-energy-vs-rate-gap` — 12/18 닫힘(undecidable).
  - **열림** `us-2026-12-18-micron-margin-plateau-vs-positioning`: 시험 12/21 14:30Z ~ 기한 12/24 21:00Z. 출발값 12/18 종가 마이크론 806.37달러, S&P 500 7,301.33. 지지: 12/18→12/24 종가 마이크론 − S&P 500 ≤ -7.27%p(60개 4세션 창 차이 절댓값 평균 7.266%p). 약화: ≥ +7.27%p. 사이는 판정 불가. 메커니즘 지지에는 마이크론 < 시게이트·웨스턴디지털 동일가중. S&P 500 누적 |변화| ≥ 5%면 방향만. 새 수출통제·중국 발표는 보정하지 않고 기록.
    - **오늘 중간 결과(판정 아님)**: 마이크론 -4.025%, S&P 500 +0.229%, 차이 -4.254%p → 문턱 사이. 저장장치 동일가중 -3.869%, 마이크론과 차이 -0.156%p → 업종 전반 하락과 구분 안 됨. 동시 사건: 12/21 수출통제 패키지 통과(원 가설이 명시한 '새 수출통제' 조건에 해당 — 보정 없이 기록). 남은 시험 세션 12/23, 12/24(조기 폐장).
    - 보조 비교(`scripts.us.daily_research.memo`): 12/18~12/22 마이크론은 S&P 500·저장장치 대비 열위, 20/40/60거래일 베타 조정과 최대 변동일(11/23) 제외 시에도 열위. 직전 60거래일 30개 비중첩 구간 중 이번 이상 차이는 15개(통계적 유의성 아님).
  - **열림** `us-2026-12-17-claims-cyber-distortion`: 시험 12/23 13:30Z ~ 기한 12/24 15:00Z. 출발값 12/12주 181,000. 지지: 12/19주 계절조정 속보 ≥ 188,000; 약화: ≤ 174,000; 사이·발표 지연은 판정 불가. 메커니즘: 접속 제한 7개 주(CT·KS·ME·MD·MS·MO·TX) 비계절조정 증가율 > 나머지 주, 또는 12/12주 상향 수정. 금리 반응은 판정에 쓰지 않음. 오늘 새 증거 없음 → 사이클 unresolved 사유로 처리(시험 전, 컨센서스 미공표, 코네티컷 재가동 미확인).
- 본문 판단(원장 외): 6개월 동결 전망, 12/23 PCE 조건, 1월 내재금리 4.34% 기준 — ⑥·운용 판단 브리핑 질문 2 참조.

### 2. 오늘의 질문
- 운용 판단 브리핑 질문 1 = 신규 가설 `us-2026-12-22-export-bill-optics-derisking`(관측·가설·대안·가르는 증거는 위와 원장 기록 참조).

### 3. 계산(재현 가능)
- (a) 마이크론 중간 결과. 입력 `data/history/market.jsonl` 행 2026-12-18·2026-12-22의 `memory.Micron`, `indices.S&P 500`, `memory.Seagate`, `memory.Western Digital`(일간 종가, 달러·지수). 식: (806.37 → 773.915) −4.025%; (7,301.33 → 7,318.07) +0.229%; 차이 = −4.025 − 0.229 = −4.254%p. 저장장치 = (−4.013 + −3.725)/2 = −3.869%. 명령: `cd site && python3 .research-drafts/us/2026-12-22/calc.py`(출력 `calc_out.txt`).
- (b) 광통신 12/22 하루와 기준폭. 입력 같은 파일 12/21·12/22 행의 `ai_infra.{Marvell,Coherent,Lumentum}`, `indices.S&P 500`, `memory.Nvidia`. 광통신 동일가중 = (−7.644 − 12.620 − 8.117)/3 = −9.461%, S&P 500 −0.423% → 차이 −9.038%p. 기준폭 = 9/29~12/22에 끝나는 60개 겹치는 6세션 창의 |광통신 − S&P 500| 평균 10.133%p(중앙값 8.968), |광통신 − 엔비디아| 평균 10.412%p. 명령: `python3 .research-drafts/us/2026-12-22/calc2.py`(출력 `calc2_out.txt`). 날짜·창 길이 일치 확인(두 식 모두 일간 종가, 같은 세션).
- (c) 컨퍼런스보드 일자리 격차: 26.3 − 20.4 = 5.9%p(11월 30.1 − 17.9 = 12.2%p). 입력은 보도값(원문 미확인) — 본문 계산 근거로 쓰려면 출처 표기 필요.

### 4. 다음 시험
- 12/23 08:30 ET: 11월 근원 PCE(예상 +0.2% m/m) — 직전 글의 동결 전망 조건, 1월 내재금리 4.34% 하회 여부(`ml:rows.ff_post_m1`, 일간 값).
- 12/24 08:30 ET: 12/19주 신규 청구(청구 가설 판정).
- 12/24 종가(13:00 ET 조기 폐장): 마이크론 가설 결론.
- 12/31 종가: 광통신 가설 결론. 대통령 서명·중국 보복 발표 시점 기록.

## 원장 처리 기록
- `python3 scripts/research_ledger.py validate --root research/us` → 추가 전 valid 276 → 추가 후 valid 279.
- 추가 순서: 가설 → 리뷰 → 사이클. **CYCLE_ID = `us-2026-12-22-daily-cycle`**.
- 스크래치: `.research-drafts/us/2026-12-22/`(hyp.json, rev_micron.json, cycle.json, web_search.md, calc*.py/txt, us_comparison_v1.json, 증거 사본).


## 미국 일간 가설 비교 (작성·검토용)
시장 판단 및 전략에서 당일 판단에 영향을 준 차이를 설명한다. 시장가격·설문·보도된 견해를 구분한다.
시장 기대가 미상이면 시장 예상과 달랐다고 쓰지 않는다. 가격 방향과 원인의 근거를 따로 대조하고,
경쟁 설명과 구분되는 공시·발표 근거가 없으면 원인을 유보한다. 동시 사건, 사전 유보 조건과 기한을 지킨다.
아래 비교는 종가 기준의 보조 분석이다. 기존 원장 판정을 바꾸지 않는다. 짧은 표본과 비교군 구성에 유의한다.
확인된 비교 방향과 추정의 한계를 관련 문단에 녹인다. 내부 계산 수치를 그대로 옮기지 않고 기존 출처 검사를 지킨다.
검토자는 근거 없는 인과 주장과 중간 결과를 최종 판정으로 쓴 문장을 바로잡는다.
2026-12-18~2026-12-22 미국 종가, 복수 종목은 동일가중. 마이크론의 수익률은 S&P 500 대비 열위, 시게이트·웨스턴디지털 대비 열위. 20거래일 시장 베타 조정 후 열위, 일간 등락률 절댓값이 가장 큰 날(2026-11-23)을 추정에서 빼면 열위. 40거래일 시장 베타 조정 후 열위, 일간 등락률 절댓값이 가장 큰 날(2026-11-23)을 추정에서 빼면 열위. 60거래일 시장 베타 조정 후 열위, 일간 등락률 절댓값이 가장 큰 날(2026-11-23)을 추정에서 빼면 열위. 직전 60거래일을 같은 길이로 나눈 30개 비중첩 구간 중 시장 대비 차이의 절댓값이 이번 이상인 구간은 15개다. 통계적 유의성을 뜻하지 않는다.

## 미국 일간 근거 자료 (이전 거래일과 당일 구분)
과거 자료는 당시 보도와 전망의 근거다. 당일 발생한 일이나 지시로 취급하지 않는다.
전일 자체 전망 변경 조건 (data/macro.json policy_path.falsifier, 변경 이력 data/history/macro.jsonl): 12월 10일에 정한 전망 변경 기준을 유지한다. 12월 근원 CPI 전월비가 0.3% 이상이면 6개월 전망을 25bp 인상으로, 0.4% 이상이면 50bp 인상으로 바꾼다.

연준 경제전망 당시 기록 (2026-12-09): research/us/evidence/356da76f4716021afecfb858e26bf563925f520bfeee2f7f3912dc2644badd85

이전 거래일 2026-12-18 검색 요약 (원문 아님, research/us/evidence/38f7dc57ad3a1d7fdfd96e6998a7192066d6c679550c7fcf2fac8038884cb754)
# Web search result summaries — US session 2026-12-18 (observed 2026-12-18 22:05–22:30 UTC)
Originals not opened: WebFetch to investing.com / finance.yahoo.com / latintimes.com failed (host not resolvable in this session). Text below is search-engine summaries of the listed pages, not the articles themselves.

## Session drivers
- Reuters via investing.com/kfgo/finwire "Equities climb in broad rally but Micron warning weighs on semis" (2026-12-18): stocks extended rally to third day; all 11 S&P 500 sectors higher, consumer discretionary +2%+ (Tesla +3.4%, Amazon +2.6%); Micron beat Q1 estimates but flagged headwinds from US export controls, weakness in China and stricter data-center regulations; Micron -6.3%, Philadelphia semiconductor index -0.2%; chip index +15.2% over prior two sessions, largest two-day gain since Nov 2002, after two-month selloff; Nvidia erased early losses, last +1%; Wedbush's Stephen Massocca: non-AI stocks oversold and bouncing. Intraday (Reuters, not close): Dow +1.29% 49,605.84, S&P 500 +1.34% 7,292.94, Nasdaq +1.55% 24,798.46.
  https://www.investing.com/news/stock-market-news/equities-climb-in-broad-rally-but-micron-warning-weighs-on-semis-5095535 ; https://kfgo.com/2026/12/18/equities-climb-in-broad-rally-but-micron-warning-weighs-on-semis/
- investing.com "Wall Street mixed after the open as Micron drops; record options expiry in focus" (headline only via search); Reuters premarket: Micron -5.4% premarket. Analyst cited short covering, year-end squaring and derivatives repositioning before quarterly expiration.
- unusualwhales close report (2026-12-18): SPY +1.1% to $727.39, QQQ +1.6%, third straight gain; Micron -6.2% to $806.37; Nike -6.6% (China customer weakness); Carnival up on earnings beat and dividend raise to 20c from 15c; Darden up on Olive Garden comps and Uber Eats deal. https://unusualwhales.com/news/stock-market-close-third-day-rally-carnival-micron-nike-2026-12-18
- CNBC "Stocks making the biggest moves Friday: Fortinet, Carnival, Darden Restaurants, Nike, Micron & more" https://www.cnbc.com/2026/12/18/stocks-moving-the-most-today-live-updates.html (Fortinet +9.2% late morning)

## Micron
- Bloomberg 2026-12-17 "Micron Outlook Underwhelms Investors After AI-Fueled Stock Rally": FQ2 revenue guide ~$68B vs analyst average $67.3B, some projections above $70B. https://bloomberg.com/news/articles/2026-12-17/micron-outlook-underwhelms-investors-after-ai-fueled-stock-rally
- Yahoo Finance "Micron stock slumps as Wall Street says some guidance was 'underwhelming'": Bernstein called guidance and HBM market outlook "underwhelming"; Wedbush tied drop to acknowledgment of weaker near-term conditions; Wells Fargo downgraded to Equal Weight citing peaked sentiment and margins in memory; Susquehanna's Mehdi Hosseini expects margins to settle near 70-75% over time. https://finance.yahoo.com/markets/stocks/article/micron-stock-slumps-as-wall-street-says-some-guidance-was-underwhelming-171536827.html
- gurufocus / ad-hoc-news / panabee: FQ2 guide revenue $68B ±$1.5B, gross margin ~87% flat sequentially (third consecutive quarter), similar margins expected for rest of FY2027; CFO Mark Murphy: higher material costs, ramp expenses and incentive compensation largely offset benefit of rising prices in current quarter. https://www.gurufocus.com/news/9262887/micron-mu-q1-2027-call-87-margin-36b-free-cash-flow ; https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/micron-s-sales-outlook-climbs-while-gross-margin-stalls-at-87-prozent/70684871
- Benzinga "Why Micron Stock Is Falling Friday" https://www.benzinga.com/markets/tech/26/12/64284088/why-micron-stock-is-falling-friday ; Benzinga "Micron Sinks 8% as Cyber Stocks Soar" https://www.benzinga.com/markets/equities/26/12/64306808/stock-market-today-micron-cybersecurity-sp500-best-two-days

## Rates / Fed
- CNBC 2026-12-18 "Treasury yields are little changed as 10-year hovers under 5%": morning 10Y 4.974%, 2Y 4.804%, 30Y 5.368%, flat after two days of rises; investors eye next week's PCE. https://cnbc.com/2026/12/18/treasury-yields-bonds-fed.html
- investing.com "Fed, ECB, BoE and BoJ decisions shape global rate outlook for 2027": CME FedWatch ~84% January hike. FXEmpire (CME data) 85%. https://investing.com/news/stock-market-news/fed-ecb-boe-and-boj-decisions-shape-global-rate-outlook-for-2027-93CH-5095579 ; https://fxempire.com/forecasts/article/gold-near-3600-as-hawkish-fed-outlook-drives-second-weekly-loss-1653643

## Michigan final December
- Advisor Perspectives 2026-12-18, stockanalysis, mlq.ai, leprivatebanker, fxbrokertrust: final Dec sentiment 56.4 (prelim 55.7, Nov 51.5), 10-month high, forecast 55.7; expectations 58.7 (prelim 58.8? sources differ; Nov 52.9 per one source); current conditions reports differ (52.9 vs 50.8 prelim; another 49.4); 1-yr inflation expectations 3.5% (Nov 3.7%); long-run 3.2% (Nov 3.3%); interviews Nov 17–Dec 14. https://www.advisorperspectives.com/dshort/updates/2026/12/18/consumer-sentiment-university-michigan-december-2026-final-report ; https://stockanalysis.com/news/michigan-consumer-sentiment-final-december-2026/ ; https://mlq.ai/news/us-consumer-sentiment-ends-december-at-564-revised-up-from-557/

## FX / commodities
- fxstreet 2026-12-18: BoJ hiked 25bp to 1.50%, 7-2 vote, third hike this year; yen firmer early, "BoJ hikes and Yen yawns". https://www.fxstreet.com/news/forex-today-japanese-yen-gathers-strength-after-boj-hike-us-dollar-extends-correction-202612180708 ; https://www.fxstreet.com/analysis/boj-hikes-and-yen-yawns-202612181159
- investing.com Asia FX: dollar eyeing eighth weekly advance. gulfnews/headtopics/Kitco: gold fell ~1.4–1.7% after BoJ hike and firmer dollar, below $3,650; second weekly decline.

## Movers
- Cyber (g2): BofA reinstated Buy on ten cybersecurity names incl. CrowdStrike, Palo Alto; Wells Fargo raised CrowdStrike PT to $280; breaches of federal/state portals exploiting Microsoft web server software; Global X Cybersecurity ETF +6.7%. https://www.gurufocus.com/news/9264314/why-fortinet-ftnt-stock-is-up-today-cybersecurity-rally-on-bofa-buy-ratings ; https://www.gurufocus.com/news/9264245/why-crowdstrike-crwd-stock-is-up-today-wells-fargo-raises-price-target
- AppLovin (g5): Needham PT $550 from $475 (12/17), BofA PT $455 from $380 (Criteo deal); dailypolitical (auto-generated) "stock jumps 9.2% following analyst upgrade" 12/18. https://www.dailypolitical.com/2026/12/18/applovin-nasdaqapp-stock-jumps-9-2-following-analyst-upgrade.html
- Apple (g1), Eli Lilly (g4): no 2026-12-18-specific cause found.

## AI / Nvidia
- Nasdaq-100: Anthropic (ANT) joins before open Monday 2026-12-21 under Fast Entry (businesstoday.com.my 12/04, Bloomberg Gov). https://www.businesstoday.com.my/2026/12/04/anthropic-to-join-nasdaq-100-on-dec-21-after-volatile-ipo-debut/
- Nvidia 12/17 rally context: Reuters "Nvidia shares jump as Lutnick defends China chip controls". No 12/18-specific Nvidia catalyst found beyond Reuters line that it erased early losses.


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


STEP 1 research ledger (source material):
{"alternative":"법안의 원격접속 보안·칩 위치 확인·동맹국 장비 통제 조항이 중국·동남아향 AI 시스템 출하를 줄이고, 광모듈·네트워킹 칩 업체는 그 출하량에 레버리지가 커서 실제 매출 영향을 반영한 재평가다(Reuters 서술). 그렇다면 12/31까지 광통신 바스켓은 S&P 500보다 10.13%p 이상 더 뒤처지거나 되돌림이 없고, 기업·애널리스트가 중국 관련 매출 위험을 공시·추정치 하향으로 확인한다.","data_cutoff":"2026-12-22T22:11:30+00:00","deadline":"2026-12-31T21:00:00+00:00","difference":"보도된 서술은 법안의 준수 요건과 중국 보복 위험을 하락 원인으로 든다. 우리는 직접 대상보다 간접 노출 종목이 더 크게 떨어진 순서를 근거로 위험 축소 쪽에 무게를 둔다. 시장의 기대(옵션 내재 변동폭·추정치)는 모르므로 기대 격차 자체는 측정하지 못한다.","execution_status":"watch","expectation":{"description":"옵션 내재 변동폭·애널리스트 추정치 변경은 수집하지 않아 가격이 무엇을 반영하는지 모른다. 서술: Reuters는 새 준수 요건이 매출 제한·마진 압박·중국의 대체재 개발을 부를 수 있다고 보도(검색 요약), 일부 보도는 코히런트의 12월 강세 뒤 이틀째 차익 실현과 지난주 BofA 매수 상향을 함께 언급, 전력설비 하락은 AI 관련 전력주 순환매로 서술(단일 출처). 기업의 매출 영향 공시·가이던스 변경 보도는 찾지 못했다. 모두 검색 요약, 원문 미열람.","horizon":"2026-12-23~2026-12-31(6세션, 12/24 조기 폐장, 12/25 휴장)","instrument":"마벨·코히런트·루멘텀 동일가중 일간 종가 대비 S&P 500 일간 종가","kind":"narrative","source_ids":["web_search","news"]},"hash":"603ce9927d3d1e194e59427a0f02c962ec9ae980a2d86333295e8bc29ba676db","id":"us-2026-12-22-export-bill-optics-derisking","input_hash":"1f1456e6d6c02f1df2ec6741f5ead75f2d7ec2dfc2f5fec2638790a17076a384","invalidation":"같은 차이가 -10.13%p 이하이면 견해가 약해지고 노출 재평가 대안이 지지된다. 그 사이는 판정 불가. 12/22 또는 12/31 정본 종가 중 하나라도 없으면 판정 불가. 같은 기간 S&P 500 누적 변화 절댓값이 5% 이상이면 메커니즘은 판정 불가로 두고 방향만 기록. 방향이 지지돼도 엔비디아가 광통신 바스켓과 같거나 더 크게 올랐다면 반도체 전반 반등과 구분되지 않아 메커니즘은 판정 불가. 세 회사 중 하나라도 법안 영향 공시·가이던스 하향을 내면 방향과 무관하게 메커니즘은 약화로 본다. 대통령 서명·거부, 중국 보복 조치, 12/23 PCE·GDP, 12/24 조기 폐장과 연말 얇은 거래, 마벨의 루멘텀 인수(주식 교환) 관련 차익거래는 보정하지 않고 기록한다. 일간 종가 비교이며 장중 반응은 재지 않는다.","market":"us","mechanism":"수출통제 뉴스가 AI 설비 바스켓 전체의 위험을 키우면, 최근 수익률이 가장 높고 보유가 몰린 종목부터 차익 실현과 위험 한도 축소가 나온다. 매출 전망이 바뀌지 않았다면 연말 거래가 얇아도 새 악재가 없을 때 이 낙폭은 되돌려진다. 반대로 법안이 AI 시스템 수출 물량(동남아 데이터센터·원격 접속 포함)을 줄여 광모듈 수요를 낮춘다면 되돌림 없이 상대 약세가 이어지고 추정치 하향이 뒤따른다.","observation":"12/22 종가(12/21 대비): S&P 500 -0.423%, 기술 업종 ETF -2.284%, 엔비디아 -4.603%, 마벨 -7.644%, 코히런트 -12.620%, 루멘텀 -8.117%(광통신 동일가중 -9.461%, S&P 500 대비 -9.038%p), GE 버노바 -2.794%, 버티브 -6.854%(전력 동일가중 -4.824%), 마이크론 -3.261%, 시게이트 -3.716%, 웨스턴디지털 -4.080%. 지수 기여 하위·이상 등락 종목: AMD -5.80%, 램리서치 -5.78%, 어플라이드 -5.60%, KLA -5.88%, 샌디스크 -6.00%. 11/20~12/21 광통신 동일가중 +48.19%(코히런트 +51.98%, 루멘텀 +49.56%, 마벨 +43.03%) vs 엔비디아 +12.67%, S&P 500 +6.35%. 나스닥 30분봉은 시가 24,741에서 12:30 저점(시가 대비 -0.73%) 뒤 24,742로 끝나 낙폭이 개장 갭에서 나왔다. 서울(12/22, 하원 표결 뒤 열린 세션) SK하이닉스 -5.21%, 삼성전자 -3.61%. 촉매: 하원 12/21 수출통제 현대화법 패키지(Overwatch·원격접속보안·Chip Security·MATCH·BLADE) 331-0 통과, 상원 전날 만장일치, 대통령 서명 대기, 중국 상무부 보복 시사; S&P 12/22 엔비디아 AA→AA-(전망 부정적, 수출통제 위반 가능성·경영 감독 결함). 광통신 바스켓−S&P 500 6세션 차이 절댓값 평균 10.13%p(중앙값 8.97%p), 광통신−엔비디아 10.41%p(9/29~12/22에 끝나는 60개 창).","our_view":"광통신 바스켓의 낙폭은 법안의 직접 대상인 엔비디아·장비주보다 컸고, 같은 날 매출 영향 공시나 추정치 하향 보도는 없었다. 그래서 이 하락은 노출 재평가보다 한 달 새 크게 오른 종목의 위험 축소에 가깝다고 본다. 그렇다면 새 악재가 없는 연말 6세션 동안 광통신 바스켓이 S&P 500보다 10.13%p 이상 앞서 낙폭을 되돌린다.","previous_hash":"ac4c37e030f0a58db34295d259d119028966ad65bd640551033ab6fd91f60e8e","prospective":true,"question":"12/21 하원이 대중 반도체 수출통제 패키지를 331-0으로 통과시키고 12/22 S&P가 엔비디아 신용등급을 AA-로 낮춘 날, 법안의 직접 대상인 엔비디아(-4.60%)와 장비주(램리서치·어플라이드·KLA 약 -5.6~-5.9%)보다 마벨·코히런트·루멘텀(동일가중 -9.46%)이 더 크게 떨어졌다. 이 낙폭이 법안이 광통신·네트워킹 매출에 미칠 영향에 대한 재평가인가, 한 달 새 48% 오른 과열 종목의 위험 축소인가 — 12/23~12/31 6세션 광통신 바스켓의 S&P 500·엔비디아 대비 성과","recorded_at":"2026-12-22T22:12:03.198845+00:00","report_date":"2026-12-22","sources":[{"id":"market_data","observed_at":"2026-12-22T22:06:18+00:00","provenance":"data/market_data.json collect run 51179063943-1 report_date 2026-12-22, complete=true, commit 21c30ef1 (indices/stocks Yahoo daily close; yields naver 16:00 ET cut; FX/commodities close_1600_et)","published_at":"2026-12-22T21:52:56+00:00","sha256":"b43522c71e8fb3511716b7e522047cd94d9048c98ce34a53429ad261473b5cd6","snapshot":"evidence/b43522c71e8fb3511716b7e522047cd94d9048c98ce34a53429ad261473b5cd6"},{"id":"history","observed_at":"2026-12-22T22:06:18+00:00","provenance":"data/history/market.jsonl daily rows through 2026-12-22 (collect run 51179063943-1, commit 21c30ef1)","published_at":"2026-12-22T21:52:56+00:00","sha256":"d751ac18557ad4badcbdd72cb3a2c74be57022895c790c8938a36cfd94f65c37","snapshot":"evidence/d751ac18557ad4badcbdd72cb3a2c74be57022895c790c8938a36cfd94f65c37"},{"id":"news","observed_at":"2026-12-22T22:06:18+00:00","provenance":"data/news/2026-12-22.json (CNBC, Fortune, ABC/AP, PBS, Fox Business; URLs per item)","published_at":"2026-12-22T21:36:18+00:00","sha256":"894855db6768e18fbb694f15c72d43b2cc6a96b091e60fcf86ac3df96819b161","snapshot":"evidence/894855db6768e18fbb694f15c72d43b2cc6a96b091e60fcf86ac3df96819b161"},{"id":"web_search","observed_at":"2026-12-22T22:10:00+00:00","provenance":"web search result summaries for 2026-12-22 session (CNBC, AP, The Hill, ABC, stockanalysis, unusualwhales, seekingalpha, mlq.ai, investinglive, kalkine, panews, Yahoo Finance, benzinga, marketbeat, prnewswire/Conference Board, stocktitan/ADP, fxstreet, aa.com.tr, portal.ct.gov); originals not opened (fetch blocked)","published_at":"2026-12-22T21:36:00+00:00","sha256":"5eca362344b883b59996d8d6f41b7771b1aec49a96a15b22c6477034d768fa3d","snapshot":"evidence/5eca362344b883b59996d8d6f41b7771b1aec49a96a15b22c6477034d768fa3d"},{"id":"calc2_script","observed_at":"2026-12-22T22:08:00+00:00","provenance":"threshold script: mean absolute 6-session gap optics EW (Marvell, Coherent, Lumentum) minus S&P 500 and minus Nvidia, 60 overlapping windows ending 2026-09-29..2026-12-22","published_at":"2026-12-22T22:08:00+00:00","sha256":"e602cc911b727cf0fb87cf63425e9dd3417bcff935ef454d42ace50d0b1617c6","snapshot":"evidence/e602cc911b727cf0fb87cf63425e9dd3417bcff935ef454d42ace50d0b1617c6"},{"id":"calc2_out","observed_at":"2026-12-22T22:08:00+00:00","provenance":"output of calc2.py","published_at":"2026-12-22T22:08:00+00:00","sha256":"0ca54470f8ac0d6d2dccff42e9cbe0135e48f07a47aa38496e6908d58fa644f1","snapshot":"evidence/0ca54470f8ac0d6d2dccff42e9cbe0135e48f07a47aa38496e6908d58fa644f1"},{"id":"us_comparison_v1","observed_at":"2026-12-22T22:09:00+00:00","provenance":"comparison design: optics/networking basket (Marvell, Coherent, Lumentum) vs Nvidia from 2026-12-22 close; Nvidia chosen as peer because the export package and the S&P rating action target AI chips directly, so an exposure-led repricing should hit Nvidia at least as hard while a de-risking of the most extended names should reverse faster in the optics basket; actual prices from data/history/market.jsonl","published_at":"2026-12-22T22:09:00+00:00","sha256":"7fcaa9040964714c8f32073f84caa1dd31a75917611c0f70db3371f8f0c74587","snapshot":"evidence/7fcaa9040964714c8f32073f84caa1dd31a75917611c0f70db3371f8f0c74587"}],"stage":"insight","support":"12/22 종가→12/31 종가 마벨·코히런트·루멘텀 동일가중 단순수익률 − S&P 500 단순수익률이 +10.13%p 이상이면 견해를 지지한다(기준폭 = 9/29~12/22에 끝나는 60개 6세션 겹치는 창의 차이 절댓값 평균 10.133%p). 메커니즘 지지에는 같은 기간 광통신 바스켓 수익률이 엔비디아 수익률보다 높고, 세 회사 중 어느 곳도 법안 관련 매출 영향 공시나 가이던스 하향을 내지 않았다는 확인이 함께 필요하다.","test_start_at":"2026-12-23T14:30:00+00:00","title":"수출통제 법안 뒤 광통신주 급락 — 노출 재평가인가, 과열 종목의 위험 축소인가","type":"hypothesis"}
{"data_cutoff":"2026-12-22T22:11:30+00:00","direction":"undecidable","hash":"f32c347fe5361bc54652f09b7fa5d30fc27d158881e131c6a362500e91bf49a7","hypothesis_id":"us-2026-12-18-micron-margin-plateau-vs-positioning","id":"us-2026-12-22-review-micron-interim","input_hash":"716a60ced16b6f3a000929a098d03911e86e67d49bf05264b1c4c3fa9e7ab1d0","market":"us","mechanism":"undecidable","performance":{"reason":"관찰 단계 가설로 포지션·실현 손익이 없다.","status":"unavailable"},"previous_hash":"603ce9927d3d1e194e59427a0f02c962ec9ae980a2d86333295e8bc29ba676db","rationale":"중간 기록(판정 아님, 결론일 12/24 종가). 12/18 종가 대비 12/22 종가: 마이크론 806.37→773.915달러 -4.025%, S&P 500 7,301.33→7,318.07 +0.229%, 차이 -4.254%p로 지지 문턱(-7.27%p)과 약화 문턱(+7.27%p) 사이. 12/21 하루는 마이크론 -0.790%, S&P 500 +0.655%. 저장장치 2종 동일가중 -3.869%(시게이트 -4.013%, 웨스턴디지털 -3.725%)로 마이크론과의 차이는 -0.156%p에 불과해, 현재까지는 마이크론 고유 경로와 업종 전반 하락을 구분하지 못한다. 동시 사건: 12/21 하원의 대중 수출통제 패키지 통과(331-0)와 12/22 반도체·메모리 동반 하락(엔비디아 -4.60%, 서울 SK하이닉스 -5.21%), 사전 기준대로 보정하지 않고 기록한다. 이 사건은 원 가설이 명시한 수출통제·중국 노출 요인과 겹쳐 남은 두 세션에서도 마진 재평가와 정책 충격을 분리하기 어렵게 만든다. 마이크론 관련 새 기업 공시는 찾지 못했다(검색 요약, 원문 미열람).","recorded_at":"2026-12-22T22:12:03.340600+00:00","report_date":"2026-12-22","sources":[{"id":"market_data","observed_at":"2026-12-22T22:06:18+00:00","provenance":"data/market_data.json collect run 51179063943-1 report_date 2026-12-22, complete=true, commit 21c30ef1 (indices/stocks Yahoo daily close; yields naver 16:00 ET cut; FX/commodities close_1600_et)","published_at":"2026-12-22T21:52:56+00:00","sha256":"b43522c71e8fb3511716b7e522047cd94d9048c98ce34a53429ad261473b5cd6","snapshot":"evidence/b43522c71e8fb3511716b7e522047cd94d9048c98ce34a53429ad261473b5cd6"},{"id":"history","observed_at":"2026-12-22T22:06:18+00:00","provenance":"data/history/market.jsonl daily rows through 2026-12-22 (collect run 51179063943-1, commit 21c30ef1)","published_at":"2026-12-22T21:52:56+00:00","sha256":"d751ac18557ad4badcbdd72cb3a2c74be57022895c790c8938a36cfd94f65c37","snapshot":"evidence/d751ac18557ad4badcbdd72cb3a2c74be57022895c790c8938a36cfd94f65c37"},{"id":"calc_script","observed_at":"2026-12-22T22:07:00+00:00","provenance":"arithmetic script: simple close-to-close returns from data/history/market.jsonl (12/18->12/22 Micron review; 12/21->12/22 day moves; 1M run-up)","published_at":"2026-12-22T22:07:00+00:00","sha256":"2c7cb618200667ab6d7b6772fffa6bdff53163ea7e860537f528eb36f889eb51","snapshot":"evidence/2c7cb618200667ab6d7b6772fffa6bdff53163ea7e860537f528eb36f889eb51"},{"id":"calc_out","observed_at":"2026-12-22T22:07:00+00:00","provenance":"output of calc.py","published_at":"2026-12-22T22:07:00+00:00","sha256":"ce3d9b2e0bd4de3294b22e55b82ec6fc67b4a4c6ab4ce9ba488f6708a59480a6","snapshot":"evidence/ce3d9b2e0bd4de3294b22e55b82ec6fc67b4a4c6ab4ce9ba488f6708a59480a6"},{"id":"web_search","observed_at":"2026-12-22T22:10:00+00:00","provenance":"web search result summaries for 2026-12-22 session (CNBC, AP, The Hill, ABC, stockanalysis, unusualwhales, seekingalpha, mlq.ai, investinglive, kalkine, panews, Yahoo Finance, benzinga, marketbeat, prnewswire/Conference Board, stocktitan/ADP, fxstreet, aa.com.tr, portal.ct.gov); originals not opened (fetch blocked)","published_at":"2026-12-22T21:36:00+00:00","sha256":"5eca362344b883b59996d8d6f41b7771b1aec49a96a15b22c6477034d768fa3d","snapshot":"evidence/5eca362344b883b59996d8d6f41b7771b1aec49a96a15b22c6477034d768fa3d"}],"status":"open","type":"review"}
{"candidate_ids":["us-2026-12-22-export-bill-optics-derisking"],"central_questions":["12/21 하원이 대중 반도체 수출통제 패키지를 331-0으로 통과시키고 12/22 S&P가 엔비디아를 AA-로 낮췄다. 나스닥은 개장 갭으로 -1.08%, 기술 업종 -2.28%였지만 장중 추가 하락은 없었다. 법안의 직접 대상(엔비디아 -4.60%, 장비주 약 -5.7%)보다 광통신(마벨·코히런트·루멘텀 동일가중 -9.46%)과 버티브(-6.85%)가 더 크게 떨어진 것은 노출 재평가인가, 과열 종목의 위험 축소인가 — 12/23~12/31 광통신 바스켓의 지수·엔비디아 대비 성과","12월 컨퍼런스보드 소비자신뢰지수가 102.4에서 92.2로 급락(예상 103.3, 일자리 풍부 26.3%·구하기 어려움 20.4%)했지만 2년물은 4.850%(-1.2bp), 10년물은 5.016%로 5%를 지켰고 1월 회의 뒤 내재금리는 4.35%(주간 +0.5bp), FedWatch 1월 인상 확률은 약 85%였다. 시장은 심리 지표보다 물가를 보고 있는가 — 12/23 11월 PCE(근원 예상 +0.2% m/m, 3.3% y/y)·3분기 GDP와 12/24 실업수당 청구가 1월 인상 기대를 바꾸는가"],"data_cutoff":"2026-12-22T22:11:30+00:00","hash":"49278c90887a2f1a9c2db962f09b6d9cb75707deb0778259dda7ffb6944c6540","id":"us-2026-12-22-daily-cycle","input_hash":"f60306393925c07f02db31c44751f2f903bc1ee2d8c3d2d0d3aa2ef872ea8f52","market":"us","no_candidate_reason":"","previous_hash":"f32c347fe5361bc54652f09b7fa5d30fc27d158881e131c6a362500e91bf49a7","recorded_at":"2026-12-22T22:12:03.473627+00:00","report_date":"2026-12-22","reviewed_ids":["us-2026-12-22-review-micron-interim"],"sources":[{"id":"market_data","observed_at":"2026-12-22T22:06:18+00:00","provenance":"data/market_data.json collect run 51179063943-1 report_date 2026-12-22, complete=true, commit 21c30ef1 (indices/stocks Yahoo daily close; yields naver 16:00 ET cut; FX/commodities close_1600_et)","published_at":"2026-12-22T21:52:56+00:00","sha256":"b43522c71e8fb3511716b7e522047cd94d9048c98ce34a53429ad261473b5cd6","snapshot":"evidence/b43522c71e8fb3511716b7e522047cd94d9048c98ce34a53429ad261473b5cd6"},{"id":"news","observed_at":"2026-12-22T22:06:18+00:00","provenance":"data/news/2026-12-22.json (CNBC, Fortune, ABC/AP, PBS, Fox Business; URLs per item)","published_at":"2026-12-22T21:36:18+00:00","sha256":"894855db6768e18fbb694f15c72d43b2cc6a96b091e60fcf86ac3df96819b161","snapshot":"evidence/894855db6768e18fbb694f15c72d43b2cc6a96b091e60fcf86ac3df96819b161"},{"id":"macro_lens","observed_at":"2026-12-22T22:06:18+00:00","provenance":"data/macro_lens.json report_date 2026-12-22 (ff_* fed funds futures rows, cb_confidence; observed_at date only)","published_at":"2026-12-22T21:52:56+00:00","sha256":"d4126188bdbcbe59c9d800b9b28332758b4dd295c5253ce83b016ba92afc71bc","snapshot":"evidence/d4126188bdbcbe59c9d800b9b28332758b4dd295c5253ce83b016ba92afc71bc"},{"id":"web_search","observed_at":"2026-12-22T22:10:00+00:00","provenance":"web search result summaries for 2026-12-22 session (CNBC, AP, The Hill, ABC, stockanalysis, unusualwhales, seekingalpha, mlq.ai, investinglive, kalkine, panews, Yahoo Finance, benzinga, marketbeat, prnewswire/Conference Board, stocktitan/ADP, fxstreet, aa.com.tr, portal.ct.gov); originals not opened (fetch blocked)","published_at":"2026-12-22T21:36:00+00:00","sha256":"5eca362344b883b59996d8d6f41b7771b1aec49a96a15b22c6477034d768fa3d","snapshot":"evidence/5eca362344b883b59996d8d6f41b7771b1aec49a96a15b22c6477034d768fa3d"}],"type":"cycle","unresolved":[{"hypothesis_id":"us-2026-12-17-claims-cyber-distortion","reason":"시험 창(12/23 13:30Z~12/24 15:00Z) 전이다. 12/19주 청구는 12/24(목) 08:30 ET 발표 예정(단일 출처), 설문 예상은 아직 없다. 코네티컷 실업보험 시스템은 12/22 재가동 예정이었으나 실제 복구 여부는 확인하지 못했다. 12/18 중간 기록 이후 판정에 영향을 줄 새 증거가 없어 리뷰를 추가하지 않는다."}]}

Codex proposed macro book (review target):
{
  "report_date": "2026-12-22",
  "horizon": "3-6개월",
  "regime": {
    "growth": 0,
    "inflation": 1,
    "since": "2026-11-10",
    "thesis": "성장 점수 -0.015로 보합이다. 고용 지표 개선을 생산·주택 부진과 소비 둔화가 상쇄했다. 가용 지표 기준 물가 점수는 +0.637로 재가속을 가리켜 비용압박 국면을 유지한다. 12월 소비자신뢰 하락과 연말 실질 소매 매출 증가는 수요에 대해 엇갈린 신호를 준다."
  },
  "policy_path": {
    "stance": "향후 6개월 동결을 기본 전망으로 유지하되 확신은 낮다.",
    "timing": "12월 9일 25bp 인상으로 4.00~4.25%. 2027년 1월 27일과 3월 17일을 포함해 6월까지 동결이 기본 전망이다. 12월 연준 전망 중간값 4.6%는 2027년 말 기준이며 인상 시점을 특정하지 않는다.",
    "prob_status": "unverified",
    "prob_note": "12월 22일 CNBC가 인용한 CME FedWatch의 1월 27일 25bp 인상 확률은 85%다. 12월 18일에 확인한 보도는 약 84~85%였다. CME 원자료에서 22일 마감 시점 값을 직접 확인하지 못했다.",
    "thesis": "12월 10일 근원 CPI 상승세 둔화로 바꾼 6개월 동결 전망을 유지한다. 가용 지표 기준 서비스 물가 압력과 낮은 실업률, 연말 실질 소매 매출 증가는 추가 인상 근거다. 다만 일자리 증가세 둔화와 실질임금 감소, 주택 거래 부진이 상반기 수요와 기업의 가격 전가를 제약할 것으로 본다. 12월 23일 실질 지출과 근원 PCE가 함께 강하면 동결 근거가 약해진다.",
    "falsifier": "12월 10일에 정한 전망 변경 기준을 유지한다. 12월 근원 CPI 전월비가 0.3% 이상이면 6개월 전망을 25bp 인상으로, 0.4% 이상이면 50bp 인상으로 바꾼다.",
    "outlook": {
      "horizon": "6개월",
      "direction": "동결",
      "change_bp": 0,
      "basis": "가용 지표 기준 10월 근원 PCE 3개월 연율 3.63%는 목표 2%를 웃돌고 11월 실업률 4.0%는 연준 장기 전망 4.2%보다 낮으며 실질 정책금리 0.83%도 중립 추정치 1.40%를 밑돌지만, 고용 증가세 둔화와 실질임금 감소, 주택 경기 위축이 상반기 수요와 가격 전가를 제약할 것으로 봐 6개월 동결을 예상한다.",
      "vs_market_bp": -57
    }
  },
  "transmission": {
    "equities": {
      "direction": 0,
      "since": "2026-08-17",
      "channel": "12월 고용 사정에 대한 소비자 평가가 악화됐지만 연말 실질 소매 매출은 늘었다. 실질임금과 주택 거래가 줄어 내구재 매출 회복이 지연될 수 있다.",
      "confirm": "ISM 제조업 확장세 강화와 산업생산 반등 또는 10년물 4.5% 하회"
    },
    "bonds": {
      "direction": 1,
      "since": "2026-12-10",
      "channel": "상반기 동결 전망이 맞으면 6월물 내재금리와 목표 범위 중간값의 격차 57bp가 줄며 중단기 국채 가격이 오를 여지가 있다. 30년물 금리는 이틀 연속 5.4%를 넘었다.",
      "confirm": "12월 근원 CPI가 전월비 0.3% 이상이면 재검토하고 30년물이 5.4%를 넘어 5거래일 머물면 장기채 전망을 낮춘다."
    },
    "fx": {
      "direction": 0,
      "since": "2026-11-10",
      "channel": "미국과 독일·일본의 2년물 금리차가 한 주간 모두 확대됐다. 미국의 인상 기대가 약해지면 달러 자산의 금리 우위도 줄어들 수 있다.",
      "confirm": "DXY 20일 -3% 이상 하락 또는 FedWatch 인하 확률 재등장 시 비우호, 1월 회의 50bp 인상 가능성이 선물에 나타나면 우호"
    },
    "energy": {
      "direction": 0,
      "since": "2026-08-17",
      "channel": "WTI 근월물 프리미엄이 한 주 전과 한 달 전보다 커졌다. 중동 수송 차질이 길어져 실제 공급이 줄어드는지가 관건이다.",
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
      "channel": "마이크론의 내년 고대역폭 메모리 물량이 이미 다 팔렸다는 보도와 다음 분기 매출 전망은 매출 증가를 뒷받침한다. 다만 생산비 상승으로 매출총이익률 개선이 제한돼 단기 주가에는 부담이다.",
      "confirm": "메모리 계약가격 상승세 둔화나 마이크론 매출총이익률 하락 시 재검토"
    },
    "ai_infra": {
      "direction": 0,
      "since": "2026-08-17",
      "channel": "장기금리 상승은 데이터센터 건설 자금조달 부담을 높인다. 수출규제 강화가 광모듈 발주에 미칠 영향은 아직 불분명하다.",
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
