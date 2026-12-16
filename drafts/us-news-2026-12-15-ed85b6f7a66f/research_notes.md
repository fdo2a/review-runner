검토 참고용 원자료 위치
- data/market_data.json commodities.WTI.contract CLF27.NYM (1월), commodities.Brent.contract BZH27.NYM (3월). 두 계약의 basis는 close_1600_et, cut_et는 16:00, last는 각각 75.84와 81.64이다. 월물 코드 F는 1월, H는 3월이다. 동인 3에 인용한 브렌트 2월물 결제가는 다른 계약의 다른 시점 가격이다.
- data/macro_lens.json payroll_3m 직전 +333K, 최근 +141K. GDPNow는 전망이고 직전 분기 GDP는 실적이다.
수동 복구 때 대조한 이전 발행 자료와 같은 시점의 근거
- posts/2026-12-14.html 첫 문단. 커뮤니케이션서비스 -1.92%, 기술 -1.85%. 연준 문단. 12월 7일 보도된 인상 확률 64.8%, 14일 보도 80% 초과. posts/2026-12-10.html과 비교한 10일 CPI 이후 수치는 보도된 약 80%. 일별 같은 시각 비교가 아니다.
- posts/2026-12-09.html 첫 문단. SEP 2027년 말 정책금리 중간값 9월 4.1%, 12월 4.6%.
- market_data.json session.futures.contracts.ES의 low, low_t, high, high_t에는 각각 7038.75, 16:00, 7126, 02:00이 있다.
- 생산자물가의 두 근원 지표에서 무역서비스 제외 여부에 유의한다. 전월 수치는 BLS의 식품·에너지·무역서비스 제외 지수에만 썼다.

# research_notes — US 모닝브리프 2026-12-15(화) 세션

- 보고서 거래일: 2026-12-15. 시세 정본: 워크스페이스 `market_data.json`·`intraday.json`·`movers.json`·`macro_lens.json`(Actions run 49656368748-1, commit 14e98743, complete=true). 재수집하지 않았다.
- 데이터 기준일: 주식·섹터·종목 2026-12-15 일간 종가(Yahoo). 국채 2026-12-15 16:00 ET 컷(naver/레피니티브, stamp 15:59, `cut_1600_et`). 환율·원자재 16:00 ET 컷(`close_1600_et`). FRED 금리 대조값은 12/14(T-1). 연방기금 선물 `observed_at` 2026-12-15(날짜만).
- `yield_curve.png`는 수집본 그대로다(오늘 vs 1주 전 12/08, 전 만기 같은 원천).
- 리서치 한계: **WebFetch가 네트워크 정책으로 막혀(fool.com·qz.com·upi.com 해석 실패) 기사 원문을 하나도 열지 못했다.** 아래 뉴스·해석은 전부 검색 엔진 요약에서 왔고, 출처명은 요약이 가리킨 매체다. 숫자는 정본 파일 값을 우선하고, 웹 숫자는 보도 수치로만 표시한다.
- 연구 원장: cycle `us-2026-12-15-daily-cycle`(아래 「학습·복기」).

---

## ① 시황 동인 (장중 스윙 포함)

**결론: 지수는 시가 부근 고점에서 장 마감 직전 저점까지 한 방향으로 밀렸다. 근원 PPI가 예상보다 높게 나와 1월 인상 기대가 유지된 가운데 엔비디아 중국 출하 중단 보도와 에너지 약세가 지수를 끌어내렸고, 오라클 급등(+9.86%)은 지수를 받치지 못했다.**

- 정본 종가: S&P 500 6,893.46(-1.305%), 나스닥 23,106.43(-0.868%), 다우 47,713.51(-1.621%), 러셀 2000 2,585.55(-1.337%). 성장(IVW) -1.270% vs 가치(IVE) -1.945%. 11개 섹터 모두 하락: 에너지 -2.265%, 소재 -2.240%, 산업재 -1.825%, 금융 -1.584%, 경기소비재 -1.533%, 헬스케어 -1.407%, 필수소비재 -1.291%, 기술 -0.777%, 커뮤니케이션 -0.772%, 유틸리티 -0.617%, 부동산 -0.069%.
- `moves.band`: S&P 500 보통(-0.98배), 러셀 보통, 나스닥 미미, VIX 미미(+0.79pt, `macro_lens` VIX 25.4, 2년 백분위 92.1), **USD/KRW 큼(+1.231%, 2.1배)**, WTI 보통, 금 보통. → `data-cause` 대상은 USD/KRW뿐이다(아래 ⑦: 원인 미확인).
- 장중(intraday.json, 30분봉): S&P 500 시가 7,019.08 → 고점 09:30(시가 대비 +0.09%) → 저점 15:30(시가 대비 -1.79%) → 종가 6,893.76. 나스닥·러셀·엔비디아도 09:30 고점, 15:30 저점의 같은 모양이라 장중 반등 전환점은 없다. WTI 저점 13:30(시가 대비 -2.90%), 금 저점 09:00 → 고점 13:00(시가 대비 +0.66%).
- 보도(검색 요약): 다우는 11:18 ET 약 -1%(48,040 부근, 2025년 말 종가 48,063.29 바로 아래), 13:22 ET 47,933.75(-1.17%)였고, 5거래일 연속 하락으로 2026년 들어 처음 연초 대비 마이너스로 마감했다고 보도된다(Star-Advertiser/AP, UPI, eurasiabusinessnews). 장 마감 요약들은 「오라클의 상승이 끈끈한 물가 지표를 이기지 못했다」고 정리했다(Motley Fool 제목).
- 동인 1 — **PPI 근원 상회**: 11월 최종수요 PPI -0.1%는 다우존스 설문(-0.1%)과 같았지만, 식품·에너지 제외 근원 +0.4%가 예상 0.2%의 두 배였다(CNBC, ING). 1월 인상 확률 약 82.7~83%로 보도(장 마감 요약, 출처 매체 불명확).
- 동인 2 — **엔비디아 중국 출하 중단 보도**: 로이터(소식통 2명)는 엔비디아가 중국 고객에게 미국 규정상 판매 가능한 AI 칩 4종(L20, RTX Pro 5000, RTX Pro 6000D, RTX Pro 5500) 출하를 멈춘다고 통보했고 12월 소량 RTX Pro 5500 출하도 취소했다고 보도했다(Yahoo Finance·Benzinga·coinpaper 요약). 회사 설명은 없다. 엔비디아는 2026년 최저 종가, 장중 2025년 5월 이후 최저(보도). 같은 날 CBS는 스트라이더 테크놀로지스 보고서를 인용해 중국 군 관련 기관이 2023년 6월~2026년 9월 304건 조달에서 엔비디아 장비를 찾았고 64건이 수출 규제 대상이었다고 보도했다(뉴스 수집본).
- 동인 3 — **유가 4개월 최저**: WTI 1월물 76.08달러(-1.9%), 브렌트 2월물 83.17달러(-1.9%) 결제, 8월 초 이후 최저(로이터 via investing.com, fxstreet). 2027년 재고 증가·공급 과잉과 수요 둔화 우려가 이란의 미 군함 공격 명령 보도를 압도했다고 보도된다. 정본 16:00 ET 컷: WTI 75.84(-2.028%), 브렌트 81.64(-1.946%) — 결제가와 기준이 다르다(캡션 규칙).
- 상쇄 요인 — **오라클 +9.86%**(정본 movers): 전일 장 마감 뒤 실적(매출 221억 달러, OCI +146% 100억 달러, 클라우드 +80%), 구글·메타 등과 420억 달러 신규 OCI 계약, 자금 확보 명확성 보도로 S&P 500 최고 상승 종목이 됐다(CNBC 12/14, finexus, chartmill 요약). 반면 잉여현금흐름 -244억 달러, RPO 6,380억 달러(직전 분기 대비 방향은 출처마다 다름)는 우려로 남았다(Motley Fool 「왜 더 안 오르나」).
- 해외: 아시아(닛케이 -0.83%, 항셍 -0.92%, 상해 -0.14%)와 유럽(DAX -0.85%, FTSE100 -1.42%, 유로스톡스50 -1.10%)도 약했다(`session.global_close`).
- 기타: 테슬라 +1.0%(EU 회원국 표결로 보조 운전 시스템 승인, CNBC 수집본), 화이자 2027년 가이던스 하회(EPS 2.70~2.90달러 vs 컨센서스 2.95달러, CNBC 수집본) — 헬스케어 약세의 재료 중 하나로 보도.

## ② 채권·금리 맥락

**결론: 단기물이 안전자산 수요로 내렸고 30년물은 그대로여서 곡선이 가팔라졌다. 근원 PPI 상회에도 연방기금 선물의 1월 경로는 거의 움직이지 않았다 — 2년물 하락은 정책 경로 완화로 읽을 근거가 없다.**

