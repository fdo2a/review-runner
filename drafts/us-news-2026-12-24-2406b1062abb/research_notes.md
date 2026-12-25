# research_notes — US 모닝브리프 · 보고서 거래일 2026-12-24(목, 크리스마스이브)

- 데이터 기준: 주식 2026-12-24 종가(NYSE·나스닥 13:00 ET 조기 폐장), 국채 2026-12-24 약 14:00 ET 스냅숏(채권시장 14:00 ET 조기 폐장, `yields_caption`), FX·원자재는 16:00 ET 컷이지만 DXY·WTI·브렌트·천연가스·금은 13:00 ET 마감값(`cut_caption`). 전부 `market_data.json`(collect run 51673275972-1, commit 42f92f3, complete=true, missing=[]).
- 시세·차트·장중은 커밋된 Actions 수집분을 그대로 썼다(재수집하지 않음). `yield_curve.png` 있음.
- 웹 원문 열람 불가: fool.com·finance.yahoo.com·stocktitan.net 은 이 세션에서 호스트 해석이 안 돼 WebFetch 실패. 아래 웹 출처는 모두 **검색 결과 요약**이며 원문을 열지 않았다.
- **중요 — 신규 청구 발표일**: 12월 19일 종료 주 실업수당 청구는 성탄 연휴로 하루 당겨져 **12월 23일(수) 08:30 ET**에 나왔다(financecalendar "Next Release Wednesday, 23 December 2026", Yahoo Finance·stockanalysis·Kitco 12/23 보도). 수집기는 이를 12/24 headline_releases 로 올렸고 직전 글(12/23)은 "24일 08:30 발표 예정"으로 잘못 적었다. 24일 장의 새 발표가 아니므로 본문에서 "오늘 발표"로 쓰지 말고 "23일 발표, 직전 글에 반영되지 못한 자료"로 다뤄야 한다. 23일 PCE·GDP와 같은 날 나와 금리 반응은 분리할 수 없다.

---

## ① 시황 동인 (장중 포함)

- 종가: S&P 500 7,430.93(+0.71%), 나스닥 25,187.15(+0.63%), 다우 50,539.15(+0.86%), 러셀2000 2,701.40(+0.47%). 성장(IVW) +0.82%, 가치(IVE) +0.77%. `price_context.moves`: S&P 500 band 보통(0.5배), 나스닥 미미 — 큼/매우 큼 자산 없음(DXY·USD/KRW 보통).
- 동인(보도): 23일 발표된 **미·중 무역 휴전 6개월 연장**(베선트 재무장관, 2027-07-10까지; 미국은 새 기술 무역 제한을 하지 않고 중국은 희토류 수출을 막지 않는 내용으로 보도)에 대한 안도와 산타랠리 구간 시작(24일 개장~1월 5일)이 거론됐다 — Motley Fool·UPI·Benzinga·Zacks(12/24), AP/ABC/KPBS/NBC/Al Jazeera(12/23~24). 거래는 얇았다(조기 폐장, 25일 휴장, 28일 재개). WSJ(Dow Jones 자료 인용, 검색 요약)는 S&P 500의 성탄 전 6거래일 상승이 기록상 최대라고 보도 — 수치는 원문 미확인이라 쓰지 않는다.
- 장중(`intraday.json`, 30분봉): 지수·엔비디아 모두 저점이 09:30 첫 봉, 고점은 11:00~11:30. S&P 500 시가 7,396.35 → 고점 7,436.59(11:00, 시가 대비 +0.54%) → 30분봉 종가 7,432.90. 나스닥 고점 11:00(+0.57%). 오전에 오르고 이후 고점 부근에서 횡보 — 해석을 바꿀 전환점 없음. 엔비디아 시가 140.03 → 고점 143.57(11:30, +2.53%) → 141.83로 고점 대비 일부 반납.
- 업종(XL 계열 1일): 커뮤니케이션 +1.21%, 부동산 +1.19%, 금융 +1.04%, 헬스케어 +0.96%, 에너지 +0.88%, 소재 +0.85%, 유틸리티 +0.78%, 필수소비재 +0.72%, 산업재 +0.65%, 경기소비재 +0.52%, **기술 +0.45%(최하위)**. 기술 안에서 반도체·메모리·광통신이 약했다.
- 메모리/AI 인프라 종가(1일): 마이크론 760.19(-1.41%), 웨스턴디지털 359.77(-0.79%), 시게이트 601.03(-0.84%), 엔비디아 141.83(+0.72%); 마벨 160.61(-2.41%), 코히런트 257.40(-1.65%), 루멘텀 632.33(-1.81%), GE 버노바 813.74(-0.13%), 버티브 185.55(-0.76%). 서울(24일) 삼성전자 183,700(+1.60%), SK하이닉스 1,178,000(+0.08%).
- **장 마감 뒤 뉴스(24일 시세에 반영 안 됨)**: CBS News(12/24 13:32 ET)는 트럼프 대통령이 NBC 전화 인터뷰에서 수출통제 현대화 법안에 거부권을 쓰지 않고 서명하겠다고 말했다고 보도(`news/2026-12-24.json`). 현물 마감 13:00 ET 뒤라 첫 정규장 반응은 28일(월). 앞서 대통령은 대중 제한을 블랙웰·차세대 최상위 칩으로 한정해야 한다고 주장해 왔다(같은 보도). 23일 AP 보도 시점엔 "서명 미정", 중국은 보복을 시사.
- 기타 뉴스(`news/2026-12-24.json`): 싱가포르, 엔비디아 칩 중국 밀수출 의혹 메가스피드 28일 기소 예정(CBS); 샘 올트먼 AI 감독기관 신설 촉구(Guardian); 소매업체 비용 절감으로 연말 가격 동결(ABC/AP); NRF 연말 매출 1조 달러 상회 전망, 소득 증가 < 지출 증가로 저축 소폭 감소(NPR); 유로 반등·달러 약세는 연말 차익 실현 달러 매도와 에너지 가격 하락으로 설명(Investing.com 칼럼).

