# 2026년 12월 22일 한국 장 마감 리서치 인계

- 대상은 12월 22일 정규장이다. 자료 확인 마감은 2026-12-22 20:09:55 KST다. 별도 표시가 없으면 한국 시각이다. 장중 보도와 마감 후 확인된 정보는 구분했다. 웹 접속 없이 저장된 시세와 기사 요약을 대조했다. 텔레그램 자료는 쟁점 탐색에만 썼다. 독립적으로 확인하지 못한 내용은 인용하거나 증거로 저장하지 않았다.
- 지침은 `.claude/KR_ORCHESTRATOR.md` STEP 1, `.claude/DESK_REPORT.md`, `.claude/TRADER_LEARNING.md`, `.claude/RESEARCH_WORKFLOW.md`, `research/README.md`다. 직전 요약은 [prev_post.html](prev_post.html)이다. 원자료 경로는 저장소 루트 기준이다.
- [cycle.txt](cycle.txt) · [연구 기록](research/kr/ledger.jsonl) · `data-research-cycle="kr-2026-12-22-cycle"`. 오늘 검토한 두 건 모두 열려 있다. 아래 ‘학습·복기’의 가설 ID 두 개가 판단 기록과 해당 문단의 `data-hypothesis` 값이다. 복기 ID와 구분한다.
- 한국은행 금통위: 2026-12-22 에 실을 이벤트 없음 — 「한국은행 금통위」 칸을 쓰지 않는다

## 운용 판단 브리핑

**전일 반등의 근거가 약해졌다.** 코스피는 5,173.41로 전일의 철회선 5,147을 지켰지만, 기관 순매수가 전날 1조3,015억원에서 60억원으로 줄었다. 외국인 순매도는 1조1,387억원으로 늘었다(22일 당일 잠정). 삼성전자와 SK하이닉스는 각자 20일선을 밑돌았다. 자동차와 방산은 올라 반도체와 차이를 보였다. 지수의 단기 반등이 이어질 가능성은 남아 있지만, 시장 전반이 상승 추세로 돌아섰다는 근거는 약하다. 23일에는 코스피 종가가 22일 20일선 5,155.82를 밑도는지 본다. 전일과 같은 반올림 방식을 적용하면 5,156 미만에서 마감할 때 반등 지속 판단을 철회한다. 이는 다음 거래일을 위한 제안이다. 전일 평가에 이 새 기준을 소급하지 않는다.

**외국인 매도 강도가 낮아지고 있는가.** 21일 이데일리 보도에서 BNK투자증권은 IT 비중 조정에 따른 매물 감소를, 대신증권은 EWY 분배금 재원 마련을 위한 매도 압력 완화를 거론했다(before). 22일에는 미국의 대중 수출통제 강화 법안이 의회를 통과했다는 소식과 함께 반도체주가 하락했고, 헤럴드경제는 외국인이 두 대형주를 순매도했다고 전했다(sales). 장비 판매·정비 규제가 수주를 제약할 가능성은 커졌지만 외국인은 법안 통과 전에도 계속 팔았다. 대만 증시와 한국장 중 미국 기술주 선물도 약해 아시아 기술주 전반의 약세와 기존 매도세가 겹쳤을 수 있다. 단일 원인을 정하기 어렵다.

매도 규모는 24일까지의 합계로 판단한다. 규제의 영향은 중국 매출 비중이 큰 장비업체의 수주·서비스 계약 변경과 기존 공장의 반입 허가 조건으로 따로 확인한다. 두 대형주의 하락만으로 미국 AI 투자나 메모리 수요 전망이 하향됐다고 보기는 어렵다. 단기적으로 아시아 반도체·AI 하드웨어 주가에는 불리하다. 규제가 이익에 미칠 영향과 주가에 반영된 폭은 측정할 수 없다.

**현대차가 상승분을 지킨 이유는 로봇 사업 기대인가.** 21일 보도는 로봇 사업 기대와 미국의 중국산 자동차 규제에 따른 반사이익을 함께 거론했다(전일 press_1221). 22일 현대차·기아·현대모비스가 올랐지만 현대오토에버와 로봇 대표 ETF는 내렸다. 자동차 업종 강세가 이어졌다는 근거가 더 분명하다. 로봇 사업 가치가 얼마나 주가에 반영됐는지는 알 수 없다. 24일 현대차 종가로 상승분 유지 여부를 보고, 로봇 계약 상대와 규모·매출 인식 시기를 담은 공시가 나올 때 재평가 근거를 다시 살핀다.

신규 가설과 거래 제안은 없다. 기존 두 판단의 기한이 남았고 수출통제 시행 시점과 허가 범위가 불명확해 별도의 가격 전망을 세우기 어렵다. 보유 내역·헤지·운용 한도는 제공되지 않았다. 미결 조건과 날짜는 아래에 모았다.

## 시장·수급·업종 근거

`kr/data/_collect_status.json`의 기록 시각은 19:27:32다. `kr/data/kr_market_data.json`은 report_date 2026-12-22, complete true, missing [flows_intraday]다. 이하 국내 파일은 `kr/data/` 아래에 있다. 지수·수급의 기준일과 잠정 여부는 시장별로 확인했다.

| 시장 | 12월 21일 → 22일 종가 | 등락률 | flows_date | flows_provisional | 개인 / 외국인 / 기관 순매수(억원) |
|---|---|---:|---|---|---:|
| 코스피 | 5,290.34 → 5,173.41 | -2.21% | 2026-12-22 | true · 당일 잠정치 | +10,088 / -11,387 / +60 |
| 코스닥 | 759.19 → 744.27 | -1.97% | 2026-12-22 | true · 당일 잠정치 | +3,163 / -1,492 / -1,493 |