- 16:00 ET 컷(정본): 2년 4.681%(-3.8bp), 5년 4.662%(-2.7bp), 10년 4.831%(-1.8bp), 30년 5.233%(0.0bp). 1주 전(12/08) 대비 2년 -14.5bp, 5년 -19.9bp, 10년 -18.9bp, 30년 -15.1bp. 2s10s 15.0bp(전일 13.0bp), 5s30s 57.1bp. 2s30s 55.2bp(전일 51.4bp; calc_out).
- 연방기금 선물(`macro_lens`, 12/15 관측): 1월 27일 회의 뒤 내재 금리 4.345%(12/14 4.35%, 1주 +2.5bp), 목표 범위 중간(4.125%) 대비 +22.0bp. 3월 17일 회의 뒤 4.511%(+38.6bp). 6개월 뒤 월물 4.615%(+49.0bp, 1주 -5bp). 2년물 − 실효금리 54.1bp. MOVE 92.6(전일 92.36).
- 보도: 블룸버그 「Short-Term Treasuries Advance as S&P 500 Slide Spurs Haven Bids」 — PPI 직후 국채가 약세였다가 S&P 500이 최대 0.8% 밀리면서 2~5년물이 약 3bp 내렸다(검색 요약). 스왑은 1월 약 22bp, 1·3월 합계 약 40bp 인상을 반영(bloomingbit 요약 — 정본 선물 +22.0bp/+38.6bp와 대체로 일치). fxstreet: 근원 PPI 전년비 4.9%(10월 수정 4.7%), 1월 인상 확률 81.5~82% 언급.
- ING THINK: 근원 PPI +0.4%(10월 0%로 하향 수정이라고 ING가 서술), AI 관련 전자부품 +12.3%, 근원 PCE(12/23 발표)가 0.2%와 0.3% 경계. 1월 인상 예상, 에너지 반등이 없으면 3월 동결 전망(뉴스 수집본 요약). *BLS 원문 표 A의 「식품·에너지·무역서비스 제외」 10월 값은 0.4%로, ING가 말한 「10월 0%」는 다른 근원 정의(식품·에너지 제외)로 보인다 — 원문 표에 그 시리즈가 없어 대조 못함.*
- 30년물이 보합인 이유는 확인된 보도가 없다(블룸버그 요약은 30년 +1bp 5.24%로 다른 시각 값). 기간프리미엄·공급 해석은 근거 없음.
- 내일 일정: 11월 소매판매·산업생산 12/16 08:30 ET. 보도상 예상(미리보기 사이트, 설문 원문 아님): 소매판매 전월비 0.0%(10월 +0.2%), 통제그룹 +0.6%(regardsofwallstreet, marketintellabs 요약).

## ③ 메모리/DRAM 뉴스 (둘째 글 재료)

- 정본: 마이크론 743.26달러 +0.488%, 웨스턴디지털 -0.694%, 시게이트 -2.857%, 삼성전자 -2.165%, SK하이닉스 -3.023%(서울 12/15 종가). 반도체·AI 하드웨어 유닛 3개월 상대 -16.47%p(25개 중 24위), 5세션 +5.14%p.
- 마이크론 실적 12/17 예정(Yahoo·24/7 Wall St 요약; 시각은 장 마감 뒤로 원장에 기록돼 있다). 직전 가이던스 615억 달러(직전 보고 대비 +13%, 보도). 선행 P/E 4배 미만(tokenpost, fool 12/1).
- 3개월 낙폭: 샌디스크 -51.7%, 시게이트 -25.6%, 웨스턴디지털 -23.6%(yahoo 요약). 12/7 번스타인의 메모리 가격 고점 근접 의견이 하락 계기로 거론. YMTC 우한 신규 4개 공장 계획 보도로 NAND 공급 과잉 우려(24/7 Wall St 12/14).
- 같은 날 샌디스크는 S&P 500 거래 상위(chartmill), 등락 원인 보도 확인 못함.
- 12/15 시게이트 하락 원인 보도 없음 — 확인된 재료 없음.

## ④ AI 인프라 뉴스 (둘째 글 재료)

- 정본: 마벨 +1.119%, 코히런트 -0.369%, 루멘텀 +1.779%, GE 버노바 +0.367%, 버티브 -1.384%.
- 오라클: 구글·메타 등과 420억 달러 신규 OCI 계약, FY27 설비투자 900억~950억 달러 유지, FCF -244억 달러(CNBC·phemex 요약). 자금 확보 명확성 보도(finexus). → 하이퍼스케일 쪽 AI 수요는 견조하다는 정보.
- 엔비디아: 중국 출하 중단(①). 12/17 하워드 루트닉 상무장관 상원 은행위 증언 예정(엔비디아·수출통제; 보도). 상원 은행위 4명이 수출 제한 강화 요구.
- 마벨: BofA 매수 상향(목표 200달러, 12/14 보도), 루멘텀 인수(주당 마벨 4.5주, 11/2 발표) 희석 우려. 코히런트도 BofA 매수 상향. GE 버노바: 씨티 매수 상향(12/14, 가스터빈 수주잔고 약 2,000억 달러 보도). 버티브 12/15 재료 확인 못함.
- 정책: 오픈AI 올트먼·브록먼 12/16 워싱턴에서 의무적 안전 기준·연방 AI 기관 신설 제안 예정(CNBC 수집본). 트럼프·시진핑 12/15(화) 비공개 만찬, 1월 10일 만료 무역 휴전 연장 언급(중국 미확인), 첨단 AI 칩 이견 지속(알자지라 수집본).

## 움직인 종목의 이유 (movers.json, 등락률은 파일 값이 정본)

- **g1 반도체 하락 — 엔비디아(NVDA) -3.56%**: 로이터 보도 — 중국 고객에게 수출 허용 AI 칩 4종 출하 중단 통보, 12월 RTX Pro 5500 소량 출하 취소(Yahoo Finance 「Nvidia reportedly pauses AI chip shipments to China」, Benzinga, coinpaper). 회사 설명 없음.
- **g2 하드웨어 하락 — 애플(AAPL) -1.50%**: 5거래일 연속 하락(12/8 354.05달러 이후 약 -7.5%, kotakneo). 대법원이 마시모 특허 수입 금지 관련 애플의 상고를 받지 않았고, 애플워치 AI 기능 2개 출시를 미뤘다는 보도(24/7 Wall St 12/15). 메모리 원가·금리 인상 부담 언급(journalarta). 원인의 경중은 보도로 가리기 어렵다.
- **g3 응용 소프트웨어 상승 — 오라클(ORCL) +9.86%**: 12/14 장 마감 뒤 2분기(FY27) 실적 상회와 구글·메타 등 420억 달러 신규 계약, 자금 확보 명확성(CNBC 12/14, finexus, Motley Fool). 11/23 이후 최대 상승률(Motley Fool 요약).
- **g4 자동차 상승 — 테슬라(TSLA) +1.00%**: EU 회원국 다수가 보조 운전 시스템 사용을 승인하는 표결, 1월 네덜란드 형식승인 예정(CNBC 수집본; 장 초반 약 +4%에서 상승폭 축소).

## ⑤ 당일 경제지표 발표

`macro_lens.scheduled_releases` = ["ppi"]. 민간 설문(ISM·S&P Global·컨퍼런스보드·ADP·뉴욕 연은) 예정 없음 → ⑩ 생략.

| 지표 | 기준월 | 실제 | 직전 | 컨센서스(확인 출처) | 발표 |
|---|---|---|---|---|---|
| PPI 최종수요 전월비 | 2026-11 | -0.13%(FRED PPIFIS 계산, 원문 -0.1%) | +0.09%(FRED; 원문 10월 +0.1%) | -0.1%(다우존스 설문, CNBC 보도) / 미리보기 사이트 -0.2%(12/14 수집) | 2026-12-15 08:30 ET, BLS |
| PPI 식품·에너지·무역서비스 제외 전월비 | 2026-11 | +0.4%(원문·FRED 일치, components) | +0.4%(원문 10월) | 미확인 | 〃 |
| PPI 근원(식품·에너지 제외) 전월비 | 2026-11 | +0.4%(보도) | 0%로 하향 수정(ING 서술) | 0.2%(CNBC·ING·fxstreet 보도) | 〃 |
| PPI 최종수요 전년비(원계열) | 2026-11 | 5.7%(원문) | 6.3%(원문 표 A, 10월) | 6.0%(다우존스 설문, CNBC 보도) | 〃 |

*근원(식품·에너지 제외) 시리즈는 BLS 원문 요약 문단·표 A에 없다. 보도 수치로만 쓴다.*

## ⑥ 시장 해석·FedWatch

- CME FedWatch 1월 27일 +25bp 확률: 약 82.7%(장 마감 요약, 매체 불명), 81.5~82%(fxstreet 등). 12/14 보도값(80% 넘음, CNBC)과 관측 시각이 맞지 않아 하루 변화로 비교하지 않는다. 정본 선물(1월 회의 뒤 +22.0bp, 25bp의 약 88%에 해당하는 거리)은 FedWatch와 다른 측정이라 같은 숫자로 섞지 않는다.
- 해석(보도): 근원 PPI 상회가 매파를 달래지 못한다(ING), 핫한 근원 물가가 인상 베팅을 강화하고 달러지수 상승(fxstreet 12/16 아시아 시간). 반면 정본 달러지수 16:00 ET 컷은 -0.117%로 미국장 마감 기준 달러 강세는 없었다.
- 연준 인사: 뉴욕 연은 윌리엄스의 「추가 인상 필요」 발언이 요약에 있으나 발언 날짜 미확인 → 쓰지 않는다.
- 연준 이벤트: `fed/events.json`에 fresh·tier 1 이벤트 없음 → ⑨ 생략.

## ⑦ 미확정 항목