## ② 채권·금리 맥락

- 정본(약 14:00 ET 스냅숏, naver): 2년 4.856%(-0.5bp), 5년 4.864%(+0.2bp), 10년 5.030%(+1.0bp), 30년 5.434%(+1.9bp). 1주 전(12/17 16:00 ET): 4.817/4.831/4.995/5.379 → 주간 +3.9/+3.3/+3.5/+5.5bp. 2s10s 17.4bp(동일 기준일), 5s30s 57.0bp. 커브는 소폭 가팔라졌다(장기 상승, 2년 보합).
- 보도: CNBC(12/24) "Treasury yields are little changed as investors weigh the level of inflation and the state of the economy" — 10년 약 5.028%, 30년 약 5.424%, 2년 약 4.864%(장중 스냅숏). 채권 14:00 ET 조기 마감.
- 정책 기대(`macro_lens.json`, 12/24 관측): 1월 FOMC 뒤 내재금리 ff_post_m1 4.355%(23일 4.355%, 변화 없음), 3월 뒤 ff_post_m2 4.543%(동일), 3개월 4.44%(동일), 6개월 4.70%(23일 4.695%), ff_gap_6m 57.5bp(23일 57.0bp). 정책금리 4.00~4.25%, EFFR 4.14%(12/23). 2년−EFFR 71.6bp.
- 변동성·신용: MOVE 82.73(전일 85.05), VIX 14.82(15.68), VIX3M 18.71. 하이일드 스프레드 3.55%(12/23, 5일 -34bp), 투자등급 0.96%(12/23). 실질·기대인플레(`yield_drivers`)는 12/22~23 관측(FRED 지연) — 오늘 충격 설명에 쓰지 않는다.
- 입찰: 오늘 없음(`auctions.json` today=[]). 23일 5년 TIPS 재발행 응찰률 2.62(6회 평균 2.54).
- 해석 메모: 낮은 청구(23일)와 PCE 근원 3.4%(23일) 뒤에도 24일 단기 금리·선물이 움직이지 않았다. 얇은 거래일이라 "반응 없음"을 정보로 과대 해석하지 않는다.

## ③ 메모리/DRAM 뉴스 (둘째 글 재료)