- **장중** · `kr_intraday.json`과 지수 자료는 18:11:26 수집했다. 코스피 시가 5,261.63, 고가 5,289.79, 저가 5,152.49다. 고가도 전일 종가에 못 미쳤다. 11:30에 5,185.06까지 밀렸다가 12:30에 5,207.71을 회복했으나 13:00 다시 5,182.59로 내려왔다. 코스닥은 759.56에 출발해 10:00에 748.27, 14:30에 742.31을 기록했다. 일중 저가는 741.34다. 각 시각은 표본이고 시가·고저는 별도 OHLC다. 코스닥은 기관이 21일 +1,287억원에서 순매도로 돌아섰고 외국인도 이틀 연속 순매도했다. 코스닥 하락을 직접 설명하는 별도 촉매는 확인되지 않았다.
- **수급** · `kr_flows.json` rows, 19:02:13 네이버 투자자별 매매동향. 두 시장 모두 stale=false다. 코스피 외국인은 파일에서 최근 10거래일 모두 순매도다. 12월 4일부터 13거래일 연속이라는 집계는 서울경제·헤럴드경제 보도에 귀속한다(close, sales). 기사별 순매도 총액이 서로 다르므로 수치와 누계는 수집본만 쓴다. 종목별 외국인 순매도 방향은 보도 근거다. `kr_flows_intraday.json` points와 `kr_program.json` rows가 모두 비어 있어 시각별 매매 전환, 프로그램 비중, 주문 동기는 알 수 없다.
- **거래대금** · `kr_top_value.json` 상위 세 항목은 삼성전자 2,496,352, SK하이닉스 2,063,877, 반도체 테마 ETF 28종 합산 1,133,979다(백만원). 거래가 집중된 곳을 보여 주며 순유입이나 매수 주체를 나타내지 않는다. 종목 종가와 등락률은 `kr_stock_moves.json`의 KRX 기준이다.
- **업종과 참여도** · `kr_industry.json` 19:02:13 네이버 집계. 우주항공과국방 +3.06%(38개 중 23개 상승), 자동차 +0.90%(13개 중 9개 상승), 제약 +2.51%(172개 중 68개 상승), 조선 +0.56%(상승 비율 33.3%). 제약과 조선은 상승 종목이 절반에 못 미쳤다. 수집 목록은 60개 업종으로 제한돼 있어 전체 시장 상승 종목 비율로 확대하지 않는다.
- **대표 ETF와 아시아 세션** · `kr_sector.json` sectors.1D는 18:11:26 수집했다. 반도체 -5.7911%, 로봇 -2.4185%, 2차전지 -2.2374%, 방산 +2.3319%, 자동차 +0.9052%다. 반도체는 1W +3.3681%다. `kr_fund_view.json` observations와 종목 자료에서 한화에어로스페이스 +3.86%, 현대로템 +2.14%로 방산 강세가 이어졌다. 반면 전력망 관련 HD현대일렉트릭 -2.98%, LS ELECTRIC -1.72%, 효성중공업 -0.76%는 모두 내렸다. 대표 ETF 수익률과 네이버 업종 등락률은 구분한다.
- **기술 지표** · `kr_technical.json` 19:02:13. 코스피는 20일선보다 0.34% 높고 60일선 5,556.69와 구름대 하단 5,560.09보다 낮다. 코스닥은 20일선 724.37 위, 60일선 745.29 아래다. 삼성전자와 SK하이닉스의 20일선 대비 이격률은 각각 -2.02%, -2.06%다.

### 미국 12월 21일과 한국 12월 22일

- `data/market_data.json`은 미국 21일 기준, 한국 22일 19:33:31 수집본이다. `kr_session.json` us_prev와 대조했다. S&P 500 +0.66%, 나스닥 +0.52%, 다우 +0.45%였지만 마이크론은 -0.79%였다. 미국 21일 16:00 ET 달러지수는 18일 같은 시각보다 0.26% 내렸다. 한국장에서는 국내 주가지수가 내리고 원화도 달러 대비 약해졌다. 두 거래일의 비교이며 같은 시간대의 움직임은 아니다.
- `kr_session.json`은 18:11:32 수집했다. 한국 09:00~15:30 미국 S&P 500 선물 -0.14%, 나스닥100 선물 -0.64%다. 22일 닛케이 -0.69%, 항셍 +0.07%, 상해종합 -0.58%, 대만가권 -2.16%다. 코스피는 네 지수 평균(-0.84%)보다 1.37%p 더 내렸지만 대만과 낙폭이 비슷하다(asia_peers.relative_pp). 시장별 마감 시각이 다르다.
- 원/달러는 야후 30분봉 14개 중 09:00 저가 1,331.88원, 15:30 고가 1,343.18원, 마지막 관측 1,341.18원이다(usdkrw_intraday, kr_fund_view.fx). 서울 외환시장 공식 종가나 전일 대비 변동폭으로 쓰지 않는다. 외국인의 주식 매도와 원화 약세가 겹쳤지만 환전 여부는 알 수 없다.
- 미국 국채 10년물은 21일 15:59 ET 네이버 호가 5.020%, 18일 같은 시각대보다 +3.9bp다(yields.10Y, cut_1600_et). 미국 2년물도 4.862%로 +4.7bp다. 한국 국고채 10년물은 22일 3.651%로 21일보다 2.0bp 하락했다. 두 시장의 방향이 달랐다. 미국 수치는 장중 호가다.
- `kr_econ.json` series와 expectations, 한국은행 ECOS 18:11:26 수집. 국고채 3년물 3.475%(-5.3bp)가 10년물보다 더 내려 장단기 금리차가 17.6bp로 3.3bp 확대됐다. 그래도 최근 2년 538거래일 중 좁은 쪽 12% 안이다. 회사채 AA- 3년물 4.162%(-5.0bp)와 국고채 3년물의 차이는 68.7bp로 0.3bp 확대돼 같은 기간 넓은 쪽 11% 안이다. CD 91일물 3.42%는 전일과 같다. 기준금리 3.25%는 2026년 11월 월자료다. 국고채 3년물과의 차이 22.5bp에는 기간·유동성 프리미엄도 섞인다. OIS, 채권·국채선물 투자자별 거래, FX 스와프 자료가 없어 인하 기대나 채권 매수 주체, 환헤지 비용은 판단하지 않는다.

## 정책·정치 촉매

### 미국 대중 반도체 수출통제 강화 법안