1. **USD/KRW +1.231%(band 큼)의 원인** — 검색 결과에 12/15 원화 관련 보도가 없다. 16:00 ET 컷이 서울 장(12/16 오전)과 겹치는지 시점도 확인 못함. 원인 서술 금지, 「확인된 재료 없음」.
2. 30년물 보합(0.0bp)의 원인 — 보도 없음.
3. 시게이트 -2.86%, 버티브 -1.38% 종목 원인 — 보도 없음.
4. 소매판매 컨센서스 — 미리보기 사이트 요약뿐(설문 원문 미확인).
5. FedWatch 수치 — 관측 시각 불명, 매체 원문 미열람.
6. 근원 PPI(식품·에너지 제외) 10월 수정치 — ING 서술(0%)과 fxstreet(전년비 4.7%로 수정)만 있고 BLS 원문 미대조.
7. 오라클 RPO의 직전 분기 대비 방향 — 출처마다 다름.
8. 기사 원문 전부 미열람(WebFetch 차단).

## ⑧ 신규 발표 해부

### 생산자물가지수(PPI) 2026년 11월 — BLS, 2026-12-15 08:30 ET
- 원문: https://www.bls.gov/news.release/ppi.nr0.htm (검증 사본 `releases/ppi.txt`, index `ok:true`, `verified`, status complete). **원문 도달.**
- 헤드라인: 최종수요 전월비 -0.1%(10월 +0.1%, 9월 +1.4%), 원계열 전년비 +5.7%. 식품·에너지·무역서비스 제외 +0.4%(10월과 같음), 전년비 +4.9%.
- 원문 세부(인용):
  - 「The November decline in final demand prices is attributable to a 1.4-percent decrease in the index for final demand goods. In contrast, prices for final demand services moved up 0.5 percent.」
  - 「Over 80 percent of the November decrease in the index for final demand goods can be traced to prices for gasoline, which fell 15.6 percent.」 최종수요 에너지 -6.8%, 식품 -0.8%, 식품·에너지 제외 상품 +0.4%.
  - 「Nearly half of the broad-based increase [in services] is attributable to a 0.8-percent advance in margins for final demand trade services.」 운송·창고 +0.9%, 무역·운송 제외 서비스 +0.3%. 서비스 증가의 40% 이상이 연료·윤활유 소매 마진(+27.4%)에서 나왔다.
  - 「prices for printed circuit assemblies, boards, modules, and modems rose 31.2 percent」 — AI 투자 관련 부품 가격 급등(중간수요 가공재에서도 같은 항목 +31.2%).
  - 중간수요 서비스 +1.0%, 전년비 +7.5%로 「the largest 12-month increase since jumping 7.9 percent in May 2022」. 대출 서비스 +5.4%가 그 증가의 20%.
- 수정: 7~10월 수치가 지연 응답·정정으로 수정됐다는 각주(표 A). 10월 최종수요는 +0.1%로 표기(FRED 직전치 +0.09%와 일치).
- 표 A 6개월 궤적(최종수요 전월비): 6월 -0.1, 7월 0.2, 8월 0.4, 9월 1.4, 10월 0.1, 11월 -0.1. 식품·에너지·무역 제외: 0.2, 0.5, 0.3, 0.5, 0.4, 0.4 — 근원 쪽은 6개월 내내 0.2~0.5% 범위로 둔화 신호가 없다.
- `components` 교차 확인: 식품·에너지·무역서비스 제외 +0.4%(FRED 0.356 반올림 = 원문 0.4). `anatomy_status: partial`(components_short) — 다른 구성 항목은 FRED·원문 교차 확인이 안 된 것이라 원문 서술로만 다룬다.
- 시장·연준 의미: 헤드라인 하락은 휘발유 한 품목이 거의 다 만들었고, 서비스(+0.5%)와 근원(+0.4%)은 오르는 구성이다. 유가 하락이 상품 물가를 끌어내려도 서비스·마진 쪽 압력이 남아 있어 1월 인상 기대를 낮출 재료가 되지 못했다 — 정본 선물 1월 경로가 거의 그대로(4.35%→4.345%)인 것과 맞는다. 다만 무역 마진은 유가 급락 시 일시적으로 벌어지는 항목(연료 소매 마진 +27.4%)이라, 근원 상회의 상당 부분이 에너지 가격 급락의 부산물일 수 있다 — 이 해석은 원문이 직접 말하지 않는 우리 판단이다.

---

## 운용 판단 브리핑

**오늘의 폭넓은 기록**: S&P 500 -1.305%, 11개 섹터 전부 하락, 시가 고점·마감 직전 저점의 일방향 하락. 에너지(-2.27%)가 최약, 오라클(+9.86%)이 최강. 2년물 -3.8bp, 30년물 보합으로 곡선 가팔라짐. 유가 4개월 최저, 금 +1.11%. 시장 국면은 단기 약세 21거래일째(fund_board, 가격 기준). 데이터 공백: USD/KRW 큰 움직임의 원인, 원문 미열람.

### 핵심 질문 1 — AI 하드웨어: 엔비디아의 고유 약세는 보증 부담인가, 중국 출하 중단인가

- 관측: 엔비디아 -3.559%(12/14 종가 123.62 → 119.22달러), S&P 500 대비 -2.255%p. 공급망 8종 같은 비중 -0.194%, 오라클 +9.86%. 이틀 누적으로 엔비디아만 뒤처진다.
- 기대(날짜 있음): 가격에 무엇이 들어 있는지 잴 시장 지표(옵션 등)가 없다 — **기대 격차 모름**. 서술은 「AI 고객사 자금조달 우려 완화」(오라클 420억 달러 계약·자금 확보 보도, 12/14~15)와 「엔비디아 고유 악재」(12/14 10-Q 보증·용량 매입, 12/15 중국 출하 중단 로이터 보도)로 갈린다.
- 해석: 12/14 원장 가설(`us-2026-12-14-nvidia-guarantor-financing-risk`)의 방향 조건(엔비디아−S&P 500 ≤ -4.78%p, 8종이 엔비디아보다 높음)은 첫날 절반쯤 왔다(-2.255%p). 그러나 오늘의 고유 재료는 보증이 아니라 **중국 출하 중단**이다. 오라클이 급등한 날 엔비디아가 내린 것은 「고객사 자금조달 위험이 엔비디아로 옮겨 간다」는 설명보다 「중국 매출 경로의 별개 충격」 쪽에 더 맞는다 — 고객 자금 우려가 완화된 날에도 엔비디아는 내렸기 때문이다.
- 대안: 고베타 기술주 위험회피 매도의 연장(나스닥 -0.87%로 S&P보다 덜 내렸다는 점은 이 설명에 불리).
- 구분 증거·촉매: 12/17 루트닉 상원 은행위 증언(수출통제), 엔비디아의 출하 중단 공식 설명 여부, 엔스케일 브리지론 보증 합의 보도 여부, 12/17 마이크론 실적, 12/18 분기 만기. 결론일 12/18 16:00 ET.
- 투자 관련성: 반도체·AI 하드웨어 테마(3개월 상대 -16.47%p, 24위)의 가격 근거는 엔비디아 고유 악재 둘이 겹치며 약해졌다. 공급망 8종은 상대적으로 버텼다. 엔비디아 대 공급망 상대가치는 바스켓 구성·차입 비용·옵션 자료가 없어 표현할 수 없다(제약 명시). 새 아이디어 없음 — 관찰.

### 핵심 질문 2 — 금리: 근원 PPI 상회 속 2년물 하락은 정책 경로인가 안전자산 수요인가

- 관측: 2년물 4.681%(-3.8bp), 1월 회의 뒤 내재 금리 4.345%(전일 4.35%), 6개월 뒤 월물 4.615%(+49bp, 1주 -5bp). 곡선 가팔라짐(2s10s 13→15bp, 30년 보합).
- 기대: 설문 컨센서스 — 헤드라인 PPI -0.1%(다우존스, 부합), 근원 0.2%(실제 0.4%, 상회). 시장 가격 — 선물 1월 +22.0bp, FedWatch 약 82~83%(보도, 시각 불명).
- 해석: 단기물 강세는 블룸버그 보도대로 주가 하락기의 안전자산 수요다. 근원 상회에도 1월 경로가 그대로였다는 것은, 시장이 이미 1월 인상을 거의 다 반영해 PPI가 경로를 더 올리지 못했다는 뜻으로 본다. 12/10 원장 가설(`us-2026-12-10-ppi-retail-vs-front-loaded-path`)은 2년물 방향 조건(4.674% 이하)에 0.7bp 남았지만, 메커니즘 조건(1월 내재 4.27% 이하)과는 7.5bp 떨어져 있다.
- 대안: PPI 헤드라인의 에너지 하락(휘발유 -15.6%)이 향후 PCE 상품 물가를 낮춰 3월 이후 경로를 조금씩 낮추는 중(6개월 뒤 월물 1주 -5bp) — 이 경우 2년물 하락의 일부는 정책 경로다.
- 촉매·시한: 12/16 08:30 ET 소매판매(예상 0.0%, 통제그룹 +0.6%, 미리보기 요약)·산업생산, 결론 12/16 16:00 ET. 12/23 근원 PCE(ING 일정).
- 투자 관련성: 6개월 뒤 월물이 목표 중간보다 49bp 높아 동결 전망(12/14 글)과의 차이는 유지된다. 단기채 쪽 견해의 가격 근거는 오늘 정책 경로가 아니라 위험회피 경로로 왔다는 점에서 강해지지 않았다. 새 아이디어 없음.

### 그 밖의 테마 영향(펀드 보드 기준)