- 마이크론 -1.41%(지수 기여 하위, `movers` g3). 24일 하루 하락의 출처 있는 원인은 찾지 못함.
- 업계 보도(검색 요약, 일부는 이번 주 초 보도): 한국 전자신문(ETNews)이 삼성전자의 4분기 D램 계약가 약 20% 인상을 보도(HBM·서버 D램 중심, 범용 D램은 10~15%라는 다른 보도) — TIKR·Yahoo·Startup Fortune 인용. TrendForce 기준 12월 DDR5 현물가 -16%, 32GB 서버 RDIMM 현물 평균 10/12 2,185달러→12/21 1,235달러(-43% 이상) 보도. 24/7 Wall St(12/24): 메모리 구매자들이 7년 장기공급계약 체결 보도, 삼성·SK하이닉스 LTA 최장 5→7년, 마이크론도 동조. 번스타인의 마이크론 하향(Market Perform, 목표가 1,300→760달러)은 12월 초 보도. 모두 회사 공시가 아닌 보도.
- 마이크론 실적 뒤 상대 약세 가설 최종 판정은 「학습·복기」 참고(지지).

## ④ AI 인프라 뉴스 (둘째 글 재료)

- 광통신 3종 -1.65~-2.41%로 지수와 반대 방향. 24일 마벨·코히런트·루멘텀·GE 버노바·버티브의 회사 뉴스는 검색에서 찾지 못함.
- 배경: 12/21~22 의회 수출통제 패키지 통과(하원 331-0), 12/22 S&P의 엔비디아 등급 AA→AA- 하향, 23일 미·중 휴전 연장(미국은 새 기술 무역 제한을 하지 않는다는 내용 보도 — 법안과 충돌 가능성, AP), 24일 장 마감 뒤 대통령 서명 의사(CBS). 마벨의 루멘텀 인수(11월 2일 발표, 주식 교환; 기업가치 1,150억 달러 보도, 2027년 말 완료 목표)는 차익거래 요인.
- 싱가포르 메가스피드 기소(28일 예정)와 미 법무부의 엔비디아 칩 우회 수출 지목(CBS) — 수출통제 집행 강화 맥락.

## ⑤ 당일 경제지표 발표

- `macro_lens.scheduled_releases` = ["claims"] 뿐. 민간 설문(ISM·S&P Global·컨퍼런스보드·ADP·뉴욕 연은) 일정 없음.
- **신규 실업수당 청구(노동부)** — 발표 23일 08:30 ET(위 머리 주의 참고). 12월 19일 종료 주 계절조정 신규 181,000건(전주 181,000건, 수정 없음), 4주 평균 184,500건(-2,500), 12월 12일 주 계속 청구 1,652,000건(-19,000; 전주 1,683,000→1,671,000 하향 수정). 출처 `econ_indicators.json`(ICSA·IC4WSA·CCSA) = 노동부 원문 일치.
- 컨센서스: 약 190,000건(Yahoo Finance "unexpectedly unchanged at 181,000", Kitco 12/23 — 검색 요약, 원문 미열람). 계속 청구 예상은 확인 못함.
- 그 밖에 24일 새 발표 없음. 30년 모기지 금리 7.21%(12/24 관측, 전주 7.15%)는 `macro_lens` 행 — 프레디맥 주간 발표 여부·발표일은 확인하지 않았다.

## ⑥ 시장 해석·FedWatch

- CME FedWatch: 1월 27일 FOMC 25bp 인상 확률 약 85%(CNBC 12/24, 검색 요약; 다른 출처 83%). 12/20 무렵 약 83%·12/16 80.4%·한 주 전 74.1%로 보도된 흐름(coinpaper 등)과 비교하면 PCE 뒤에도 비슷한 수준. FedWatch(옵션 아님, 선물 기반 확률)와 `macro_lens` ff_post_m1(선물 내재금리 4.355%, 정책 상단 4.25% 대비)은 서로 다른 측정이다 — 같은 날짜끼리만 비교.
- 해석(보도): 낮은 청구는 경제가 높은 금리를 견딜 만하다는 신호로 읽힐 수 있다는 서술(e8markets 블로그 등), 사이버 공격으로 최소 17개 주 시스템이 영향받아 신뢰성 의문(Kitco), 노동부 형사 수사 착수·복구 뒤 청구 증가 예상(QNC News). NPR(12/23) 네이션와이드 벤 에이어스: 1월 인상 전망. CNBC(12/23): 시장은 1월 25bp 인상과 3월 추가 인상 가능성을 반영.

## ⑦ 미확정 항목