- **새 사실** · 전일에는 하원 처리 일정이 미정이었다. 미국 현지 21일 하원 가결과 이후 대통령 송부를 헤럴드경제와 CBS News·CNBC 요약에서 대조했다(sales, cbs, cnbc). 한국 장중에도 서울경제와 한국경제TV가 의회 통과를 보도했다(tools, exemption). 서명·발효 또는 한국 기업의 허가 거절은 확인되지 않았다. 미국 기사 두 건은 한국장 마감 후 보도다. 표결 직후 가격이나 사전 통과 확률은 없다.
- **기업별 영향** · 매치법에 따라 동맹국이 장비 판매·정비 규제를 강화할 경우 중국에 납품하는 업체는 신규 수주와 기존 설비의 유지보수 매출이 함께 줄 수 있다(tools, cnbc). 한국경제TV는 중국 밖에 본사를 둔 기업의 기존 시설에 예외가 있어 삼성전자·SK하이닉스 중국 공장이 직접 규제에서 빠지더라도 장비 반입에 필요한 미국의 연례 허가는 따로 받아야 한다고 보도했다(exemption). 예외 범위는 법안 원문과 대조하지 못했다.
- **상반된 해석** · 서울경제는 중국 AI 투자 둔화에 따른 메모리 수요 감소 우려를 전했다(close). 반대로 미래에셋증권 서상영 상무는 중국 업체의 증설 지연이 메모리 공급 부족을 장기화할 수 있다고 봤다(counter). 장비주와 메모리주가 함께 하락했지만 두 효과의 순규모는 알 수 없다. 미국 AI 투자가 한국 반도체 수출을 뒷받침할 수 있다는 한은 뉴욕사무소 전망(ai)과 삼성전자의 내년 HBM 출하 점유율 상승을 예상한 KB증권 전망(hbm_se, hbm_fn)도 있다. 후자 두 기사는 같은 전망을 인용한다. 시장 합의나 실적 확정치로 쓰지 않는다.
- **다음 확인** · 대통령 서명, 동맹국별 장비·서비스 통제 지침, 기존 공장 예외 범위와 내년 반입 허가 조건은 각각 일정 미확정이다. 허가 갱신과 실제 수주 취소 여부를 구분한다. 최종 지침이 기존 정비 계약을 허용하면 해당 매출 감소 우려가 줄어든다.

### 한미 안보협상과 대미 투자

- 22일 국가안보실장 간담회를 전한 노컷뉴스(briefing, 18:02 보도)에 따르면 청와대는 정상회담에서 안보협상 재개에 합의했고 대미 투자 등 현안에 진전이 있었다고 설명했다. 한국의 대미 무역흑자는 추가 쟁점으로 남았다. 단일 보도이며 새 관세율이나 방산 발주를 확인한 자료는 없다.
- 협의가 구체적인 조달 계획으로 이어지면 방산업체의 수주 기회가 늘 수 있다. 통상 압박이 커지면 대미 수출기업의 투자 부담과 이익 전망을 다시 봐야 한다. 방산주는 강했지만 장 마감 뒤 기사가 당일 상승을 설명하지는 않는다. 후속 협상에서 조달 품목·발주 규모와 투자 이행 조건이 공개되는지 본다. 일정은 미확정이다.
- 별도 통상 일정으로 전일 저장한 산업통상부 자료 발췌에 미국 무역법 301조 서면의견 마감 2027년 1월 5일, 공청회 1월 25일이 기재돼 있다. 발췌에 기준 시각·시간대가 없어 한국 시각으로 환산하지 않는다. 22일 변경 여부는 확인하지 못했다. 기존 제안과 최종 세율을 구분한다.

### 국가인프라기본법안 발의

- 매일경제(infra, 18:32 보도)에 따르면 국회 국토교통위원회 여야 간사가 22일 법안을 공동대표발의했다. 전력·용수·교통망 투자의 우선순위와 공급 시기를 조율하려는 안이다. 해당 보도 외에 독립적인 확인은 없으며 예산이나 착공이 확정된 단계는 아니다.
- 계획과 예산이 연결되면 전력설비·건설업체는 발주 시기를 가늠하기 쉬워지고 첨단산업 사업자는 기반시설 지연 위험을 줄일 수 있다. 후순위 사업은 지연될 수 있다. 건설업종(-0.58%)과 전력기기주가 하락해 당일 수혜를 뒷받침하는 주가 움직임은 없었다. 소관위 심사, 투자 우선순위와 예산 반영 여부를 확인한다. 일정 미확정이다.

## 움직인 종목의 이유

`kr_movers.json` groups 기준이다. 19:02:00 수집, 코스피 거래대금 상위 개별주 60개 중 56개를 확인했다. 각 묶음의 구성 종목·업종을 국내외 수집 기사에서 검색했다. 장중 기사 수치로 종가를 대체하지 않는다. 지수 기여도 수치는 없다.

| ID | KRX 등락률 | 근거와 한계 |
|---|---|---|
| g1 | SK하이닉스 -5.21%, 삼성전자 -3.61%, SK스퀘어 -5.86%, 한미반도체 -6.51%, 이수페타시스 -5.56% | 서울경제·한국경제TV·헤럴드경제(tools, exemption, sales, close)가 대중 수출통제 강화에 따른 장비 판매·정비 제한과 수요 둔화 우려를 보도했다. 한미반도체는 장중 장비주 기사에 등장한다. SK스퀘어·이수페타시스의 별도 재료는 확인하지 못했다. |
| g2 | 삼성바이오로직스 +2.93%, 삼성에피스홀딩스 +14.16% | 확인된 재료 없음. 제약업종 등락만으로 두 회사의 개별 호재를 추정하지 않는다. |
| g3 | 기아 +3.68% | 확인된 재료 없음. 전일 현대차그룹 로봇 관련 보도는 22일 기아 상승의 독립 근거가 아니다. |
| g4 | 삼성전기 -5.7%, 대덕전자 -6.56% | 확인된 재료 없음. 반도체 제조장비 관련 기사를 두 회사의 직접 규제 근거로 쓰지 않는다. |
| g5 | 삼성SDI -6.17% | 확인된 재료 없음. 2차전지 대표 ETF 하락은 비교 자료다. |

## 학습·복기

직전 발행본은 `kr/posts/2026-12-21.html`, 요약은 `trial/prev_post.html`, 연결된 기록은 `kr-2026-12-21-cycle`이다. 이 기록의 candidate_ids와 reviewed_ids가 가리키는 원가설에서 조건을 확인했다.

**하루 기준은 유효하다.** `kr_stance.json`의 21일 invalidation은 KOSPI, below, 5,147이다(21일 20일선 5,147.45를 반올림). `kr_stance_eval.json`의 22일 observed는 5,173.41, verdict는 유효다. 종가 기준은 충족했다. 전일 wait_for의 다른 두 항목은 아래와 같이 24일 마감까지 남는다.

### 외국인 순매도 강도