- 에너지(3개월 상대 -2.06%p, 5세션 -3.32%p 악화): 유가 4개월 최저·공급 과잉 보도로 약화.
- 소프트웨어(0.49%p, 5세션 -5.07%p): 오라클 급등에도 5세션 상대는 악화 — 오라클 한 종목 재료다.
- 은행(-7.56%p, 5세션 -2.49%p 악화), 방어주(필수소비재 1위, 헬스케어 2위, 유틸리티 4위) 상위 유지.
- 비용·실행 한계: 어떤 바스켓·ETF 비용·차입·옵션 자료도 없다. 독자 보유·한도 미공급.

### 연결 ID
- cycle `us-2026-12-15-daily-cycle` / 신규 가설 `us-2026-12-15-micron-print-vs-memory-peak` / 리뷰 `us-2026-12-15-review-ppi-retail-interim`, `us-2026-12-15-review-nvidia-guarantor-interim`, `us-2026-12-15-review-ai-buildout-interim`.
- 정본 입력: `market_data.json`(indices, sectors, memory, ai_infra, yields, commodities, fx), `macro_lens.json` rows ff_post_m1·ff_post_m2·ff_gap_m1·ff_implied_6m·ff_gap_6m·vix, `movers.json` g1~g4, `fund_board.json` units·market_regime, `releases/ppi.txt`.

---

## 학습·복기

### 1. 직전 질문(정본: 원장)
- 직전 글: `posts/2026-12-14.html`, 날짜 2026-12-14, `data-research-cycle="us-2026-12-14-daily-cycle"`(요약 파일 `prev_post.html`로 읽음).
- 그 cycle의 열린 가설 3건, 시험 조건·출발 값·기한은 원장 기록에서 옮긴다:

| 가설 ID | 시험 조건(원장 support/invalidation 요지) | 출발 값 | 기한 | 오늘 상태 |
|---|---|---|---|---|
| us-2026-12-10-ppi-retail-vs-front-loaded-path | 12/16 16:00 ET 2년물 ≤4.674%(12/10 컷 4.769% −9.5bp) 지지, ≥4.864% 약화, 사이 판정 불가. 메커니즘 지지는 ff_post_m1 ≤4.27% 동반. S&P 500 12/10 대비 ±5% 이상이면 메커니즘 판정 불가 | 2년물 4.769%(12/10), ff_post_m1 4.32%(12/10) | 2026-12-16 21:00Z(16:00 ET) | 중간 점검 리뷰 `us-2026-12-15-review-ppi-retail-interim`: 2년물 4.681%(−8.8bp, 지지 문턱까지 0.7bp), ff_post_m1 4.345%(4.27%와 7.5bp), S&P 500 −2.173% |
| us-2026-12-14-nvidia-guarantor-financing-risk | 12/14 종가→12/18 종가 NVDA−S&P 500 ≤ −4.78%p 지지(메커니즘은 8종 같은 비중이 NVDA보다 높아야), ≥ +4.78%p 약화, S&P 500 누적 ±5% 이상이면 메커니즘 판정 불가 | NVDA 123.62, S&P 500 6,984.58(12/14) | 2026-12-18 21:00Z | 리뷰 `us-2026-12-15-review-nvidia-guarantor-interim`: −2.255%p, 8종 −0.194% > NVDA −3.559%. 단 오늘 재료는 중국 출하 중단(보증 경로 아님) |
| us-2026-12-11-ai-buildout-vs-chips-split | 12/11 종가→12/18 종가 전력 2종 − 광학 3종 ≤ −6.55%p 지지, ≥ +6.55%p 약화, S&P 500 누적 ±5% 이상이면 메커니즘 판정 불가 | 12/11 종가 | 2026-12-18 21:00Z | 리뷰 `us-2026-12-15-review-ai-buildout-interim`: 누적 +0.297%p(전력 +0.369%, 광학 +0.072%), 12/15 하루 −1.35%p |

- 세 건 모두 open 유지, 오늘 결론 난 것 없음. 미해결(unresolved) 사유 기재 대상 없음 — 열린 가설 전부 오늘 리뷰가 있다.

### 2. 오늘의 질문(신규 가설)
- `us-2026-12-15-micron-print-vs-memory-peak` (stage insight, prospective, execution watch)
  - 관측: 엔비디아 −3.56%·시게이트 −2.86%인 날 마이크론 +0.49%. 메모리주 3개월 큰 할인(보도), 12/17 실적.
  - 가설: 3개월 할인이 가격 고점론을 먼저 반영 → 가이던스가 다음 분기 증가를 제시하면 12/18 마이크론이 S&P 500보다 +3.95%p 이상.
  - 대안: 실적 전 포지션 정리일 뿐이고 고점론 확인 시 −3.95%p 이하. 혹은 12/18 분기 만기·12/17 수출통제 증언이 결과를 덮음.
  - 구분 증거: 다음 분기 매출 가이던스가 직전 분기 실적보다 높은지, 메모리 가격 상승 지속 언급 여부.
  - 시험: 12/17 종가 → 12/18 종가, test_start 2026-12-18T14:30Z, deadline 2026-12-18T21:00Z. 기대는 서술(narrative)만, 가격 반영도 모름.

### 3. 계산(재현 가능)
- 명령: `cd /home/user/fdo2a.github.io && python3 .research-drafts/us/2026-12-15/calc.py` → `.research-drafts/us/2026-12-15/calc_out.txt`. 입력: `data/history/market.jsonl`(12/10·12/11·12/14·12/15 행; 주식 Yahoo 일간 종가, 국채 16:00 ET 컷).
- 엔비디아 상대: (119.22/123.62−1)×100 = −3.559%, (6,893.46/6,984.58−1)×100 = −1.305%, 차이 −2.255%p. 8종 같은 비중 −0.194%.
- 2년물: (4.681 − 4.769)×100 = −8.8bp(12/10 컷 → 12/15 컷, 같은 16:00 ET 규칙). 문턱 4.674%까지 0.7bp.
- 곡선: 2s10s = (4.831 − 4.681)×100 = 15.0bp(전일 13.0bp). 2s30s 55.2bp(전일 51.4bp).
- 전력 대 광학 누적(12/11→12/15): 전력 +0.369% − 광학 +0.072% = +0.297%p.
- 마이크론 기준폭: 9/22~12/15에 끝나는 60세션 |MU 1일 − S&P 500 1일| 평균 3.947%p(중앙값 2.984%p).
- 1월 회의 뒤 내재 금리 − 목표 중간: 4.345 − 4.125 = +22.0bp(`ff_gap_m1` 정본 필드 재사용).

### 4. 다음 시험
- 12/16 16:00 ET: 2년물 16:00 컷 ≤4.674% 그리고 1월 회의 뒤 내재 금리 ≤4.27%면 12/10 가설 지지, 2년물만 충족이면 방향만 지지·메커니즘 판정 불가, ≥4.864%면 약화(원장 기준). 08:30 ET 소매판매가 촉매.
- 12/18 16:00 ET: 엔비디아(12/14 기준)·전력 대 광학(12/11 기준) 결론, 마이크론 신규 가설(12/17 종가 기준) 결론. 12/17 루트닉 증언·마이크론 실적, 12/18 분기 만기.

### 원장 결과
- cycle ID: `us-2026-12-15-daily-cycle`(recorded 2026-12-16T05:52:51Z), `validate` valid, 257 records.
- candidate_ids: `us-2026-12-15-micron-print-vs-memory-peak`
- reviewed_ids: `us-2026-12-15-review-ppi-retail-interim`, `us-2026-12-15-review-nvidia-guarantor-interim`, `us-2026-12-15-review-ai-buildout-interim`
- unresolved: 없음
- 열린 가설 전부(판단 기록 표에 4행): us-2026-12-15-micron-print-vs-memory-peak, us-2026-12-14-nvidia-guarantor-financing-risk, us-2026-12-11-ai-buildout-vs-chips-split, us-2026-12-10-ppi-retail-vs-front-loaded-path

---