- 24일 시황 기사 원문 미열람(호스트 차단) — 지수 동인은 검색 요약 수준.
- 마이크론·AMD 24일 하락의 출처 있는 원인 없음. 애플 상승 원인 없음.
- 유가 하락(WTI -1.06%, 13:00 ET) 원인 기사 없음.
- 12월 19일 주 계속 청구 컨센서스 미확인.
- 12월 26일 주 청구 발표일(30일 수 또는 31일 목) 미확정 — 새 가설 시험 창을 두 날 모두 덮게 잡았다.
- 대통령의 법안 서명 시점·중국 대응 미확인.
- S&P 500 6거래일 상승률(WSJ) 수치 미검증 — 쓰지 않는다.

## ⑧ 신규 발표 해부

### 신규 실업수당 청구 — 노동부 고용훈련국(DOL ETA), USDL26-1898-NAT
- 원문: https://www.dol.gov/ui/data.pdf — `releases/index.json` report_date 2026-12-24, status complete, claims ok:true(verified, impersonate=safari)인 `releases/claims.txt` 를 읽었다. **발표 시각은 23일 08:30 ET**(연휴로 하루 앞당김, 위 출처).
- 기준 주·헤드라인: 12월 19일 종료 주 계절조정 신규 181,000건(전주 미수정 181,000건, 0), 4주 평균 184,500건. 12월 12일 주 계절조정 피보험 실업 1,652,000건(-19,000), 전주 12,000건 하향 수정(1,683,000→1,671,000), 피보험 실업률 1.1%.
- 원문 세부(인용):
  - "The advance number of actual initial claims under state programs, unadjusted, totaled 218,957 in the week ending December 19, an increase of 10,517 (or 5.0 percent) from the previous week. The seasonal factors had expected an increase of 10,513 (or 5.0 percent)" — 계절조정 전 증가가 계절 요인 예상과 사실상 같아 계절조정 값이 그대로 181,000건.
  - 계절조정 전 계속 청구: "an increase of 70,358 (or 4.3 percent)… The seasonal factors had expected an increase of 90,219 (or 5.5 percent)" — 예상보다 덜 늘어 계절조정 계속 청구 감소.
  - 주별 속보(계절조정 전, 12/19 주 vs 전주): 캘리포니아 43,157(39,820, +3,337), 코네티컷* 4,922(2,931, +1,991), 일리노이 14,844(12,848, +1,996), 뉴저지 12,114(10,403, +1,711), 위스콘신 4,820(3,215, +1,605), 미시간 +1,575; 감소는 뉴욕 9,683(14,054, -4,371), 조지아 -2,172, 테네시 -1,429, 노스캐롤라이나 -1,336, **미시시피 0(1,179, -1,179)**. 표시: 코네티컷·메릴랜드 주 추정치(*), 캔자스·메인 노동부 추정치(**). 미시시피는 이번엔 0건 보고(표시 없음) — 속보 공백으로 본다.
  - 12월 12일 주 주별 코멘트(원문 표): 펜실베이니아 -5,277 "Fewer layoffs in transportation and warehousing, accommodations and food services, construction…", 미주리 -1,242 "Fewer layoffs in accommodation and food services, construction, and in manufacturing", 켄터키 +1,058 "Layoffs in manufacturing industry".
  - 계절조정 신규 청구 최근 궤적(천 건): 11/7 202 → 11/14 202 → 11/21 191 → 11/28 181 → 12/5 195 → 12/12 181 → 12/19 181. 1년 전 같은 주 215.
- 수정폭·특이 요인: 신규 청구 전주 미수정(접수 지연분 상향 수정 없음), 계속 청구 전주 -12,000 하향 수정. 사이버 공격(최소 17개 주, 약 40개 주 영향 보도) 아래 일부 주 추정치. 원문 주석: 속보는 지급 책임 주 기준, 전주 수치는 거주 주 기준이라 직접 비교가 어렵다.
- 접속 제한 7개 주(CT·KS·ME·MD·MS·MO·TX) 계산(스크립트 `.research-drafts/us/2026-12-24/calc.py`, 출력 calc_out.txt): 합계 18,418→20,328(+10.4%) vs 나머지 190,022→198,629(+4.5%). 미시시피 제외 6개 주 +17.9% vs 나머지 +3.9%. 미시시피·코네티컷 제외 +7.7%.
- `components` 는 비어 있음(FRED·원문 공동 확인 항목 없음): 계절조정 전 청구는 FRED ICNSA 12/12 주 208,440만 있고 원문 대조 대상 아님(not_in_text), 보험 실업률 IURSA 는 발표일 기준 미공개. 따라서 구성 항목 수치는 원문 서술로만 다룬다.
- 시장·연준 관점: 헤드라인은 2주 연속 낮지만, 계절조정 전 증가가 계절 요인 예상과 같았고 피해 주의 증가율이 나머지보다 높아 "해고가 더 줄었다"보다 "낮은 수준이 유지됐다" 정도로 읽어야 한다. 접수 차질이 풀리는 중이라는 신호와 실제 낮은 해고가 아직 구분되지 않는다. 1월 인상 확률(약 85%)을 바꾸기엔 신뢰도가 낮은 자료다.