- 가설 `kr-2026-12-17-foreign-selling-peak` · 복기 `kr-2026-12-22-review-foreign-selling-peak`. 확인 기간은 12월 18일 09:00~24일 15:30 KST다. 직전 12월 11~17일 합계는 등록 당시 -78,164억원이었다. 17일 값이 -4,542억원에서 -4,259억원으로 갱신돼 지금 다시 더하면 -77,881억원이다. 미리 정한 문턱은 바꾸지 않는다.
- 18·21·22·23·24일 코스피 외국인 순매수 합계가 **-39,082억원 초과**면 매도 강도 둔화를 지지한다. **-39,082억원 이하**면 철회한다. 21일 잠정 -4,808억원을 최신 -4,757억원으로 바꿔 합산했다. 전일 인계한 이틀 합계 -7,483억원을 그대로 이월하지 않는다.
- 현재 사흘 합계는 **-18,819억원**이다(22일 당일 잠정 포함). 앞선 값이 바뀌지 않으면 23~24일 합계 **-20,263억원 이하**가 철회 조건이다. 24일에 같은 파일의 다섯 날짜를 다시 합산하고 잠정 여부를 붙인다. 판정은 순매수 전환 여부와 무관하다.
- 12월 18일 장에 대한 복기(`kr-2026-12-18-review-foreign-selling-peak`)는 마이크론 실적에 따른 이익 전망 하향을 확인하지 못했다. 이번 자료에서도 새로운 하향 근거는 확인하지 못했다. 수급 집계로는 EWY 분배금 결제와 반도체 비중 축소의 영향을 구별하지 못한다. 펀드별 현금 수요와 업종별 순매매가 필요하다.

### 현대차 급등분 유지

- 가설 `kr-2026-12-21-hyundai-robot-rerating` · 복기 `kr-2026-12-22-review-hyundai-robot-rerating`. 기간은 12월 22일 09:00~24일 15:30 KST다. 등록 기준은 18일 272,500원과 21일 314,000원(+15.23%)의 중간값 293,250원이다. 18일 값은 직전 글에서 등락률로 역산해 호가 단위에 맞춘 값이다.
- 22일 현대차 316,000원(+0.64%), 기아 +3.68%, 현대모비스 +0.78%, 현대오토에버 -1.58%(`kr_stock_moves.json`). 첫날 급등분을 바로 반납한다는 설명은 약해졌다. **24일 현대차 KRX 종가 293,250원 이상**이면 상승분 절반 이상 유지로 재평가 해석을 지지한다. **미만**이면 하루 쏠림을 우선한다. 중간에 이 선을 지켰는지는 최종 조건이 아니다. 새 계약이나 공시가 나오면 기존 기대와 구분한다.
- 두 건 모두 watch, open이다. 방향과 원인은 각각 undecidable이다. 가격 조건을 충족해도 원인이 입증되지는 않는다. 실행과 손익 근거는 없다. 두 건 모두 오늘 복기했으므로 미검토 이월 항목(unresolved)은 비었다.

### 계산 근거

금리차는 `kr_econ.json`의 expectations.growth와 credit을 먼저 쓰고 series에서 검산했다. 연% 차이에 100을 곱해 bp로 바꿨다. 21일 → 22일 국고채 10년 3.671 → 3.651, 3년 3.528 → 3.475, 회사채 AA- 3년 4.212 → 4.162다. 국고채 10년−3년은 14.3 → 17.6bp(+3.3bp), AA- 3년−국고채 3년은 68.4 → 68.7bp(+0.3bp)다. 수급은 `kr_flows.json` KOSPI.rows의 날짜별 foreign(억원)을 합산했다. -2,675 - 4,757 - 11,387 = -18,819, 남은 경계는 -39,082 - (-18,819) = -20,263이다. 재현 명령은 아래와 같다.

```sh
python3 - <<'PY'
import json
from decimal import Decimal as D
f = json.load(open('kr/data/kr_flows.json'))['KOSPI']['rows']
assert [r['date'] for r in f[:3]] == ['2026-12-22', '2026-12-21', '2026-12-18']
n = sum(r['foreign'] for r in f[:3])
print(n, -39082-n, sum(r['foreign'] for r in f[3:8]))
print((272500+314000)//2, round(json.load(open('kr/data/kr_technical.json'))['코스피']['ma']['ma20']))
s = json.load(open('kr/data/kr_econ.json'), parse_float=D)['series']
for a in ['국고채 10년', '회사채 AA- 3년']:
    x, y = s[a], s['국고채 3년']
    assert x['date'] == y['date'] == '2026-12-22' and x['prev_date'] == y['prev_date'] == '2026-12-21'
    print(a, [(x[k]-y[k])*100 for k in ['prev','value']], x['bp']-y['bp'])
PY
```

## 출처와 저장 증거

아래 시세 두 건과 기사 표의 ID는 이번 cycle의 sources와 일치한다. 링크는 스냅샷에 있던 주소이며 원문을 새로 열지 않았다. 보도는 저장된 제목·요약에서 확인한 범위에 한정한다. 국내 당일 기사는 `kr/data/news/2026-12-22.json`의 guid, before는 전일 파일, cbs와 cnbc는 `data/news/2026-12-21.json`의 항목이다. 미국 파일명은 거래일이며 두 기사의 발행일은 22일이다. 국내 뉴스 파일은 별도 수집 시각이 없어 19:27:32의 목록 작성 시각만 확인된다. 미국 뉴스는 19:47:40 수집했다. 이번 cycle의 증거 관찰 시각은 모두 22일 20:09:55 KST다.

- [kr_data_1222](research/kr/evidence/b8c11ee8fa2785e919bb9a0cb7e0b8c5b70d61814353caac8148f0f045ce8c24) · 12-22 19:27:32 KST · kr/data/_collect_status.json stamped_at 기준 시세·지표 발췌. 네이버 지수·투자자별 동향(양 시장 22일 잠정)·업종, yfinance KRX 일봉·대표 ETF·세션, 한은 ECOS, 전일 판단 평가. 원본별 수집 시각과 해시 포함.
- [us_data_1221](research/kr/evidence/0cef9cc16c81ef5a4199c47e601de605a1c4315c8b1f37f2ebabb48edac0e792) · 12-22 19:33:31 KST · data/market_data.json 12월 21일 미국 거래일. 네이버 국채 15:59 ET 호가와 yfinance 시세 발췌. 자료 생성 시각은 collect.collected_at.