## 출처
- 정본 파일: market_data.json, intraday.json, movers.json, macro_lens.json, fund_board.json, econ_indicators.json, macro_metrics.json, releases/ppi.txt(BLS), news/2026-12-15.json(CNBC·ABC·CBS·ING THINK·알자지라 수집 요약).
- 검색 요약(원문 미열람): [Motley Fool 12/15 장 마감](https://www.fool.com/coverage/stock-market-today/2026/12/15/stock-market-today-dec-15-oracle-s-surge-isn-t-enough-to-overcome-sticky-inflation-data/), [Star-Advertiser/AP](https://www.staradvertiser.com/2026/12/15/breaking-news/dow-drops-786-points-as-energy-shares-weigh-despite-oracle-rally/), [UPI](https://www.upi.com/Top_News/US/2026/12/15/stock-market-dow-jones-AI/8891797373579), [qz](https://qz.com/dow-drops-640-points-nvidia-new-low-121526), [chartmill](https://www.chartmill.com/news/F/Chartmill-59904-Most-Active-SP-500-Stocks-on-Dec-15-2026-NVIDIA-Oracle-and-Sandisk-Lead), [Yahoo Finance — Nvidia pauses China shipments](https://finance.yahoo.com/technology/ai/articles/nvidia-reportedly-pauses-ai-chip-151114501.html), [Benzinga](https://www.benzinga.com/markets/tech/26/12/64150250/nvidia-halts-china-shipments-of-us-export-compliant-ai-chips-in-sharp-policy-reversal-suspends-rtx-pro-5500-trial-deliveries-report), [coinpaper](https://coinpaper.com/40494/nvidia-stock-hits-an-18-month-low-as-company-reportedly-halts-ai-chip-shipments-to-china), [CNBC Oracle 12/14](https://www.cnbc.com/2026/12/14/oracle-orcl-q2-earnings-report-2027.html), [finexus Oracle](https://api.finexus.net/api/news/earnings/138304/html), [Motley Fool Oracle](https://www.fool.com/investing/2026/12/15/oracle-just-crushed-earnings-so-why-isn-t-the-stock-higher/), [Bloomberg 단기 국채](https://www.bloomberg.com/news/articles/2026-12-15/short-term-treasuries-advance-as-s-p-500-slide-spurs-haven-bids), [bloomingbit](https://en.bloomingbit.io/feed/news/126680), [fxstreet 달러지수](https://www.fxstreet.com/news/united-states-dollar-index-gains-as-hot-core-inflation-reinforces-fed-rate-hike-bets-202612160225), [로이터 유가 via investing.com](https://www.investing.com/news/commodities-news/oil-prices-fall-to-fourmonth-low-as-demand-worries-outweigh-shipping-threats-5088032), [fxstreet WTI](https://www.fxstreet.com/news/wti-consolidates-around-7550-over-four-month-low-amid-supply-surplus-concerns-202612160113), [kotakneo Apple](https://www.kotakneo.com/news/global-markets/apple-stock-falls-for-fifth-straight-session-despite-start-of-mac-mini-assembly-in-the-us/), [24/7 Wall St Apple](https://247wallst.com/investing/2026/12/15/apple-loses-at-the-supreme-court-and-delays-siri-features/), [24/7 Wall St Micron](https://247wallst.com/investing/2026/12/14/micron-guides-61-5b-at-3x-forward-earnings-sandisk-faces-a-china-nand-flood/), [Yahoo 메모리주](https://finance.yahoo.com/markets/stocks/articles/memory-stocks-lost-mojo-strong-100902269.html), [investing.com BofA Marvell](https://www.investing.com/news/analyst-ratings/marvell-stock-rating-upgraded-to-buy-by-bofa-on-ai-infrastructure-growth-93CH-5085016), [regardsofwallstreet 주간 일정](https://www.regardsofwallstreet.com/news/stock-market-week-ahead-december-14-2026), [marketintellabs](https://marketintellabs.com/research/week-ahead-ppi-retail-sales-micron), [ING THINK](https://think.ing.com/snaps/ppi-falls-but-sticky-core-will-do-little-to-placate-the-hawks/), [BLS PPI](https://www.bls.gov/news.release/ppi.nr0.htm).


{"alternative":"12/15 마이크론의 상대 강세는 실적 전 숏커버·포지션 정리일 뿐이고, 고점론이 맞아 가이던스가 기대(미확인)보다 약하거나 가격 언급이 신중하면 12/18 마이크론이 S&P 500보다 3.95%p 이상 낮다. 혹은 12/18 분기 만기와 수출통제 뉴스(12/17 루트닉 증언)가 반도체 전반을 움직여 실적과 무관한 결과가 나온다.","data_cutoff":"2026-12-16T05:50:00+00:00","deadline":"2026-12-18T21:00:00+00:00","difference":"고점론이 주가에 얼마나 들어 있는지는 잴 수 없다(기대 격차 모름). 우리 견해는 선행 P/E 4배 미만이라는 보도 수준이 이익 추정의 지속성을 크게 의심하는 가격이라, 다음 분기 가이던스가 증가만 확인해도 되돌림이 크다는 쪽이다. 반대로 가이던스가 증가해도 업계가 이를 고점 직전의 마지막 증가로 읽으면 주가는 오르지 않는다.","execution_status":"watch","expectation":{"description":"가격이 무엇을 반영하는지(옵션 내재 변동폭·컨센서스 EPS 원문)는 수집하지 않아 모른다. 서술은 갈린다: 번스타인의 메모리 가격 고점 근접(12/7)과 YMTC 우한 증설 보도로 NAND 공급 과잉 우려(24/7 Wall St 요약) vs 기업용 저장장치 수요 견조·2027년까지 공급 제약 지속, 선행 P/E 4배 미만 저평가 서술(tokenpost·yahoo 요약). 직전 분기 가이던스 615억 달러(직전 보고 대비 +13%, 보도). 원문 미열람.","horizon":"2026-12-17 종가 → 2026-12-18 종가(실적 발표 다음 1세션)","instrument":"마이크론(MU) 일간 종가 대비 S&P 500 일간 종가","kind":"narrative","source_ids":["web_search"]},"hash":"fb986d60e2e571c2837993534cd66bda3c5e75ee073b939fa3ce62d16feb901d","id":"us-2026-12-15-micron-print-vs-memory-peak","input_hash":"ae5fc938270b4effbfd231c31b1d29cdcee23e86807290987b12e554c7986872","invalidation":"같은 차이가 -3.95%p 이하이면 견해가 약해지고 고점론 확인 대안이 지지된다. 그 사이는 판정 불가. 12/17 또는 12/18 정본 종가 중 마이크론·S&P 500 하나라도 없으면 판정 불가. 실적 발표가 12/17 장 마감 뒤에 나오지 않으면 판정 불가. 방향이 지지돼도 가이던스가 직전 분기 실적보다 낮거나 가격 둔화 언급이 있으면 메커니즘은 약화. 12/18 분기 만기와 12/17 루트닉 증언은 보정하지 않고 기록한다. 실적일 반응은 평소 하루보다 크게 나오는 경향이 있어 기준폭이 작게 잡혔을 수 있다(문턱은 방향 판별용). 일간 종가 비교이며 시간외 반응은 재지 않는다.","market":"us","mechanism":"메모리 가격이 계속 오르면 다음 분기 매출·총이익률 가이던스가 높아지고 분석가 이익 추정의 지속 기간이 늘어 낮은 배수가 되돌려진다. 메모리 가격 상승 둔화나 재고 증가 언급이 나오면 고점론이 확인돼 배수 할인이 정당화된다. 엔비디아의 중국 출하 중단·보증 부담은 칩 판매 경로라 메모리 수요와 직접 묶이지 않는다.","observation":"12/15 종가: 마이크론 743.26달러 +0.488%, 엔비디아 -3.559%, S&P 500 -1.305%, 웨스턴디지털 -0.694%, 시게이트 -2.857%, 삼성전자 -2.17%, SK하이닉스 -3.02%(같은 날 서울 종가). 반도체·AI 하드웨어 유닛 3개월 상대수익률 -16.47%p(25개 중 24위), 5세션 +5.14%p 개선(fund_board). 마이크론−S&P 500 1일 차이 절댓값 평균 3.947%p(중앙값 2.984%p, 9/22~12/15에 끝나는 60세션). 마이크론 실적 12/17(보도). 같은 날 루트닉 상무장관 상원 은행위 증언(엔비디아·수출통제, 12/17 예정 보도).","our_view":"메모리 3개월 할인은 가격 고점론을 먼저 반영했고, 마이크론 가이던스가 다음 분기 매출·마진 증가를 제시하면 고점론이 늦춰져 12/18 하루 마이크론 수익률이 S&P 500보다 3.95%p 이상 높다.","previous_hash":"b28788bedee12f9f7dd0a1e7904507731d9550afc79dc9cfc28a62c7e46b8612","prospective":true,"question":"12/15 엔비디아 -3.56%(중국 수출 허용 칩 출하 중단 보도), 시게이트 -2.86%, 웨스턴디지털 -0.69%인 날 마이크론은 +0.49%로 버텼다. 샌디스크·시게이트·웨스턴디지털은 3개월 -51.7%/-25.6%/-23.6%(보도)이고 12/7 번스타인의 메모리 가격 고점 근접 의견 이후 마이크론의 선행 P/E는 4배 아래로 보도된다. 12/17 장 마감 뒤 마이크론 실적·가이던스가 메모리 가격 상승 지속을 확인해 12/18 하루 마이크론이 S&P 500을 평소 하루 격차 이상 앞서는가, 아니면 고점론을 확인해 뒤처지는가?","recorded_at":"2026-12-16T05:52:41.502602+00:00","report_date":"2026-12-15","sources":[{"id":"market_data","observed_at":"2026-12-16T05:30:00+00:00","provenance":"data/market_data.json collect run 49656368748-1 report_date 2026-12-15, complete=true, commit 14e98743 (indices/stocks Yahoo daily close; yields naver 16:00 ET cut; FX/commodities close_1600_et)","published_at":"2026-12-15T21:53:00+00:00","sha256":"fe037377342d8d16f871411917d4dbe270cf8a7d855c6c7d87d6342de5c847ed","snapshot":"evidence/fe037377342d8d16f871411917d4dbe270cf8a7d855c6c7d87d6342de5c847ed"},{"id":"history","observed_at":"2026-12-16T05:30:00+00:00","provenance":"data/history/market.jsonl (daily closes 2026-07-13..2026-12-15, collect run 49656368748-1)","published_at":"2026-12-15T21:53:00+00:00","sha256":"f1d1075117fd6a75bcbabf07416ed7a388ebce2f1710c2d7575c34c1aa156be6","snapshot":"evidence/f1d1075117fd6a75bcbabf07416ed7a388ebce2f1710c2d7575c34c1aa156be6"},{"id":"web_search","observed_at":"2026-12-16T05:45:00+00:00","provenance":"web search result summaries for 2026-12-15 session (Bloomberg, Reuters via Yahoo/investing.com, fool.com, staradvertiser/AP, qz, fxstreet, CNBC, ING THINK, 24/7 Wall St, kotakneo, preview sites); originals not opened (fetch blocked)","published_at":"2026-12-16T02:25:00+00:00","sha256":"f7c51cae36b2982a28669cdf67dd7361443989aaae82fac1192e7bc5f641f8ff","snapshot":"evidence/f7c51cae36b2982a28669cdf67dd7361443989aaae82fac1192e7bc5f641f8ff"},{"id":"calc_out","observed_at":"2026-12-16T05:46:00+00:00","provenance":"output of .research-drafts/us/2026-12-15/calc.py (inputs: data/history/market.jsonl incl. 2026-12-15 row)","published_at":"2026-12-16T05:46:00+00:00","sha256":"a6126eaf42789f7cd4777ccd69c7ff9fa8f3b8eb4cf761c540d46a76e252a41e","snapshot":"evidence/a6126eaf42789f7cd4777ccd69c7ff9fa8f3b8eb4cf761c540d46a76e252a41e"}],"stage":"insight","support":"12/17 종가 → 12/18 종가 마이크론(MU) 단순수익률 − S&P 500 단순수익률이 +3.95%p 이상이면 견해를 지지한다. 기준폭 3.95%p는 9/22~12/15에 끝나는 60세션 1일 차이 절댓값 평균(3.947%p). 메커니즘 지지에는 마이크론이 다음 분기 매출 가이던스를 직전 분기 실적보다 높게 제시하거나 메모리 가격 상승 지속을 밝혔다는 발표문·보도 확인이 함께 필요하다.","test_start_at":"2026-12-18T14:30:00+00:00","title":"메모리 고점론과 마이크론 실적 — 12월 17일 발표가 저장장치·메모리 3개월 할인을 되돌리는가","type":"hypothesis"}
{"data_cutoff":"2026-12-16T05:50:00+00:00","direction":"undecidable","hash":"dfe995233e87fd120813847283607e3a3f306c196c45274d6497c140b230169f","hypothesis_id":"us-2026-12-10-ppi-retail-vs-front-loaded-path","id":"us-2026-12-15-review-ppi-retail-interim","input_hash":"8941f99a82e33a836f7bc547085c5fabe34397401b4abbcf9073de5bd1a20897","market":"us","mechanism":"undecidable","performance":{"reason":"관찰 단계 가설로 포지션·실현 손익이 없다.","status":"unavailable"},"previous_hash":"fb986d60e2e571c2837993534cd66bda3c5e75ee073b939fa3ce62d16feb901d","rationale":"중간 점검(결론일 12/16 16:00 ET 유지, 소매판매 12/16 08:30 ET 전). PPI는 예정대로 12/15 08:30 ET에 나왔다: 최종수요 전월비 -0.1%(10월 +0.1%), 상품 -1.4%(에너지 -6.8%, 휘발유 -15.6%가 상품 하락의 80% 이상), 서비스 +0.5%(무역 마진 +0.8%가 증가의 절반 가까이), 식품·에너지·무역서비스 제외 +0.4%(10월과 같음), 전년비 5.7%(BLS 원문). 보도상 컨센서스 대비 헤드라인 -0.1%는 부합(다우존스 설문 -0.1%, CNBC; 12/14 미리보기 사이트 -0.2%와 다름), 근원(식품·에너지 제외) +0.4%는 예상 0.2%를 웃돌았다(CNBC·ING). 12/15 16:00 ET 2년물 4.681%(-3.8bp), 12/10 컷 4.769% 대비 -8.8bp로 지지 문턱 4.674%까지 0.7bp, 약화 문턱 4.864%까지 18.3bp. 그러나 메커니즘은 계속 반대다: 1월 회의 뒤 내재 금리 4.345%(12/14 4.35%)로 지지 조건 4.27% 이하와 7.5bp 거리, 6개월 뒤 월물 4.615%(목표 중간 대비 +49bp, 1주 -5bp). 블룸버그는 PPI 직후 국채가 약했다가 S&P 500이 최대 0.8% 밀리면서 2~5년물이 약 3bp 내렸다고 전했다(안전자산 수요, 검색 요약) — 정책 경로 완화가 아니라 위험회피 경로의 패턴이 이틀째다. FedWatch 1월 인상 확률은 약 82.7%(한 장 마감 요약)로 보도됐으나 전일 관측 시각과 맞지 않아 비교에 쓰지 않는다. 곡선은 2·5·10·30년 -3.8/-2.7/-1.8/0.0bp로 가팔라졌다(2s10s 13.0→15.0bp). S&P 500 12/10 종가 대비 -2.173%로 ±5% 판정 불가 조건 밖. 내일 2년물이 문턱을 넘어도 내재 금리가 4.27% 초과면 무효화 문구대로 메커니즘은 판정 불가·방향만 지지가 될 공산이 크다.","recorded_at":"2026-12-16T05:52:41.643814+00:00","report_date":"2026-12-15","sources":[{"id":"market_data","observed_at":"2026-12-16T05:30:00+00:00","provenance":"data/market_data.json collect run 49656368748-1 report_date 2026-12-15, complete=true, commit 14e98743 (indices/stocks Yahoo daily close; yields naver 16:00 ET cut; FX/commodities close_1600_et)","published_at":"2026-12-15T21:53:00+00:00","sha256":"fe037377342d8d16f871411917d4dbe270cf8a7d855c6c7d87d6342de5c847ed","snapshot":"evidence/fe037377342d8d16f871411917d4dbe270cf8a7d855c6c7d87d6342de5c847ed"},{"id":"macro_lens","observed_at":"2026-12-16T05:30:00+00:00","provenance":"data/macro_lens.json report_date 2026-12-15 (fed funds futures ff_* rows via Yahoo, observed_at 2026-12-15 date only)","published_at":"2026-12-15T21:53:00+00:00","sha256":"454d27a8a81a71072e8b398399f8744db59a50fa18f71672c845ad6472b205c4","snapshot":"evidence/454d27a8a81a71072e8b398399f8744db59a50fa18f71672c845ad6472b205c4"},{"id":"ppi","observed_at":"2026-12-16T05:30:00+00:00","provenance":"BLS PPI news release November 2026, https://www.bls.gov/news.release/ppi.nr0.htm (verified copy data/releases/ppi.txt, fetched 2026-12-16 06:53 KST)","published_at":"2026-12-15T13:30:00+00:00","sha256":"d243d25ff70be53835567c4d79fc17755d6d0cef3ae102ad16f70fa863d010f3","snapshot":"evidence/d243d25ff70be53835567c4d79fc17755d6d0cef3ae102ad16f70fa863d010f3"},{"id":"web_search","observed_at":"2026-12-16T05:45:00+00:00","provenance":"web search result summaries for 2026-12-15 session (Bloomberg, Reuters via Yahoo/investing.com, fool.com, staradvertiser/AP, qz, fxstreet, CNBC, ING THINK, 24/7 Wall St, kotakneo, preview sites); originals not opened (fetch blocked)","published_at":"2026-12-16T02:25:00+00:00","sha256":"f7c51cae36b2982a28669cdf67dd7361443989aaae82fac1192e7bc5f641f8ff","snapshot":"evidence/f7c51cae36b2982a28669cdf67dd7361443989aaae82fac1192e7bc5f641f8ff"},{"id":"calc_out","observed_at":"2026-12-16T05:46:00+00:00","provenance":"output of .research-drafts/us/2026-12-15/calc.py (inputs: data/history/market.jsonl incl. 2026-12-15 row)","published_at":"2026-12-16T05:46:00+00:00","sha256":"a6126eaf42789f7cd4777ccd69c7ff9fa8f3b8eb4cf761c540d46a76e252a41e","snapshot":"evidence/a6126eaf42789f7cd4777ccd69c7ff9fa8f3b8eb4cf761c540d46a76e252a41e"}],"status":"open","type":"review"}
{"data_cutoff":"2026-12-16T05:50:00+00:00","direction":"undecidable","hash":"e832e5c66e6cf5a634d01a838bcf133bc9ecdd02a162551e7175efb4e45502fa","hypothesis_id":"us-2026-12-14-nvidia-guarantor-financing-risk","id":"us-2026-12-15-review-nvidia-guarantor-interim","input_hash":"1472363ec8a8b29c1385374e4b23311e4b4b1ca89ef5bebb38e3b6e9975a0318","market":"us","mechanism":"undecidable","performance":{"reason":"관찰 단계 가설로 포지션·실현 손익이 없다.","status":"unavailable"},"previous_hash":"dfe995233e87fd120813847283607e3a3f306c196c45274d6497c140b230169f","rationale":"중간 점검(시험 창 12/15 14:30Z 시작, 결론일 12/18 16:00 ET 유지). 첫 세션 12/14 종가 123.62→12/15 종가 119.22달러: 엔비디아 -3.559%, S&P 500 -1.305%, 차이 -2.255%p로 견해 쪽이며 지지 문턱 -4.78%p까지 2.53%p 남았다. 공급망 8종 같은 비중 -0.194%(마이크론 +0.488, 웨스턴디지털 -0.694, 시게이트 -2.857, GE 버노바 +0.367, 버티브 -1.384, 마벨 +1.119, 코히런트 -0.369, 루멘텀 +1.779)로 엔비디아보다 높아 엔비디아 고유 약세 조건은 충족 중이다. 그러나 이날의 엔비디아 고유 재료는 보증·용량 매입이 아니라 다른 경로다: 로이터(소식통 2명)는 엔비디아가 중국 고객에게 미국 규정상 판매 가능한 AI 칩 4종(L20, RTX Pro 5000, RTX Pro 6000D, RTX Pro 5500) 출하를 멈춘다고 통보했다고 보도했다(검색 요약; 회사 설명 없음, 상원 은행위 의원들의 수출 제한 강화 요구, 12/17 루트닉 증언 예정). 같은 날 AI 클라우드 고객 쪽 오라클은 +9.86%(구글·메타 등과 420억 달러 신규 계약, 자금 확보 명확성 보도)로 올라 고객사 자금조달 우려 완화와 엔비디아 약세가 동시에 나타났다. 방향이 결론일에 지지돼도 원인이 중국 출하 중단이면 가설이 말한 보증·자금조달 경로는 확인되지 않는다 — 메커니즘은 보증 관련 새 재료(엔스케일 브리지론 보증 합의 등) 유무를 결론일에 함께 기록해 판단한다. S&P 500 누적 -1.305%로 5% 조건과 거리가 있다.","recorded_at":"2026-12-16T05:52:41.781185+00:00","report_date":"2026-12-15","sources":[{"id":"market_data","observed_at":"2026-12-16T05:30:00+00:00","provenance":"data/market_data.json collect run 49656368748-1 report_date 2026-12-15, complete=true, commit 14e98743 (indices/stocks Yahoo daily close; yields naver 16:00 ET cut; FX/commodities close_1600_et)","published_at":"2026-12-15T21:53:00+00:00","sha256":"fe037377342d8d16f871411917d4dbe270cf8a7d855c6c7d87d6342de5c847ed","snapshot":"evidence/fe037377342d8d16f871411917d4dbe270cf8a7d855c6c7d87d6342de5c847ed"},{"id":"history","observed_at":"2026-12-16T05:30:00+00:00","provenance":"data/history/market.jsonl (daily closes 2026-07-13..2026-12-15, collect run 49656368748-1)","published_at":"2026-12-15T21:53:00+00:00","sha256":"f1d1075117fd6a75bcbabf07416ed7a388ebce2f1710c2d7575c34c1aa156be6","snapshot":"evidence/f1d1075117fd6a75bcbabf07416ed7a388ebce2f1710c2d7575c34c1aa156be6"},{"id":"movers","observed_at":"2026-12-16T05:30:00+00:00","provenance":"data/movers.json report_date 2026-12-15 (S&P 500 top-60 dollar volume, Yahoo)","published_at":"2026-12-15T21:54:00+00:00","sha256":"93dc060c292a0a416897d2e08bbe0e5ecf755edea93e6097ca77639623acec8f","snapshot":"evidence/93dc060c292a0a416897d2e08bbe0e5ecf755edea93e6097ca77639623acec8f"},{"id":"web_search","observed_at":"2026-12-16T05:45:00+00:00","provenance":"web search result summaries for 2026-12-15 session (Bloomberg, Reuters via Yahoo/investing.com, fool.com, staradvertiser/AP, qz, fxstreet, CNBC, ING THINK, 24/7 Wall St, kotakneo, preview sites); originals not opened (fetch blocked)","published_at":"2026-12-16T02:25:00+00:00","sha256":"f7c51cae36b2982a28669cdf67dd7361443989aaae82fac1192e7bc5f641f8ff","snapshot":"evidence/f7c51cae36b2982a28669cdf67dd7361443989aaae82fac1192e7bc5f641f8ff"},{"id":"calc_out","observed_at":"2026-12-16T05:46:00+00:00","provenance":"output of .research-drafts/us/2026-12-15/calc.py (inputs: data/history/market.jsonl incl. 2026-12-15 row)","published_at":"2026-12-16T05:46:00+00:00","sha256":"a6126eaf42789f7cd4777ccd69c7ff9fa8f3b8eb4cf761c540d46a76e252a41e","snapshot":"evidence/a6126eaf42789f7cd4777ccd69c7ff9fa8f3b8eb4cf761c540d46a76e252a41e"}],"status":"open","type":"review"}
{"data_cutoff":"2026-12-16T05:50:00+00:00","direction":"undecidable","hash":"91f17f9185b9c40726d4dfd5d5e97ac6991e041b19d5afdb8fdbc08cb8baa812","hypothesis_id":"us-2026-12-11-ai-buildout-vs-chips-split","id":"us-2026-12-15-review-ai-buildout-interim","input_hash":"f0a9325739355a06e31885bb071204218d62341eacf69e56a17c57b718baca77","market":"us","mechanism":"undecidable","performance":{"reason":"관찰 단계 가설로 포지션·실현 손익이 없다.","status":"unavailable"},"previous_hash":"e832e5c66e6cf5a634d01a838bcf133bc9ecdd02a162551e7175efb4e45502fa","rationale":"중간 점검(결론일 12/18 16:00 ET 유지). 12/11 종가→12/15 종가 누적: 전력 2종 같은 비중 +0.369%(GE 버노바 +3.100%, 버티브 -2.362%), 광학·네트워킹 3종 +0.072%(마벨 +0.202%, 코히런트 -1.814%, 루멘텀 +1.827%), 차이 +0.297%p로 지지 문턱 -6.55%p·약화 문턱 +6.55%p 어느 쪽과도 멀다. 12/15 하루는 전력 -0.509%(GE 버노바 +0.367, 버티브 -1.384) vs 광학 +0.843%(마벨 +1.119, 코히런트 -0.369, 루멘텀 +1.779)로 견해 쪽(-1.35%p)이었지만, 마벨·코히런트 쪽은 BofA 매수 상향(12/14 보도) 등 종목 재료가 섞여 있다. 엔스케일 자금조달 마감·엔비디아 보증 합의 보도는 여전히 없다. 오라클의 420억 달러 신규 계약과 자금 확보 명확성 보도는 하이퍼스케일 쪽 건설 수요가 견조하다는 정보로, 개발사 자금조달 제약이 전력 설비에 남는다는 견해에는 약한 반대 재료로 기록한다(전력 설비 가격에 아직 드러나지 않음). S&P 500 12/11 종가 대비 -2.444%로 5% 조건 밖.","recorded_at":"2026-12-16T05:52:41.931198+00:00","report_date":"2026-12-15","sources":[{"id":"market_data","observed_at":"2026-12-16T05:30:00+00:00","provenance":"data/market_data.json collect run 49656368748-1 report_date 2026-12-15, complete=true, commit 14e98743 (indices/stocks Yahoo daily close; yields naver 16:00 ET cut; FX/commodities close_1600_et)","published_at":"2026-12-15T21:53:00+00:00","sha256":"fe037377342d8d16f871411917d4dbe270cf8a7d855c6c7d87d6342de5c847ed","snapshot":"evidence/fe037377342d8d16f871411917d4dbe270cf8a7d855c6c7d87d6342de5c847ed"},{"id":"history","observed_at":"2026-12-16T05:30:00+00:00","provenance":"data/history/market.jsonl (daily closes 2026-07-13..2026-12-15, collect run 49656368748-1)","published_at":"2026-12-15T21:53:00+00:00","sha256":"f1d1075117fd6a75bcbabf07416ed7a388ebce2f1710c2d7575c34c1aa156be6","snapshot":"evidence/f1d1075117fd6a75bcbabf07416ed7a388ebce2f1710c2d7575c34c1aa156be6"},{"id":"web_search","observed_at":"2026-12-16T05:45:00+00:00","provenance":"web search result summaries for 2026-12-15 session (Bloomberg, Reuters via Yahoo/investing.com, fool.com, staradvertiser/AP, qz, fxstreet, CNBC, ING THINK, 24/7 Wall St, kotakneo, preview sites); originals not opened (fetch blocked)","published_at":"2026-12-16T02:25:00+00:00","sha256":"f7c51cae36b2982a28669cdf67dd7361443989aaae82fac1192e7bc5f641f8ff","snapshot":"evidence/f7c51cae36b2982a28669cdf67dd7361443989aaae82fac1192e7bc5f641f8ff"},{"id":"calc_out","observed_at":"2026-12-16T05:46:00+00:00","provenance":"output of .research-drafts/us/2026-12-15/calc.py (inputs: data/history/market.jsonl incl. 2026-12-15 row)","published_at":"2026-12-16T05:46:00+00:00","sha256":"a6126eaf42789f7cd4777ccd69c7ff9fa8f3b8eb4cf761c540d46a76e252a41e","snapshot":"evidence/a6126eaf42789f7cd4777ccd69c7ff9fa8f3b8eb4cf761c540d46a76e252a41e"}],"status":"open","type":"review"}
{"candidate_ids":["us-2026-12-15-micron-print-vs-memory-peak"],"central_questions":["12/15 오라클이 구글·메타 등과 420억 달러 신규 계약과 자금 확보 명확성으로 +9.86% 오른 날 엔비디아는 중국 수출 허용 칩 4종 출하 중단 보도(로이터)로 -3.56%(연중 최저) 내렸고 공급망 8종은 같은 비중 -0.19%에 그쳤다. AI 고객사의 자금조달 우려는 완화되는데 엔비디아만 뒤처지는 것이 보증·용량 매입 부담 때문인가, 중국 출하 중단이라는 별개 재료 때문인가 — 12/17 루트닉 증언·마이크론 실적과 12/18 분기 만기까지 어느 쪽이 확인되는가","11월 PPI 근원(식품·에너지 제외) +0.4%가 예상 0.2%를 웃돌아 1월 인상 확률이 약 83%로 보도된 날, 2년물은 주가 하락 속 -3.8bp(4.681%)로 내렸지만 1월 회의 뒤 내재 금리는 4.345%로 거의 그대로였다. 단기물 강세가 정책 경로가 아니라 안전자산 수요라면, 12/16 소매판매(보도상 예상 0.0%, 통제그룹 +0.6%)가 경로를 낮추지 못할 때 2년물은 되돌려지는가"],"data_cutoff":"2026-12-16T05:50:00+00:00","hash":"3a17b4e547fd8261bb9582d7ec449aff2561aa2822474d842e4bbf4914cfb71f","id":"us-2026-12-15-daily-cycle","input_hash":"36c63c5ad3b07a5edd58f674490ac0adeae9a10969d9b08762f452328e1b2ee3","market":"us","no_candidate_reason":"","previous_hash":"91f17f9185b9c40726d4dfd5d5e97ac6991e041b19d5afdb8fdbc08cb8baa812","recorded_at":"2026-12-16T05:52:51.338997+00:00","report_date":"2026-12-15","reviewed_ids":["us-2026-12-15-review-ppi-retail-interim","us-2026-12-15-review-nvidia-guarantor-interim","us-2026-12-15-review-ai-buildout-interim"],"sources":[{"id":"market_data","observed_at":"2026-12-16T05:30:00+00:00","provenance":"data/market_data.json collect run 49656368748-1 report_date 2026-12-15, complete=true, commit 14e98743","published_at":"2026-12-15T21:53:00+00:00","sha256":"fe037377342d8d16f871411917d4dbe270cf8a7d855c6c7d87d6342de5c847ed","snapshot":"evidence/fe037377342d8d16f871411917d4dbe270cf8a7d855c6c7d87d6342de5c847ed"},{"id":"web_search","observed_at":"2026-12-16T05:45:00+00:00","provenance":"web search result summaries for 2026-12-15 session; originals not opened (fetch blocked)","published_at":"2026-12-16T02:25:00+00:00","sha256":"f7c51cae36b2982a28669cdf67dd7361443989aaae82fac1192e7bc5f641f8ff","snapshot":"evidence/f7c51cae36b2982a28669cdf67dd7361443989aaae82fac1192e7bc5f641f8ff"}],"type":"cycle","unresolved":[]}


{
  "report_date": "2026-12-15",
  "horizon": "3-6개월",
  "regime": {
    "growth": 0,
    "inflation": 1,
    "since": "2026-11-10",
    "thesis": "성장 점수는 0.104로 보합이고 11월 PPI 하락으로 물가 점수가 0.72에서 0.60으로 낮아졌지만 가용 지표 6개 기준으로 여전히 재가속이다. 휘발유 가격이 급락한 반면 식품·에너지·무역서비스를 뺀 생산자물가는 두 달 연속 0.4% 올랐다. 11월 10일부터 비용압박 국면을 유지한다."
  },
  "policy_path": {
    "stance": "동결 중심 — 12월 25bp 인상 뒤 6개월 동안 추가 인상 없음을 예상(근원 CPI 0.2% 규칙 발동, 반올림 경계라 확신 낮음)",
    "timing": "9월 16일 25bp 인상, 10월 28일 동결, 12월 9일 25bp 인상(4.00~4.25%, 12대0). 다음 회의는 2027년 1월 27일·3월 17일. 12월 10일 11월 근원 CPI 전월비 0.2%로 12월 9일 정한 규칙(0.2% 이하면 6개월 예측을 25bp 인상에서 동결로)이 발동해, 6개월 안 추가 인상을 예상하지 않는다. 연방기금 선물은 12월 10일 1월 회의 뒤 4.32%(새 중간 4.125% 대비 +19.5bp), 6개월 뒤 월물 4.63%(+50.5bp)로 하루 전과 거의 같다.",
    "prob_status": "unverified",
    "prob_note": "12월 15일 미국장 마감 시점 CME FedWatch의 1월 27일 25bp 인상 확률은 직접 확인하지 못했다. 12월 7일 Mitrade 보도는 64.8%, 10일 CPI 이후 보도는 약 80%, 14일 CNBC 보도는 80% 초과였다. 12월 16일 FXStreet 등 보도는 약 81.5~82%이나 관측 시각이 달라 일간 변화로 비교하지 않는다.",
    "thesis": "향후 6개월간 동결을 예상하나 확신은 낮다. 11월 근원 CPI 상승률 둔화와 비농업 고용 감소, 기존주택 판매 감소, 저신용 기업의 조달 부담이 근거다. 가용 지표 기준 물가 재가속과 11월 근원 PPI 예상 상회, 중립 추정치를 밑도는 실질 정책금리는 추가 인상 근거다. 12월 15일 선물의 1월 회의 직후 내재금리는 4.345%로 한 차례 인상분에 가깝고 6월물은 4.615%다. 연준의 2027년 말 금리 전망 중간값은 4.6%로 인상 시점은 정해져 있지 않다. 우리는 연초 가계 수요가 둔화해 연준이 추가 인상을 늦출 것으로 본다.",
    "falsifier": "12월 16일 16:00 ET 2년물이 4.864% 이상으로 오르고 11월 PPI·소매판매가 견조하면 6개월 동결 예측을 25bp 인상으로 되돌린다. 12월 근원 CPI 전월비가 0.3% 이상이면 같은 예측을 25bp 인상으로, 0.4% 이상이면 50bp로 올린다.",
    "outlook": {
      "horizon": "6개월",
      "direction": "동결",
      "change_bp": 0,
      "basis": "가용 지표 기준 10월 근원 PCE 3개월 연율 3.63%와 장기 전망보다 낮은 실업률, 중립 추정치보다 낮은 실질 정책금리는 인상 근거지만 11월 근원 CPI 월간 상승률 둔화와 비농업 고용 감소, 저신용 기업의 조달 부담으로 향후 6개월은 동결을 예상한다.",
      "vs_market_bp": -49
    }
  },
  "transmission": {
    "equities": {
      "direction": 0,
      "since": "2026-08-17",
      "channel": "11월 제조업·서비스업 PMI는 확장권이다. 10월 신규주택 판매와 주택착공은 전월보다 늘었지만 10월 산업생산과 11월 기존주택 판매는 줄었다. 저신용 기업의 차환 부담도 커 경기민감주 전반의 이익 개선을 낙관하기 어렵다.",
      "confirm": "ISM 제조업 PMI 재가속(50 상회 지속) 또는 10Y가 4.5% 하회"
    },
    "bonds": {
      "direction": 1,
      "since": "2026-12-10",
      "channel": "12월 10일 근원 CPI 발표 뒤 동결 전망으로 전환했다. 선물의 6월물 내재금리가 목표 중간값을 49bp 웃돌아 예상대로라면 중단기 금리가 하락할 여지가 있다. 가용 지표 기준 물가 재가속은 위험 요인이다.",
      "confirm": "12월 16일 16:00 ET 2년물이 4.864% 이상이면 중립 복귀, 30Y가 5.4%를 넘어 5거래일 머물면 비우호"
    },
    "fx": {
      "direction": 0,
      "since": "2026-11-10",
      "channel": "미국의 2년물 금리가 독일과 일본보다 높아 달러 보유에 유리하지만 최근 한 주간 금리차가 축소됐다.",
      "confirm": "DXY 20일 -3% 이상 하락 또는 FedWatch 인하 확률 재등장 시 비우호, 1월 회의 50bp 인상 가능성이 선물에 나타나면 우호"
    },
    "energy": {
      "direction": 0,
      "since": "2026-08-17",
      "channel": "WTI 근월물 프리미엄이 한 달 전보다 줄었다. 내년 원유 재고 증가와 수요 둔화 우려가 보도됐지만 중동의 운송 위험도 남아 있다.",
      "confirm": "호르무즈 통항과 공급 차질 지속 여부, 운송 정상화 확인"
    },
    "metals": {
      "direction": 0,
      "since": "2026-11-10",
      "channel": "실질금리가 하락하면 금 보유 부담이 줄지만 높은 실질금리 수준과 추가 정책금리 인상 가능성이 상승 여력을 제한한다.",
      "confirm": "10Y 실질금리(TIPS) 추가 하락 또는 금 20일 수익률 +15% 상회"
    },
    "memory": {
      "direction": 1,
      "since": "2026-08-17",
      "channel": "클라우드 인프라 신규 계약은 서버용 메모리 수요를 뒷받침하지만 오라클의 분기 매출에는 조기 납품 효과가 섞였을 수 있다. 낸드 공급 확대 우려도 있어 마이크론의 다음 분기 매출 전망과 가격 설명을 확인한다.",
      "confirm": "12월 17일 마이크론의 차기 분기 매출 전망이 직전 분기 실적을 웃도는지, 메모리 가격 상승이 이어지는지 점검한다."
    },
    "ai_infra": {
      "direction": 0,
      "since": "2026-08-17",
      "channel": "오라클의 클라우드 인프라 신규 계약은 설비 수요를 뒷받침하지만 잉여현금흐름 적자와 공급사 금융 부담이 공사 속도를 제약할 수 있다.",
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
      "2026-10-01",
      -0.43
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
      "2026-10-01",
      0.21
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
    "Consumption": "개선",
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