## ⑨ 연준 이벤트 반응
- `fed/events.json` 에 fresh 이벤트 없음 — 해당 없음.

## ⑩ 민간 설문 발표
- `macro_lens.scheduled_releases` 에 ISM·S&P Global·컨퍼런스보드·ADP·뉴욕 연은 없음. `macro_lens` 의 설문 행 released_at 은 12/01(ISM 제조), 12/03(ISM 서비스), 12/16(S&P Global 속보), 12/22(컨퍼런스보드)로 24일 발표가 아니다. 선정된 발표가 없어 원문 확인 대상 없음. `calendar.json` 은 작업 공간에 없다.

## 움직인 종목의 이유 (`movers.json`, S&P 500 달러 거래대금 상위 60; |등락| ≥5% 없음)

- **g1 시스템 소프트웨어 ↑ — 마이크로소프트 +1.40%(466.63)**: 장 전 상승을 무역 휴전 연장과 23일 반도체 반등에 따른 기술주 전반 심리로 설명(Benzinga 12/24, 검색 요약; 최근 6거래일 약 +9% 언급). 회사 고유 재료는 확인 못함. 나델라 보안 발언 기사(Investing.com)는 다른 날짜로 보여 쓰지 않는다.
- **g2 하드웨어 ↑ — 애플 +0.95%(345.67)**: 확인된 재료 없음.
- **g3 반도체 ↓ — 마이크론 -1.41%(760.19), AMD -1.34%(481.10)**: 확인된 재료 없음. (24일 두 종목이 1% 넘게 내렸다는 사실 보도만 있음 — Motley Fool·UPI 등. 수출통제 법안 대기와 관련짓는 기사는 22일분이라 24일 원인으로 쓰지 않는다.)

---

## 운용 판단 브리핑

**오늘의 범위와 공백**: 무역 휴전 연장 안도로 지수 상승(S&P 500 +0.71%; 사상 최고 여부는 확인 못함, 한 보도는 약 6주 만의 최고 종가), 금리·선물 보합, 기술주 최하위·광통신/메모리 약세. 데이터 공백은 ⑦. 거래 얇음(조기 폐장)과 장 마감 뒤 서명 뉴스가 오늘 해석의 가장 큰 제약이다.

### 질문 1 — 낮은 실업수당 청구는 실제 해고 수준인가, 접수 차질인가 (가설 us-2026-12-24-claims-backlog-rebound, 신규)
- 관측: 계절조정 181,000건 2주 연속, 4주 평균 184,500건. 피해 7개 주 계절조정 전 +10.4% vs 나머지 +4.5%(코네티컷 +67.9%, 미시시피 0건 공백). 12/12 주 수정 없음. (⑧)
- 시장 기대(날짜 있음): FedWatch 1월 인상 약 85%(CNBC 12/24, 검색 요약); 1월 뒤 선물 내재금리 4.355%(12/24, 23일과 동일). 26일 주 청구 설문 예상은 없음 → 그 부분 기대는 미상.
- 우리 해석: 피해 주가 복구되며 밀린 신청이 26일 주에 잡혀 계절조정 신규가 188,000건 이상, 피해 주 증가율이 나머지보다 높다.
- 대안: 181,000건은 실제 낮은 해고이고, 피해 주의 증가는 코네티컷 한 곳·미시시피 공백의 산물. 크리스마스 주 계절 요인 왜곡도 가능.
- 촉매·기한: 노동부 12월 26일 주 속보(30일 수 또는 31일 목 08:30 ET, 일정 미확정) — 시험 창 2026-12-30T13:30Z~12-31T15:00Z.
- 지지/약화: ≥188,000 지지, ≤174,000 약화, 사이 판정 불가. 원인 지지에는 피해 7개 주 증가율 > 나머지.
- 투자 연결: 1월 인상 기대(85% 안팎)의 근거 중 노동시장 강도가 과대평가됐는지의 문제 — 단기 금리(2년물)와 금리 민감 업종의 가격 근거에 영향. 다만 청구 반등만으로 1월 인상 기대가 내려간다고 볼 근거는 없다(1월 고용보고서·CPI가 더 큰 재료). 새 거래 제안 없음, 관찰.
- 실행 제약: 연말 유동성 얇음, 자료 신뢰도 낮음.