| 증거 ID | 발행 시각(KST) | 매체 · 기사 식별자 | 저장된 기사 URL |
|---|---|---|---|
| [before](research/kr/evidence/87e1e3ce38f7294d34d237e972b68866948d1cffc05a7f9065810f8842afe5d6) | 12-21 13:24:17 | 이데일리 · 018-0006428644 | <https://n.news.naver.com/mnews/article/018/0006428644> |
| [ai](research/kr/evidence/a5898364149e5fcc25c32f1a63e3b1cf8235ee37c3dca4d08267f70ef9ef6783) | 12-22 04:44:15 | 아시아경제 · 277-0005859340 | <https://n.news.naver.com/mnews/article/277/0005859340> |
| [hbm_se](research/kr/evidence/fd7955c096262ef7780ad2bc3088315b393a97e7d352670a076ca92288a341e2) | 12-22 08:23:11 | 서울경제 · 011-0004695279 | <https://n.news.naver.com/mnews/article/011/0004695279> |
| [counter](research/kr/evidence/4165dae49b5b8568ae4922ca9fb7a12b7ff94042d433bc03ff9ad5382b691143) | 12-22 09:20:11 | 뉴시스 · 003-0014398419 | <https://n.news.naver.com/mnews/article/003/0014398419> |
| [tools](research/kr/evidence/d4e171d376056f2c8687a458b7b5e49d0852e2f3b39831e8f19240c6bb3553f7) | 12-22 10:28:14 | 서울경제 · 011-0004695353 | <https://n.news.naver.com/mnews/article/011/0004695353> |
| [exemption](research/kr/evidence/09bcd9ac7b578c6dd7959d3bfcee8dcd929a1d2a394b0600e09b4126f42688e0) | 12-22 10:29:29 | 한국경제TV · 215-0001277067 | <https://n.news.naver.com/mnews/article/215/0001277067> |
| [hbm_fn](research/kr/evidence/add9c1aa79776ebf1af11899218fadf383cd1fc8722f1fa2b2a9e1435b76683a) | 12-22 15:30:18 | 파이낸셜뉴스 · 014-0005623108 | <https://n.news.naver.com/mnews/article/014/0005623108> |
| [sales](research/kr/evidence/bf30e3a2cf09eaff2fd7bce5b64c4b88315fc90cf5deb5232cac028f64dde352) | 12-22 16:37:13 | 헤럴드경제 · 016-0002740483 | <https://n.news.naver.com/mnews/article/016/0002740483> |
| [briefing](research/kr/evidence/eea8d251c32695a179a2566f14d7a460f3edc394c9a5fa263daab3236952de6e) | 12-22 18:02:08 | 노컷뉴스 · 079-0004223004 | <https://n.news.naver.com/mnews/article/079/0004223004> |
| [close](research/kr/evidence/bc82d68bd42f1f9395e7fd68349b6c8162829524adffc1a42bd2ba8bdf7ae8a4) | 12-22 18:05:10 | 서울경제 · 011-0004695602 | <https://n.news.naver.com/mnews/article/011/0004695602> |
| [infra](research/kr/evidence/83212e9425056707172e15b2706700be704f891fd46804c17d8e1b44c039433b) | 12-22 18:32:10 | 매일경제 · 009-0005781499 | <https://n.news.naver.com/mnews/article/009/0005781499> |
| [cnbc](research/kr/evidence/ef70241f4fb9c6b6183a2eda14fe97ad66105ff16863bab2bc77e14c7baa0b77) | 12-22 18:50:54 | CNBC · cnbc | <https://www.cnbc.com/2026/12/22/asml-us-export-chip-rules-match-act-china.html> |
| [cbs](research/kr/evidence/e93edea80d9654773b27e0329fb1c6048aae86a806a155a118ae66c53c62e280) | 12-22 19:35:54 | CBS News · cbs | <https://www.cbsnews.com/news/ai-export-controls-nvidia-congress/> |

### 이전 판단에서 이어진 근거

- [kr_data_1217](research/kr/evidence/ee5ecdc209887032de7359803fbc5964fa4fb7853d0d357c067cdd176abe2d87) · 당시 관찰 12-17 19:50:00 KST
- [kr_data_1218](research/kr/evidence/38852d78c887b2d7e843e273942123ecef952bed48db4875add3f38f819dd70d) · 당시 관찰 12-19 14:37:00 KST
- [press_1218](research/kr/evidence/7d3fc4cc35a21b5e86e9cdf92b3a53575d1b0d8ccb379706a28a76ee674a6638) · 당시 관찰 12-19 14:37:30 KST
  - 마이크론 실적 · 연합인포맥스 <https://kbthink.com/news-list/view.html?newsId=20261218093717908>
  - 마이크론 실적 · 세계일보 <https://www.segye.com/newsView/20261218502723>
  - 마이크론 실적 · 더페어 <https://www.thefairnews.co.kr/news/articleView.html?idxno=98059>
- [kr_data_1221](research/kr/evidence/d5583ccd67876abe02ecc9bae938e6ff888f75639615501b7fe42847d711291e) · 당시 관찰 12-21 20:43:00 KST
- [press_1221](research/kr/evidence/0f027976340c8b5fb6b3250a745908f5f8e8699e622e1655fc84826c98324706) · 당시 관찰 12-21 20:43:30 KST
  - 현대차 · 비즈니스포스트 <https://www.businesspost.co.kr/BP?command=article_view&num=454985>
  - 현대차그룹 · 여성신문 <https://www.womennews.co.kr/news/articleView.html?idxno=285953>
  - 현대차 · 남도일보 <https://www.namdonews.com/news/articleView.html?idxno=932867>
  - 자동차 규제 · 디지털투데이 <https://www.digitaltoday.co.kr/news/articleView.html?idxno=724238>
  - 301조 · 산업통상부 <https://www.motir.go.kr/kor/article/ATCL3f49a5a8c/172453/view>
  - 기존 중국 공장 예외 · SBS Biz <https://biz.sbs.co.kr/amp/article/20000351734>

### 공개 시세 수집 경로

시세는 위 정본 파일에서 읽었다. 아래는 수집 코드(`scripts/kr/sources.py`, `scripts/kr/econ.py`, `scripts/us/yield_cut.py`)에 나타난 주소다. 네이버의 날짜·시장·페이지 변수는 조회 형식을 표시한다. yfinance 자료에는 개별 요청 URL이 없어 원자료 경로와 필드를 위에 명시했다.