### 질문 2 — 휴전 연장 랠리에서 뒤진 AI 공급망, 장 마감 뒤 서명 의사의 의미 (가설 us-2026-12-22-export-bill-optics-derisking 중간, us-2026-12-18-micron-margin-plateau-vs-positioning 최종)
- 관측: 지수 +0.71% 날 광통신 3종 -1.65~-2.41%, 마이크론 -1.41%. 22일 종가 대비 광통신 동일가중 +0.957% vs S&P 500 +1.542%(-0.585%p), 엔비디아 +5.114% 대비 -4.156%p. 마이크론 18일 대비 지수와의 차이 -7.502%p로 기준(-7.27%p) 통과, 저장장치 평균보다 3.975%p 낮음.
- 시장 기대: 옵션 내재 변동폭·추정치 미수집 → 미상. 서술: 휴전 연장이 "미국은 새 기술 무역 제한을 하지 않는다"는 조항을 담았다는 보도(AP)와 의회 법안이 충돌; 대통령 서명 의사는 24일 13:32 ET(마감 뒤) 보도.
- 해석: 마이크론은 사전 기준상 방향·원인(저장장치 대비) 모두 지지로 닫았지만, 이 기준은 마진 횡보와 수출통제·중국 노출을 구분하지 못한다(두 설명 같은 결과 예측). 광통신은 아직 반등 전망을 지지하지도 약화하지도 않는다; 휴전 랠리에서도 엔비디아보다 약해 "과열 종목 위험 축소 뒤 되돌림"보다는 법안 노출 재평가 쪽 관측이 쌓이는 중(중간, 판정 아님).
- 촉매·기한: 28일(월) 서명 의사에 대한 첫 정규장 반응, 서명 시점·중국 대응, 31일 16:00 ET 평가.
- 투자 연결: 반도체·광통신(AI 공급망) 테마의 가격 근거는 이번 주 약해지는 쪽 관측. 새 거래 제안 없음 — 서명 뒤 반응과 기업 공시 확인 전까지 대기.

### 이전 판단 변화 요약
- 청구 가설(12/17): 방향·원인 모두 판정 불가로 종료 → 새 가설로 승계.
- 마이크론 가설(12/18): 방향·원인 지지로 종료(원인은 "마이크론 고유 경로"까지만, 마진 대 수출통제 구분 불가).
- 광통신 가설(12/22): 열림, 중간 -0.585%p.
- 6개월 동결 전망·CPI 무효화 조건(12/10 설정, 글 서술)은 오늘 새 자료 없음 — 유지(원장 가설 아님).

### 연결 ID
- 회차 `us-2026-12-24-cycle`; 신규 `us-2026-12-24-claims-backlog-rebound`; 리뷰 `us-2026-12-24-review-claims-final`(closed), `us-2026-12-24-review-micron-final`(closed), `us-2026-12-24-review-optics-interim`(open). 미결 사유 항목 없음(열린 가설은 모두 신규 또는 리뷰로 덮임).
- 정본 입력: `market_data.json`(memory/ai_infra/indices), `data/history/market.jsonl`(12/18 종가), `macro_lens.json`(ff_*), `releases/claims.txt`, `news/2026-12-24.json`.

---

## 학습·복기

### 직전 글
- 경로 posts/2026-12-23.html(요약 파일 /home/user/ws/prev_post.html, commit 42f92f3), 날짜 2026-12-23, `data-research-cycle="us-2026-12-23-cycle"`. 그 회차 원장 기록: 후보 없음, 리뷰 us-2026-12-23-review-micron-interim·us-2026-12-23-review-optics-interim, 미결 us-2026-12-17-claims-cyber-distortion(사유: "19일 주 속보를 24일 10시까지 확인" — 실제로는 23일 08:30 ET에 이미 발표돼 있었다; 수집 시점 착오를 오늘 리뷰에 기록).

### 직전 질문별 원장 조건과 오늘 결과

1) **us-2026-12-17-claims-cyber-distortion** (등록 12/18 06:26Z, 시험 2026-12-23T13:30Z~12-24T15:00Z)
- 원장 조건: 12/19 주 계절조정 신규 속보 ≥188,000 지지, ≤174,000 약화(181,000 + 52주 평균 변동 7,135→7,000). 원인 지지: 접속 제한 7개 주 계절조정 전 증가율 > 나머지, 또는 12/12 주 181,000 상향 수정. 사이 = 판정 불가. 금리 반응은 판정에 쓰지 않음.
- 결과: 181,000(23일 13:30Z 발표, 창 안) → 방향 판정 불가. 12/12 주 수정 없음. 7개 주 +10.4% vs 나머지 +4.5%(조건 한 축 충족)지만 미시시피 0건 공백·코네티컷 추정치 편중·대조군 오염 → 원인 판정 불가. **종료**(review us-2026-12-24-review-claims-final).

2) **us-2026-12-18-micron-margin-plateau-vs-positioning** (등록 12/18 22:33Z, 시험 12/21 14:30Z~12/24 21:00Z)
- 원장 조건: 12/18→12/24 종가 MU − S&P 500 ≤ -7.27%p 지지, ≥ +7.27%p 약화(60개 4세션 창 평균 7.266%p). 원인 지지: MU < 시게이트·웨스턴디지털 동일가중. 지수 누적 |변화| ≥5%면 방향만.
- 결과: MU 806.37→760.19(-5.727%), S&P 500 7,301.33→7,430.93(+1.775%) → **-7.502%p, 방향 지지**. 저장장치 동일가중 -1.752%(STX 613.57→601.03 -2.044%, WDC 365.10→359.77 -1.460%) → MU가 3.975%p 낮아 **원인 지지**(사전 기준). 지수 |1.775%| < 5%. 한계: 마진 횡보와 수출통제·중국 노출을 가리지 못함, 동시 사건 미보정. **종료**(review us-2026-12-24-review-micron-final).
- 서술 주의: "방향은 맞혔고 원인 기준도 통과했지만, 그 기준은 마이크론 고유 요인 전반을 가릴 뿐 마진 정체만을 증명하지 않는다."

3) **us-2026-12-22-export-bill-optics-derisking** (등록 12/22 22:12Z, 시험 12/23 14:30Z~12/31 21:00Z)
- 원장 조건: 12/22→12/31 종가 광통신 동일가중 − S&P 500 ≥ +10.13%p 지지, ≤ -10.13%p 약화. 원인 지지: 광통신 > 엔비디아, 세 회사 법안 영향 공시·가이던스 하향 없음. 지수 |누적| ≥5%면 방향만.
- 중간(24일): 출발 종가 마벨 161.53·코히런트 248.63·루멘텀 632.87, S&P 500 7,318.07, 엔비디아 134.93(22일 발행 당시 보존값 — 이력 파일의 22일 행은 21일 값과 같아 쓰지 않음). 24일 160.61·257.40·632.33 → 개별 -0.570%·+3.527%·-0.085%, 동일가중 +0.957%; S&P 500 +1.542% → **-0.585%p**; 엔비디아 141.83(+5.114%) 대비 -4.156%p. 열림(review us-2026-12-24-review-optics-interim).

### 오늘의 계산 (재현 가능)
- 명령: `cd site && python3 .research-drafts/us/2026-12-24/calc.py` (입력 data/history/market.jsonl 12/18·12/24 행; 광통신 출발값은 12/22 발행 보존 종가 하드코딩; 주별 청구는 releases/claims.txt 표 값 하드코딩). 출력 calc_out.txt.
- 수식: 단순수익률 (종료/시작 − 1)×100, 차이 = 대상 − 비교(%p). 청구 증가율 = (속보/전주 − 1)×100.
- 결과: MU −5.727%, S&P 500 +1.775%(12/18→12/24), 차이 −7.502%p; 저장장치 동일가중 −1.752%, MU − 저장장치 −3.975%p. 광통신 동일가중 +0.957%, S&P 500 +1.542%(12/22 보존값 7,318.07→7,430.93), 차이 −0.585%p, 엔비디아 대비 −4.156%p. 7개 주 +10.4% vs 나머지 +4.5%; 미시시피 제외 +17.9% vs +3.9%; 코네티컷·미시시피 제외 +7.7%.
- 새 가설 기준폭: `python3 .research-drafts/us/2026-12-24/claims_thr.py <claims.txt>` → 최근 52주(2025-12-27~2026-12-19) 계절조정 신규 청구 주간 변화 절댓값 평균 6.962천 건(중앙값 5.5천) → 7,000 → 지지 ≥188,000, 약화 ≤174,000.
- 날짜 정합: 주식은 모두 미국 정규장 종가(24일은 13:00 ET 조기 폐장), 청구는 같은 발표 안의 속보 대 전주 열(지급 책임 주 대 거주 주 기준 차이 — 원문 주석).