- 지수 · <https://m.stock.naver.com/api/index/KOSPI/basic> · <https://m.stock.naver.com/api/index/KOSDAQ/basic>
- 시가·고가·저가·전일 종가 · <https://m.stock.naver.com/api/index/KOSPI/integration> · <https://m.stock.naver.com/api/index/KOSDAQ/integration>
- 분봉 · <https://api.stock.naver.com/chart/domestic/index/KOSPI/minute?count=400> · <https://api.stock.naver.com/chart/domestic/index/KOSDAQ/minute?count=400>
- 투자자별 수급 · <https://m.stock.naver.com/api/index/KOSPI/trend?bizdate=20261222> · <https://m.stock.naver.com/api/index/KOSDAQ/trend?bizdate=20261222> · 과거 행은 bizdate를 해당 거래일로 바꾼다.
- 업종 · <https://m.stock.naver.com/api/stocks/industry?menu=industry&pageSize=60> · 종목 분류 <https://m.stock.naver.com/api/stocks/industry?menu=industry&pageSize=100>
- 거래대금 · <https://m.stock.naver.com/api/stocks/marketValue/all?page=1&pageSize=100> 첫 페이지부터 집계
- 국내 금리 · <https://ecos.bok.or.kr/api> 일별 817Y002, 월별 722Y001
- 미국 국채 · <https://m.stock.naver.com/front-api/chart/pricesByPeriod?chartInfoType=governmentBond&scriptChartType=day&category=bond&reutersCode=US10YT%3DRR> · <https://m.stock.naver.com/front-api/chart/pricesByPeriod?chartInfoType=governmentBond&scriptChartType=day&category=bond&reutersCode=US2YT%3DRR>