### 다음 시험
- **us-2026-12-24-claims-backlog-rebound**: 노동부 12월 26일 주 계절조정 신규 청구 속보(발표 30일 또는 31일 08:30 ET, 미확정). ≥188,000 지지 / ≤174,000 약화; 원인은 7개 주 계절조정 전 증가율 > 나머지(누락 주는 제외 비교 병기). 창 2026-12-30T13:30Z~2026-12-31T15:00Z.
- **us-2026-12-22-export-bill-optics-derisking**: 31일 16:00 ET 종가 평가, 28일 서명 의사 첫 반응·서명 여부·중국 대응·세 회사 공시 확인.

## 출처 (검색 결과 요약, 원문 미열람)
- 미 노동부 원문 https://www.dol.gov/ui/data.pdf (releases/claims.txt, 열람)
- financecalendar https://www.financecalendar.com/weekly-jobless-claims/ ; Yahoo Finance https://finance.yahoo.com/economy/articles/us-weekly-jobless-claims-unexpectedly-151835892.html ; stockanalysis https://stockanalysis.com/news/jobless-claims-december-23-2026/ ; Kitco https://www.kitco.com/news/article/2026-12-23/precious-metals-recover-wall-street-rallies-investors-weigh-mixed-us ; QNC News https://qncnews.com/2026/12/24/us-jobless-claims-hold-steady-at-181000-at-lowest-levels-since-1969/
- Motley Fool https://fool.com/coverage/stock-market-today/2026/12/24/stock-market-today-dec-24-stocks-keep-climbing-as-easing-trade-tensions-fuel-a-santa-claus-rally ; UPI https://www.upi.com/Top_News/US/2026/12/24/asian-stock-markets-santa-claus-rally/9811798140122 ; Benzinga https://www.benzinga.com/markets/equities/26/12/64436387/stock-market-today-sp500-best-seven-day-run-since-april-2025-bitcoin-santa-rally ; Zacks https://www.zacks.com/stock/news/3050074/stock-market-news-for-dec-24-2026
- AP/ABC https://abcnews.com/US/wireStory/trump-administration-us-china-agreed-extend-trade-truce-139154848 ; NBC https://www.nbcnews.com/business/economy/us-china-extend-trade-truce-6-months-surprise-announcement-rcna616200 ; Al Jazeera https://www.aljazeera.com/economy/2026/12/24/us-and-china-extend-trade-truce-by-6-months-trump-administration-says
- CBS News https://www.cbsnews.com/news/trump-says-he-will-sign-export-controls-bill-into-law/ ; https://www.cbsnews.com/news/megaspeed-criminal-charges-singapore-chip-smuggling-probe/
- CNBC https://www.cnbc.com/2026/12/24/us-treasury-yields-holiday-week.html
- Benzinga(MSFT) https://www.benzinga.com/trading-ideas/movers/26/12/64428251/whats-going-on-with-microsoft-stock-thursday-6
- TIKR https://www.tikr.com/blog/samsung-reportedly-lifted-q4-dram-contract-prices-about-20-bernsteins-memory-peak-call-looks-early ; Startup Fortune https://startupfortune.com/ddr5-spot-prices-are-falling-but-cheaper-ram-in-2027-is-still-no-sure-thing/ ; 24/7 Wall St https://247wallst.com/investing/2026/12/24/memory-buyers-are-reportedly-signing-7-year-deals-and-micron-stock-is-still-36-off-its-high/
- coinpaper https://coinpaper.com/40925/markets-price-in-an-83-chance-of-a-january-fed-rate-hike-what-s-driving-it ; NPR https://www.npr.org/2026/12/23/nx-s1-6089989/despite-higher-inflation-than-expected-experts-say-economy-is-growing-at-healthy-clip