{"data_cutoff":"2026-12-22T20:09:55+09:00","direction":"undecidable","hash":"b0ce30bbbdf0fb8321d025f6b96e81ff0d37a07a23d1d9fae927913b9d2d2c3c","hypothesis_id":"kr-2026-12-17-foreign-selling-peak","id":"kr-2026-12-22-review-foreign-selling-peak","input_hash":"983b58f33f9a9ef5362a2b92658b3bba25041f7437f8080830111e0728c26a0b","market":"kr","mechanism":"undecidable","performance":{"reason":"관찰만 했다. 거래 체결이나 비용을 반영한 실현 손익 자료가 없다.","status":"unavailable"},"previous_hash":"800c7d2abfd2decaa3647d86831e81543197a778e49ab908eecd7aed93792221","rationale":"12월 18~24일 중 세 거래일이 지났다. 코스피 외국인 순매수는 18일 -2,675억원, 21일 -4,757억원(전일 잠정 -4,808억원에서 갱신), 22일 -11,387억원(당일 잠정)으로 합계 -18,819억원이다. 17일에 정한 기준은 그대로 둔다. 현재 값이 유지되면 23~24일 합계가 -20,263억원 이하일 때 닷새 합계가 -39,082억원 이하가 돼 판단을 철회한다. 22일 매도 확대는 매도세 진정 전망에 불리하지만 두 거래일이 남아 방향은 유보한다. 헤럴드경제는 삼성전자와 SK하이닉스에 외국인 매도가 집중됐다고 보도했다. 미 하원의 대중 수출통제 강화 법안 가결로 새 위험도 생겼다. 계좌별 매매와 펀드 현금 수요를 알 수 없어 기존 비중 조정, EWY 분배금 결제 효과와 규제 우려의 기여도를 가리지 못한다. 24일 마감 후 일별 갱신치와 잠정 여부를 다시 확인한다.","recorded_at":"2026-12-22T11:09:55.658258+00:00","report_date":"2026-12-22","sources":[{"id":"kr_data_1222","observed_at":"2026-12-22T20:09:55+09:00","provenance":"kr/data/_collect_status.json stamped_at 기준 시세·지표 발췌. 네이버 지수·투자자별 동향(양 시장 22일 잠정)·업종, yfinance KRX 일봉·대표 ETF·세션, 한은 ECOS, 전일 판단 평가. 원본별 수집 시각과 해시 포함.","published_at":"2026-12-22T19:27:32+09:00","sha256":"b8c11ee8fa2785e919bb9a0cb7e0b8c5b70d61814353caac8148f0f045ce8c24","snapshot":"evidence/b8c11ee8fa2785e919bb9a0cb7e0b8c5b70d61814353caac8148f0f045ce8c24"},{"id":"before","observed_at":"2026-12-22T20:09:55+09:00","provenance":"이데일리 https://n.news.naver.com/mnews/article/018/0006428644 (kr/data/news/2026-12-21.json 수집 요약, 원문 미열람)","published_at":"2026-12-21T13:24:17+09:00","sha256":"87e1e3ce38f7294d34d237e972b68866948d1cffc05a7f9065810f8842afe5d6","snapshot":"evidence/87e1e3ce38f7294d34d237e972b68866948d1cffc05a7f9065810f8842afe5d6"},{"id":"sales","observed_at":"2026-12-22T20:09:55+09:00","provenance":"헤럴드경제 https://n.news.naver.com/mnews/article/016/0002740483 (kr/data/news/2026-12-22.json 수집 요약, 원문 미열람)","published_at":"2026-12-22T16:37:13+09:00","sha256":"bf30e3a2cf09eaff2fd7bce5b64c4b88315fc90cf5deb5232cac028f64dde352","snapshot":"evidence/bf30e3a2cf09eaff2fd7bce5b64c4b88315fc90cf5deb5232cac028f64dde352"},{"id":"close","observed_at":"2026-12-22T20:09:55+09:00","provenance":"서울경제 https://n.news.naver.com/mnews/article/011/0004695602 (kr/data/news/2026-12-22.json 수집 요약, 원문 미열람)","published_at":"2026-12-22T18:05:10+09:00","sha256":"bc82d68bd42f1f9395e7fd68349b6c8162829524adffc1a42bd2ba8bdf7ae8a4","snapshot":"evidence/bc82d68bd42f1f9395e7fd68349b6c8162829524adffc1a42bd2ba8bdf7ae8a4"},{"id":"tools","observed_at":"2026-12-22T20:09:55+09:00","provenance":"서울경제 https://n.news.naver.com/mnews/article/011/0004695353 (kr/data/news/2026-12-22.json 수집 요약, 원문 미열람)","published_at":"2026-12-22T10:28:14+09:00","sha256":"d4e171d376056f2c8687a458b7b5e49d0852e2f3b39831e8f19240c6bb3553f7","snapshot":"evidence/d4e171d376056f2c8687a458b7b5e49d0852e2f3b39831e8f19240c6bb3553f7"},{"id":"cbs","observed_at":"2026-12-22T20:09:55+09:00","provenance":"CBS News https://www.cbsnews.com/news/ai-export-controls-nvidia-congress/ (data/news/2026-12-21.json 수집 요약, 원문 미열람)","published_at":"2026-12-22T05:35:54-05:00","sha256":"e93edea80d9654773b27e0329fb1c6048aae86a806a155a118ae66c53c62e280","snapshot":"evidence/e93edea80d9654773b27e0329fb1c6048aae86a806a155a118ae66c53c62e280"}],"status":"open","type":"review"}
{"data_cutoff":"2026-12-22T20:09:55+09:00","direction":"undecidable","hash":"f5bcd2ddbbe61e2b6ebb2a2b6f8ccc2261b21dc4a9d50341162b28ded5de1d7b","hypothesis_id":"kr-2026-12-21-hyundai-robot-rerating","id":"kr-2026-12-22-review-hyundai-robot-rerating","input_hash":"b415de613d3444a1da6f6c6f06ff8b1ec9539c4cf746803846903acddceb1b8c","market":"kr","mechanism":"undecidable","performance":{"reason":"관찰만 했다. 거래 체결이나 비용을 반영한 실현 손익 자료가 없다.","status":"unavailable"},"previous_hash":"b0ce30bbbdf0fb8321d025f6b96e81ff0d37a07a23d1d9fae927913b9d2d2c3c","rationale":"12월 22일 현대차는 316,000원(+0.64%)으로 21일 종가 314,000원을 웃돌았다. 코스피가 2.21% 하락한 날 기아(+3.68%)와 현대모비스(+0.78%)도 올라 첫날부터 상승분을 대부분 반납한다는 설명은 약해졌다. 다만 현대오토에버(-1.58%)와 로봇 대표 ETF(-2.4185%)는 내렸다. 자동차 업종 강세와 로봇 사업에 대한 재평가를 구분할 신규 계약·실적 근거가 이번 자료에 없다. 24일 현대차 종가가 293,250원 이상인지로 방향을 판단하고 그 사이 새 공시가 있으면 기존 기대와 구분한다. 아직 첫날이므로 방향과 원인 모두 유보한다.","recorded_at":"2026-12-22T11:09:55.710050+00:00","report_date":"2026-12-22","sources":[{"id":"kr_data_1222","observed_at":"2026-12-22T20:09:55+09:00","provenance":"kr/data/_collect_status.json stamped_at 기준 시세·지표 발췌. 네이버 지수·투자자별 동향(양 시장 22일 잠정)·업종, yfinance KRX 일봉·대표 ETF·세션, 한은 ECOS, 전일 판단 평가. 원본별 수집 시각과 해시 포함.","published_at":"2026-12-22T19:27:32+09:00","sha256":"b8c11ee8fa2785e919bb9a0cb7e0b8c5b70d61814353caac8148f0f045ce8c24","snapshot":"evidence/b8c11ee8fa2785e919bb9a0cb7e0b8c5b70d61814353caac8148f0f045ce8c24"}],"status":"open","type":"review"}
{"candidate_ids":[],"central_questions":["미 하원에서 대중 반도체 수출통제 강화 법안이 통과된 뒤 코스피 외국인 매도가 커졌다. 12월 18~24일 매도 규모가 직전 닷새의 절반 아래로 줄어들 수 있는가?","코스피 하락에도 현대차가 전날 급등분을 지켰다. 24일에도 상승분의 절반을 지키는가? 로봇 사업 재평가를 뒷받침할 별도 근거가 있는가?"],"data_cutoff":"2026-12-22T20:09:55+09:00","hash":"a553dea0bd7629729e5796bf7c9b9b4f7363256c4a78e258740556723c5db259","id":"kr-2026-12-22-cycle","input_hash":"c7ef3f6363603db65285be8860f340041727c7659b358b94d4df7cd964ed28dc","market":"kr","no_candidate_reason":"기존 두 판단의 확인 기간이 남았다. 수출통제 강화 법안은 의회 통과까지 확인했으나 허가 조건과 시행 시점이 불명확하다. 지금 반도체주 등락만으로 규제 영향과 기존 매도세를 가를 수 없어 별도 전망을 세우지 않는다.","previous_hash":"f5bcd2ddbbe61e2b6ebb2a2b6f8ccc2261b21dc4a9d50341162b28ded5de1d7b","recorded_at":"2026-12-22T11:09:55.761841+00:00","report_date":"2026-12-22","reviewed_ids":["kr-2026-12-22-review-foreign-selling-peak","kr-2026-12-22-review-hyundai-robot-rerating"],"sources":[{"id":"kr_data_1222","observed_at":"2026-12-22T20:09:55+09:00","provenance":"kr/data/_collect_status.json stamped_at 기준 시세·지표 발췌. 네이버 지수·투자자별 동향(양 시장 22일 잠정)·업종, yfinance KRX 일봉·대표 ETF·세션, 한은 ECOS, 전일 판단 평가. 원본별 수집 시각과 해시 포함.","published_at":"2026-12-22T19:27:32+09:00","sha256":"b8c11ee8fa2785e919bb9a0cb7e0b8c5b70d61814353caac8148f0f045ce8c24","snapshot":"evidence/b8c11ee8fa2785e919bb9a0cb7e0b8c5b70d61814353caac8148f0f045ce8c24"},{"id":"us_data_1221","observed_at":"2026-12-22T20:09:55+09:00","provenance":"data/market_data.json 12월 21일 미국 거래일. 네이버 국채 15:59 ET 호가와 yfinance 시세 발췌. 자료 생성 시각은 collect.collected_at.","published_at":"2026-12-22T19:33:31+09:00","sha256":"0cef9cc16c81ef5a4199c47e601de605a1c4315c8b1f37f2ebabb48edac0e792","snapshot":"evidence/0cef9cc16c81ef5a4199c47e601de605a1c4315c8b1f37f2ebabb48edac0e792"},{"id":"briefing","observed_at":"2026-12-22T20:09:55+09:00","provenance":"노컷뉴스 https://n.news.naver.com/mnews/article/079/0004223004 (kr/data/news/2026-12-22.json 수집 요약, 원문 미열람)","published_at":"2026-12-22T18:02:08+09:00","sha256":"eea8d251c32695a179a2566f14d7a460f3edc394c9a5fa263daab3236952de6e","snapshot":"evidence/eea8d251c32695a179a2566f14d7a460f3edc394c9a5fa263daab3236952de6e"},{"id":"infra","observed_at":"2026-12-22T20:09:55+09:00","provenance":"매일경제 https://n.news.naver.com/mnews/article/009/0005781499 (kr/data/news/2026-12-22.json 수집 요약, 원문 미열람)","published_at":"2026-12-22T18:32:10+09:00","sha256":"83212e9425056707172e15b2706700be704f891fd46804c17d8e1b44c039433b","snapshot":"evidence/83212e9425056707172e15b2706700be704f891fd46804c17d8e1b44c039433b"},{"id":"exemption","observed_at":"2026-12-22T20:09:55+09:00","provenance":"한국경제TV https://n.news.naver.com/mnews/article/215/0001277067 (kr/data/news/2026-12-22.json 수집 요약, 원문 미열람)","published_at":"2026-12-22T10:29:29+09:00","sha256":"09bcd9ac7b578c6dd7959d3bfcee8dcd929a1d2a394b0600e09b4126f42688e0","snapshot":"evidence/09bcd9ac7b578c6dd7959d3bfcee8dcd929a1d2a394b0600e09b4126f42688e0"},{"id":"close","observed_at":"2026-12-22T20:09:55+09:00","provenance":"서울경제 https://n.news.naver.com/mnews/article/011/0004695602 (kr/data/news/2026-12-22.json 수집 요약, 원문 미열람)","published_at":"2026-12-22T18:05:10+09:00","sha256":"bc82d68bd42f1f9395e7fd68349b6c8162829524adffc1a42bd2ba8bdf7ae8a4","snapshot":"evidence/bc82d68bd42f1f9395e7fd68349b6c8162829524adffc1a42bd2ba8bdf7ae8a4"},{"id":"tools","observed_at":"2026-12-22T20:09:55+09:00","provenance":"서울경제 https://n.news.naver.com/mnews/article/011/0004695353 (kr/data/news/2026-12-22.json 수집 요약, 원문 미열람)","published_at":"2026-12-22T10:28:14+09:00","sha256":"d4e171d376056f2c8687a458b7b5e49d0852e2f3b39831e8f19240c6bb3553f7","snapshot":"evidence/d4e171d376056f2c8687a458b7b5e49d0852e2f3b39831e8f19240c6bb3553f7"},{"id":"ai","observed_at":"2026-12-22T20:09:55+09:00","provenance":"아시아경제 https://n.news.naver.com/mnews/article/277/0005859340 (kr/data/news/2026-12-22.json 수집 요약, 원문 미열람)","published_at":"2026-12-22T04:44:15+09:00","sha256":"a5898364149e5fcc25c32f1a63e3b1cf8235ee37c3dca4d08267f70ef9ef6783","snapshot":"evidence/a5898364149e5fcc25c32f1a63e3b1cf8235ee37c3dca4d08267f70ef9ef6783"},{"id":"sales","observed_at":"2026-12-22T20:09:55+09:00","provenance":"헤럴드경제 https://n.news.naver.com/mnews/article/016/0002740483 (kr/data/news/2026-12-22.json 수집 요약, 원문 미열람)","published_at":"2026-12-22T16:37:13+09:00","sha256":"bf30e3a2cf09eaff2fd7bce5b64c4b88315fc90cf5deb5232cac028f64dde352","snapshot":"evidence/bf30e3a2cf09eaff2fd7bce5b64c4b88315fc90cf5deb5232cac028f64dde352"},{"id":"hbm_fn","observed_at":"2026-12-22T20:09:55+09:00","provenance":"파이낸셜뉴스 https://n.news.naver.com/mnews/article/014/0005623108 (kr/data/news/2026-12-22.json 수집 요약, 원문 미열람)","published_at":"2026-12-22T15:30:18+09:00","sha256":"add9c1aa79776ebf1af11899218fadf383cd1fc8722f1fa2b2a9e1435b76683a","snapshot":"evidence/add9c1aa79776ebf1af11899218fadf383cd1fc8722f1fa2b2a9e1435b76683a"},{"id":"counter","observed_at":"2026-12-22T20:09:55+09:00","provenance":"뉴시스 https://n.news.naver.com/mnews/article/003/0014398419 (kr/data/news/2026-12-22.json 수집 요약, 원문 미열람)","published_at":"2026-12-22T09:20:11+09:00","sha256":"4165dae49b5b8568ae4922ca9fb7a12b7ff94042d433bc03ff9ad5382b691143","snapshot":"evidence/4165dae49b5b8568ae4922ca9fb7a12b7ff94042d433bc03ff9ad5382b691143"},{"id":"hbm_se","observed_at":"2026-12-22T20:09:55+09:00","provenance":"서울경제 https://n.news.naver.com/mnews/article/011/0004695279 (kr/data/news/2026-12-22.json 수집 요약, 원문 미열람)","published_at":"2026-12-22T08:23:11+09:00","sha256":"fd7955c096262ef7780ad2bc3088315b393a97e7d352670a076ca92288a341e2","snapshot":"evidence/fd7955c096262ef7780ad2bc3088315b393a97e7d352670a076ca92288a341e2"},{"id":"cbs","observed_at":"2026-12-22T20:09:55+09:00","provenance":"CBS News https://www.cbsnews.com/news/ai-export-controls-nvidia-congress/ (data/news/2026-12-21.json 수집 요약, 원문 미열람)","published_at":"2026-12-22T05:35:54-05:00","sha256":"e93edea80d9654773b27e0329fb1c6048aae86a806a155a118ae66c53c62e280","snapshot":"evidence/e93edea80d9654773b27e0329fb1c6048aae86a806a155a118ae66c53c62e280"},{"id":"cnbc","observed_at":"2026-12-22T20:09:55+09:00","provenance":"CNBC https://www.cnbc.com/2026/12/22/asml-us-export-chip-rules-match-act-china.html (data/news/2026-12-21.json 수집 요약, 원문 미열람)","published_at":"2026-12-22T09:50:54+00:00","sha256":"ef70241f4fb9c6b6183a2eda14fe97ad66105ff16863bab2bc77e14c7baa0b77","snapshot":"evidence/ef70241f4fb9c6b6183a2eda14fe97ad66105ff16863bab2bc77e14c7baa0b77"},{"id":"before","observed_at":"2026-12-22T20:09:55+09:00","provenance":"이데일리 https://n.news.naver.com/mnews/article/018/0006428644 (kr/data/news/2026-12-21.json 수집 요약, 원문 미열람)","published_at":"2026-12-21T13:24:17+09:00","sha256":"87e1e3ce38f7294d34d237e972b68866948d1cffc05a7f9065810f8842afe5d6","snapshot":"evidence/87e1e3ce38f7294d34d237e972b68866948d1cffc05a7f9065810f8842afe5d6"}],"type":"cycle","unresolved":[]}
