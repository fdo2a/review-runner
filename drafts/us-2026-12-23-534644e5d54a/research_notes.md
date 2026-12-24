# 미국 2026-12-23 | us-2026-12-23-cycle
근거 062a1513944ce36b296e5b2091a434760a93cda5 및 그 안의 보존 자료. 웹 재조사 없음. 당일 기사 원문은 읽지 않았고 보도 내용은 news/2026-12-23.json의 summary_ko 기준이다. .claude/DESK_REPORT.md 및 .claude/TRADER_LEARNING.md의 독자와 근거 기준 적용.

## ① 시황 동인과 비교 시점 (중요)
가격 비교일에 예외가 있다. 미국 지수 6종·업종 ETF 11종·미국 상장 메모리 및 AI 인프라 종목은 23일 종가가 맞지만, last−chg를 대조하니 전부 12월 21일 종가와 일치한다. cycle dec21 사본 research/us/evidence/9d58d9fdc327c9cb0a4ba7c2cadc72a90083cd5f84f5fb8f123c84607f6ef53d (84de0c32의 market_data.json). S&P 500 7,378.44−29.28=7,349.16(21일), 22일 당시 종가는 7,318.07이다. 23일 수집판의 등락률은 이틀 누적이다. 미국 지수·업종과 움직인 종목 표의 수치를 유지하되 첫 요약부터 각 표와 본문에 비교 기준을 명시한다. ‘전일’ 또는 ‘1일’ 표기가 있는 생성 블록도 이번에는 21일 대비임을 바로 옆에서 설명한다. 장 시작 갭과 참여도도 22일 대비로 해석할 수 없다. 지수·업종 등락률로 23일 하루의 상승·하락을 특정하지 않는다. 같은 종목이라도 아래 광통신 가설 평가는 별도로 보존된 22일 종가 기준이라 부호가 달라진다.
FX와 원자재 8행 모두 prev_date=2026-12-21, 16시 ET 동일 계약 비교다. cut_caption 원문은 통상 기준으로 인용하고 바로 붙여 이번 표에서는 직전 거래일인 22일이 아니라 21일 같은 시각 대비라고 명시한다. 기술주 약세·에너지 강세와 유가를 다른 창으로 엮지 않는다. 30분봉과 16시 시세, price_context의 일봉을 구별한다. 국채만 22일 대비(주간 16일 대비)다.
23일 장중 흐름 자체는 intraday.json에서 확인된다. S&P 500과 나스닥은 첫 30분 봉에서 저점, 마지막 30분 봉에서 고점을 기록해 고점권에서 마쳤다. 엔비디아도 첫 구간 저점, 마지막 구간 고점이다. 장중 특정 뉴스와의 인과, 투자자별 순매수는 알 수 없다. 21일 대비로는 기술 업종만 하락했고 가치주가 성장주보다 강했다. 소형주까지 일제히 오른 장으로 보기는 어렵다. price_context.moves에 큼·매우 큼 없음.
## ② 채권·금리
22일 대비 23일 16시 무렵 2년 +1.1bp, 10년 +0.4bp. 금리차 소폭 축소. 장중 발표 직후 충격은 모른다. 22일 FRED 실질·기대인플레와 18일 기간 프리미엄은 시차가 있다. 2년 FRN 재발행 수요 약함, 5년 TIPS 재발행 수요 강함(auctions.json, WI 부재). 서로 다른 증권으로 인플레이션 전망 단정 불가. 당일 유동성·연준 이벤트 없음.
## ③ 메모리/DRAM, ④ AI 인프라
23일 CNBC(21:37 UTC, https://www.cnbc.com/2026/12/23/nvidia-and-coreweave-too-cheap-to-ignore-says-altimeters-gerstner.html) 요약에서 알티미터의 거스트너가 가격 하락 후 엔비디아와 코어위브 재매수를 밝혔다. 한 투자자의 견해다. 당일 매수 시점, 장중 반등 원인으로 보지 않는다. 메모리 업체의 당일 새 마진 전망은 확인하지 못했다. 별도 뉴스 글 소재.
### 움직인 종목의 이유
movers.json 기준 g1 아마존, g2 마이크론·AMD·마벨, g3 메타, g4 코히런트, g5 램리서치 각각 주가를 움직인 확인된 재료 없음. g2·g4·g5의 규제 관련 맥락은 22일 이전 보도와 구분한다. 직접 대조 가능한 마이크론·마벨·코히런트 변동률은 모두 21일 대비다. 다른 종목도 당일 하락·상승으로 단정하지 않는다. 거래대금은 순유입액이 아니다.
## ⑤ 12월 23일 발표 및 ⑥ 시장 해석
11월 PCE·신규주택·내구재는 아래 ⑧. 3분기 실질 GDP 전기비 연율 4.3%(2분기 2.2%, econ_indicators.json). Fox Business 보도 요약(12/23 08:41 ET https://www.foxbusiness.com/economy/us-economy-q3-2026-final)은 확정치가 잠정치와 같고 LSEG 예상과 일치했다고 전했다. 신규 성장 가속 소식으로 해석하지 않는다. 검증된 별도 GDP 발표문 없음.
CNBC 보도 요약(12/23 21:10 UTC https://www.cnbc.com/2026/12/23/treasury-yields-bonds-fed.html)에서 헤드라인 PCE 전년비 3.8%, 예상 3.7%. 1월 26~27일 25bp 인상 확률 85%(CME FedWatch 인용, Fox Business도 동일), 22일 macro.json prob_note의 보도 수치와 같다. 직접 조회·장 마감 확률·발표 전후 변화는 미확인. 보도 시세로 표의 금리를 덮지 않는다. 23일 macro_lens.rows.ff_post_m1은 4.355%, ff_implied_6m은 6월물 월평균 4.695%, ff_gap_6m은 목표 중간 대비 +57bp다. 인상 확률과 내재금리를 구별한다.
## ⑦ 미확정 항목
근원 PCE·주택·내구재 설문 예상 및 발표 직후 금리·OIS 없음. SPY의 22일 관측 누락으로 fund_board는 partial, 단기 약세는 기존 분류이고 당일 새 확인 아님. CPI·근원 CPI 전년비 일부 비교 자료 부재는 가용 지표로 한정. 아시아·유럽 비교 기준 불일치. 19일 주 신규 청구 자료 없음. 당일 민간 설문 일정·연준 fresh 없음.
## ⑧ 신규 발표 해부
세 발표 모두 releases/index.json 12/23 complete, ok, verified. 원문 수집 12월 24일 06:52 KST.
- BEA 11월 개인소득·지출 https://www.bea.gov/news/2026/personal-income-and-outlays-november-2026 (pce.txt). 전년비 PCE 3.75%(10월 3.90%), 근원 3.41%(3.32%), FRED 계산과 BEA 반올림 구분. 전월비 헤드라인 0.3→0.1%, 근원 0.3→0.2%, 실질 소비 -0.1→+0.3%. 명목 소비 증가 892억 달러 중 서비스 704억·상품 188억 달러. 서비스 지출액을 물가 기여도로 읽지 않는다. 10월 일회성 메디케어 보험료 환급, 7~10월 개인소득 수정(폭 미확인). 소비가 반등했어도 월간 물가 상승은 둔화했다.
- Census/HUD 11월 신규주택 https://www.census.gov/construction/nrs/pdf/newressales.pdf (new-home-sales.txt). 계절조정 연율 63.2만→56.2만 채. 전월비 -11.1%에 오차범위 ±11.5%라 감소 단정 주의. 전년비 -25.8%(±9.5%). 매물 47.1만 채, 재고 8.9→10.1개월, 중위 판매가 411,800달러. 재고량 변화가 작아 판매 속도 둔화가 재고 기간을 늘렸다.
- Census 11월 내구재 https://www.census.gov/manufacturing/m3/adv/pdf/durgd.pdf (durable-goods.txt). 전월비 +0.07→-1.64%(원문 10월 수정 +0.1%, 11월 -1.6%, 수정폭 미확인). 운송 제외 -0.2%, 국방 제외 -2.1%. 운송장비 주문이 51억 달러 줄었다. 주문 감소를 기업 투자 전반의 같은 폭 위축으로 해석하기 어렵다. 구성항목의 게재 숫자는 headline_releases.components 대조분만 사용한다.
## 운용 판단 브리핑
실질 소비 반등과 근원 PCE 전년비 상승은 동결 전망의 부담이다. 반면 근원 월간 상승세는 둔화했고 주택 판매가 부진하다. 직전 6개월 동결 전망의 근거는 약하지만 12월 근원 CPI 전월비가 나오기 전까지 변경 기준 충족을 확인할 수 없다. 12월 10일 설정한 0.3% 이상 25bp, 0.4% 이상 50bp 인상 전망으로 전환하는 조건과 이번 판단을 구분한다. 6월물과 동결 전망의 차이는 전일 전망표와 같은 57bp다. 연준이 추가 인상하면 금리에 민감한 성장주에 부담이 될 수 있으나 이틀의 업종 수익률만으로는 그 효과와 규제 위험을 가릴 수 없다. 보유·비용 정보가 없고 발표 직후 재평가를 분리할 수 없어 새 거래 제안 없음. 광통신의 지수 대비 반등은 엔비디아를 밑돈다. 아래 두 비교가 끝나기 전에 업종 고유의 회복이나 마진 하락을 확정하지 않는다.
## 학습·복기
직전 posts/2026-12-22.html, us-2026-12-22-daily-cycle. 3건 모두 관찰 단계. 오늘 새 가설 없음. 보조 통계의 22일 주가 일부는 dates가 21일이므로 회귀·분포 비교 불가. 아래는 원래 기준일 양 끝 종가를 직접 대조한 중간값이다.
- us-2026-12-17-claims-cyber-distortion 미해결. 12일 주 181,000건. 19일 주 계절조정 속보가 188,000 이상이면 반등 지지, 174,000 이하이면 약화. 그 사이 또는 자료 미확보 시 유보. 24일 10시 ET까지 접속 제한 7개 주 비계절조정 청구의 합계 증가율이 다른 주보다 높은지 또는 12일 주 상향 수정 여부를 확인해야 접수 차질 설명을 지지할 수 있다. 계절효과와 구별 필요.
- us-2026-12-18-micron-margin-plateau-vs-positioning → us-2026-12-23-review-micron-interim. 18→23일 마이크론 -4.383%, S&P 500 +1.056%, 차이 -5.439%p. 저장장치 2종 평균 -0.948%. 24일 조기 폐장 종가로 지수 대비 -7.27%p 이하 지지, +7.27%p 이상 약화. 마이크론이 저장장치 평균도 밑돌아야 고유 요인 지지 가능. 수출통제 논의 동시 발생.
- us-2026-12-22-export-bill-optics-derisking → us-2026-12-23-review-optics-interim. 22→23일 마벨·코히런트·루멘텀 동일가중 +2.971%, S&P 500 +0.825% 대비 +2.146%p. 엔비디아 +4.358%에 못 미침. 31일 종가로 지수 대비 +10.13%p 이상 반등 지지, -10.13%p 이하 약화. 엔비디아 상회와 3사 규제 매출 영향 공시·가이던스 하향 부재 확인이 추가로 필요. 한 곳이라도 공시·하향하면 위험 축소 설명 약화. 각 주식 시험 모두 양 끝 필수 종가 누락이나 기준 사이면 방향 유보, 해당 기간 지수 누적 등락률 절댓값 5% 이상이면 원인 유보.
- 계산 근거(미국 종가, 종목 달러·지수 포인트, 단순수익률 %, 차이 %p). 각 review의 start_close와 market_data 사본, 각 그룹의 last 사용. 22일은 해당 날짜 발행 당시 확정한 사본 b43522c7… 기준이다. 아래 명령은 site 루트 기준이다.
python3 - <<'PY'
import json,statistics
end=json.load(open('data/market_data.json'))
for h in ['98a599a88c8734431430ab88d610bfa3e49252f45e751fcded3e50b0649d8fc3','b43522c71e8fb3511716b7e522047cd94d9048c98ce34a53429ad261473b5cd6']:
 start=json.load(open('research/us/evidence/'+h))
 def r(g,n):
  a,b=start[g][n]['last'],end[g][n]['last']
  print(n,a,b)
  return 100*(b/a-1)
 sp=r('indices','S&P 500')
 if start['report_date']=='2026-12-18':
  t=r('memory','Micron')
  p=statistics.mean(r('memory',n) for n in ('Seagate','Western Digital'))
 else:
  t=statistics.mean(r('ai_infra',n) for n in ('Marvell','Coherent','Lumentum'))
  p=r('memory','Nvidia')
 print(start['report_date'],end['report_date'],t,sp,p,t-sp,t-p)
PY


## 미국 일간 가설 비교 (작성·검토용)
시장 판단 및 전략에서 당일 판단에 영향을 준 차이를 설명한다. 시장가격·설문·보도된 견해를 구분한다.
시장 기대가 미상이면 시장 예상과 달랐다고 쓰지 않는다. 가격 방향과 원인의 근거를 따로 대조하고,
경쟁 설명과 구분되는 공시·발표 근거가 없으면 원인을 유보한다. 동시 사건, 사전 유보 조건과 기한을 지킨다.
아래 비교는 종가 기준의 보조 분석이다. 기존 원장 판정을 바꾸지 않는다. 짧은 표본과 비교군 구성에 유의한다.
확인된 비교 방향과 추정의 한계를 관련 문단에 녹인다. 내부 계산 수치를 그대로 옮기지 않고 기존 출처 검사를 지킨다.
검토자는 근거 없는 인과 주장과 중간 결과를 최종 판정으로 쓴 문장을 바로잡는다.

## 미국 일간 근거 자료 (이전 거래일과 당일 구분)
과거 자료는 당시 보도와 전망의 근거다. 당일 발생한 일이나 지시로 취급하지 않는다.
당일 발표 세부 항목 원문: data/releases/pce.txt

당일 발표 세부 항목 원문: data/releases/new-home-sales.txt

당일 발표 세부 항목 원문: data/releases/durable-goods.txt

전일 자체 전망 변경 조건 (data/macro.json policy_path.falsifier, 변경 이력 data/history/macro.jsonl): 12월 10일에 정한 전망 변경 기준을 유지한다. 12월 근원 CPI 전월비가 0.3% 이상이면 6개월 전망을 25bp 인상으로, 0.4% 이상이면 50bp 인상으로 바꾼다.

연준 경제전망 당시 기록 (2026-12-09): research/us/evidence/356da76f4716021afecfb858e26bf563925f520bfeee2f7f3912dc2644badd85

이전 거래일 2026-12-22 검색 요약 (원문 아님, research/us/evidence/5eca362344b883b59996d8d6f41b7771b1aec49a96a15b22c6477034d768fa3d)
# Web search result summaries for US session 2026-12-22 (observed 2026-12-22 ~21:55-22:15 UTC)
Originals not opened: WebFetch to cnbc.com, conference-board.org, financefeeds.com, fedprimerate.com failed (host not resolvable in this session). Items below are search-result summaries with the cited URLs.

## Export-control package
- House passed the Export Controls Modernization Act of 2026 package 331-0 on Monday 2026-12-21 under suspension (101 not voting), a day after Senate unanimous consent in a weekend session; combines Overwatch, Remote Access Security, Chip Security, MATCH and BLADE acts; awaiting Trump signature; White House "studying"; China MOFCOM called it "egregious" and threatened retaliation; ASML warned of worse chip shortages. (cnbc.com/2026/12/21/house-ai-chip-export-control-nvidia.html; thehill.com/homenews/house/6295726; abcnews.com house-vote-senate-passed-chip-export-control-package; legis1.com; newswire.ca)
- MATCH Act: allies (Japan, Netherlands) must align equipment controls within 150 days or face US controls; limits ASML DUV sales/servicing in China. (tomshardware; eenewseurope; Fortune 2026-12-22 via data/news)
- 12/22 premarket: Nvidia -4.7%, AMD -4.8% premarket (stockanalysis.com/news/chip-stocks-fall-house-export-bill); Lam Research -6.8% premarket (unusualwhales 2026-12-22); Lam -7% (seekingalpha 4685932); PHLX semiconductor index about -5.6% by mid-morning (mlq.ai). Lam, Applied Materials, KLA led declines.
- Nasdaq about -1.1~-1.2%, S&P 500 about -0.4% (first loss in five days, ending 4-day win streak, longest since October), Dow nearly flat; Nvidia heaviest drag; Seoul and Tokyo fell on AI-related stocks (AP via toledoblade.com 2026-12-22, newser).
## Nvidia rating
- S&P Global Ratings cut Nvidia long-term rating AA -> AA- on 2026-12-22, outlook negative; cites potential export-control violations and ongoing federal/state investigations, deficiencies in executive oversight/internal controls; business and financial fundamentals remain strong; further downgrade possible. CreditWatch negative had been placed 2026-11-25 (90-day window). (cnbc.com/2026/12/22/nvidia-nvda-downgrade.html; investinglive.com; stockanalysis.com/news/nvidia-credit-rating-cut-sp-aa-minus; thenextweb 11/25)
## Optics / power
- Coherent about -12.9% close (intraday reports 12-14%), BofA (Vivek Arya) upgraded to Buy with $325 target the prior week; Lumentum about -8.1%, Applied Optoelectronics about -8%~-10%; coverage ties the moves to the export package and notes a second straight session of profit-taking after a strong December run (finance.yahoo.com bofa-vivek-arya-upgraded-coherent; kalkine.com; panews.io; benzinga Why Is Lumentum Stock Falling Tuesday; 247wallst 2026-12-22 AAOI).
- Marvell agreed in Nov 2026 to acquire Lumentum in an all-stock deal (~$115B) (finviz/trefis search summaries, Nov 16-17 2026). No dated 12/22 Marvell-specific item found.
- GE Vernova -2.6% midday after Huatai Financial downgrade add->sell, $498 target (marketbeat 2026-12-22). Tracker: Vertiv -5.9%, GEV -2.8%, Eaton -2.3%, Quanta -0.8% intraday, attributed to rotation out of AI-linked power names after export bill (kalkine.com GE Vernova falls 4%; single source).
## Memory
- Micron closed $800 on 12/21; record FQ1 revenue $63.61B; DRAM tighter in 2027-28; HBM 2027 sold out; TrendForce/Omdia see price declines in 2028 (benzinga 12/21; fourweekmba; yahoo/Omdia). Panews: optical modules, semis and memory fell broadly 12/22. SanDisk 12/22: no dated stock-specific item found.
## Rates / Fed
- 10Y about 5.01-5.02%, above 5% first since Dec 8-9; 30Y about 5.40%; 2Y about 4.85-4.86% (themortgagereports; aktiencheck; CNBC 12/22 via data/news).
- CME FedWatch: about 83-85% probability of a 25bp January hike (fxbrokertrust; CNBC 12/22 via data/news: 85%).
- $13B 20-year reopening 12/22 (TreasuryDirect via auctions.json).
- Nov PCE due Wed 12/23 08:30 ET with Q3 GDP (third estimate). Consensus: core PCE +0.2% m/m, 3.3% y/y (Trading Economics); Goldman 0.22%, Wells Fargo 0.23%, Barclays 0.26%/3.4%; headline ~0.0-0.1% m/m, 3.7% y/y; Q3 GDP forecast 4.3% (fxstreet Wells Fargo 2026-12-21; seekingalpha preview; investinglive preview; zerohedge week ahead). Dow Jones survey: PCE flat m/m, 3.7% y/y (CNBC 12/22 via data/news).
- Jobless claims for week ending 12/19: Thursday 2026-12-24 08:30 ET per financecalendar.com (single source); no consensus yet.
- Connecticut ReEmployCT: shut 12/13, expected restore Tue 12/22, payments 24-48h after relaunch; >66,000 accounts affected; at least 17 states targeted (portal.ct.gov recovery page; ctpublic 12/17; wfsb 12/17). Restoration on 12/22 not confirmed in results.
## Oil
- Brent about +2.9% to ~$93.26 (three-week high), fifth straight gain; Houthi strikes on Saudi energy sites and Iranian attacks on tankers near Hormuz (aa.com.tr; investinglive; oilprice.com; iux24 2026-12-22). 2027 oversupply concern as counterweight. (Canonical 16:00 ET cut differs: see market_data.)
## Conference Board December 2026 (released 2026-12-22 10:00 ET)
- 92.2 from 102.4 (-10.2); Present Situation 119.9 (-11.4); Expectations 73.8 (-9.2); jobs "plentiful" 26.3% (30.1%), "hard to get" 20.4% (17.9%); cutoff Dec 16 (survey Dec 1-16); preliminary; commentary by Fergus McCormick cites equity losses, Fed-signaled higher rates, persistent inflation, weaker employment growth perception; Dow Jones consensus 103.3 (CNBC via data/news). (prnewswire.com/news-releases/us-consumer-confidence-retreated-in-december-302973651.html; stockanalysis.com; qz.com; cbnc.com; ABC/AP via data/news). No November revision noted. PDF not opened.
## ADP NER Pulse (released 2026-12-22)
- Four weeks ending 2026-12-05: average +4,750/week private jobs (preliminary); prior window 2,750 (stocktitan) vs 1,250 (forexfactory) — conflicting; next release 2027-01-12. (stocktitan.net ADP; investing.com; marketintellabs; forexfactory)
## Consumer spending
- Visa: holiday retail sales Nov 1-Dec 20 +5% y/y (2.5% last year); real +1.7%; Mastercard +5.7% (PBS 12/22 via data/news).

{"data_cutoff":"2026-12-24T05:31:42.943889+00:00","direction":"undecidable","hash":"a6c2ad2b72bb0325a81e02e51fdaf11eb0247512bbb004492bdc451020cc4cb5","hypothesis_id":"us-2026-12-18-micron-margin-plateau-vs-positioning","id":"us-2026-12-23-review-micron-interim","input_hash":"54cc4f37800914b036ec5b92efe85f1324bb3afd96fcbe738ffc2eb8ab6944a6","market":"us","mechanism":"undecidable","performance":{"reason":"관찰 단계로 실제 거래와 손익 기록이 없다.","status":"unavailable"},"previous_hash":"3f72954a1c5606bf0b43279e86a72e326a8f5f021fe5507430e05bd5d68fedac","rationale":"12월 18일과 23일의 미국 종가로 계산한 중간 결과다. 마이크론 806.37→771.03달러(-4.383%), S&P 500 7,301.33→7,378.44(+1.056%)로 차이는 -5.439%p다. 시게이트(-1.216%)와 웨스턴디지털(-0.679%)의 동일가중 수익률은 -0.948%다. 마이크론이 두 비교군에 모두 뒤졌지만 지수 대비 격차는 아직 ±7.27%p 안에 있다. 24일 종가로 평가한다. 수출 규제 논의가 겹쳤고 회사의 원가와 마진 전망이 추가로 바뀌었는지 확인할 수 없어 현재 격차를 마진 정체에 귀속하지 않는다.","recorded_at":"2026-12-24T05:31:43.078834+00:00","report_date":"2026-12-23","sources":[{"id":"start_close","observed_at":"2026-12-24T05:31:42.943889+00:00","provenance":"data/market_data.json collect run 50395782899-1 report_date 2026-12-18, complete=true, commit bd56c0f4 (indices/stocks Yahoo daily close; yields naver 16:00 ET cut; FX/commodities close_1600_et)","published_at":"2026-12-18T22:01:53+00:00","sha256":"98a599a88c8734431430ab88d610bfa3e49252f45e751fcded3e50b0649d8fc3","snapshot":"evidence/98a599a88c8734431430ab88d610bfa3e49252f45e751fcded3e50b0649d8fc3"},{"id":"market_data","observed_at":"2026-12-24T05:31:42.943889+00:00","provenance":"미국 시장 자료 공개 수집판 062a1513944ce36b296e5b2091a434760a93cda5 data/market_data.json (공개 시각은 해당 파일의 커밋 시각)","published_at":"2026-12-23T22:08:06Z","sha256":"64224bc8afef5a9fbdbb28be1bb5737326f349bede657784ce060783f678131e","snapshot":"evidence/64224bc8afef5a9fbdbb28be1bb5737326f349bede657784ce060783f678131e"}],"status":"open","type":"review"}
{"data_cutoff":"2026-12-24T05:31:42.943889+00:00","direction":"undecidable","hash":"a5f2fd64da9f27123fc4076c41b4fdd292bd609dad9695dfc971518cc980a661","hypothesis_id":"us-2026-12-22-export-bill-optics-derisking","id":"us-2026-12-23-review-optics-interim","input_hash":"276c072ab0de49e05bb469aa549bfe118a89ed16a969fcc6bfd34bbfd868b6a1","market":"us","mechanism":"undecidable","performance":{"reason":"관찰 단계로 실제 거래와 손익 기록이 없다.","status":"unavailable"},"previous_hash":"a6c2ad2b72bb0325a81e02e51fdaf11eb0247512bbb004492bdc451020cc4cb5","rationale":"12월 22일 발행 당시 보존한 종가와 23일 종가로 비교한 첫날 결과다. 마벨 161.53→164.58달러, 코히런트 248.63→261.73달러, 루멘텀 632.87→643.99달러로 동일가중 +2.971%다. S&P 500 7,318.07→7,378.44(+0.825%) 대비 +2.146%p, 엔비디아 134.93→140.81달러(+4.358%) 대비 -1.386%p다. 23일 수집판의 미국 주식 등락률은 21일 종가 대비여서 시험에 쓰지 않았다. 31일 종가로 평가할 ±10.13%p 안에 있고 엔비디아보다 반등폭이 작아 일시적인 매도였는지 구분하기 어렵다. 세 회사의 법안 관련 매출 영향 공시나 지침 변경 여부도 확인할 수 없다.","recorded_at":"2026-12-24T05:31:43.188111+00:00","report_date":"2026-12-23","sources":[{"id":"start_close","observed_at":"2026-12-24T05:31:42.943889+00:00","provenance":"data/market_data.json collect run 51179063943-1 report_date 2026-12-22, complete=true, commit 21c30ef1 (indices/stocks Yahoo daily close; yields naver 16:00 ET cut; FX/commodities close_1600_et)","published_at":"2026-12-22T21:52:56+00:00","sha256":"b43522c71e8fb3511716b7e522047cd94d9048c98ce34a53429ad261473b5cd6","snapshot":"evidence/b43522c71e8fb3511716b7e522047cd94d9048c98ce34a53429ad261473b5cd6"},{"id":"market_data","observed_at":"2026-12-24T05:31:42.943889+00:00","provenance":"미국 시장 자료 공개 수집판 062a1513944ce36b296e5b2091a434760a93cda5 data/market_data.json (공개 시각은 해당 파일의 커밋 시각)","published_at":"2026-12-23T22:08:06Z","sha256":"64224bc8afef5a9fbdbb28be1bb5737326f349bede657784ce060783f678131e","snapshot":"evidence/64224bc8afef5a9fbdbb28be1bb5737326f349bede657784ce060783f678131e"}],"status":"open","type":"review"}
{"candidate_ids":[],"central_questions":["11월 실질 소비가 반등했지만 근원 PCE 물가의 월간 상승률은 낮아졌다. 1월 인상을 반영한 선물과 6개월 동결 전망의 차이가 줄었나?","수출 규제 논의 이후 광통신주가 엔비디아보다 더 반등했나? 마이크론의 상대 약세는 저장장치주와 얼마나 다른가?"],"data_cutoff":"2026-12-24T05:31:42.943889+00:00","hash":"066073965335c832faa014343760dc78adc895181fd441f3da877c07a7354537","id":"us-2026-12-23-cycle","input_hash":"5471e57baf5cf2bda0293bbfd12b592788d5ff01ef77235af5f6b5116cc50951","market":"us","no_candidate_reason":"물가와 수요 신호가 엇갈리고 발표 직전과 직후의 정책금리 기대를 분리할 자료가 없다. 광통신과 마이크론은 기존 평가 기간이 끝나지 않아 같은 움직임으로 새 전망을 만들지 않는다.","previous_hash":"a5f2fd64da9f27123fc4076c41b4fdd292bd609dad9695dfc971518cc980a661","recorded_at":"2026-12-24T05:31:43.295048+00:00","report_date":"2026-12-23","reviewed_ids":["us-2026-12-23-review-micron-interim","us-2026-12-23-review-optics-interim"],"sources":[{"id":"market_data","observed_at":"2026-12-24T05:31:42.943889+00:00","provenance":"미국 시장 자료 공개 수집판 062a1513944ce36b296e5b2091a434760a93cda5 data/market_data.json (공개 시각은 해당 파일의 커밋 시각)","published_at":"2026-12-23T22:08:06Z","sha256":"64224bc8afef5a9fbdbb28be1bb5737326f349bede657784ce060783f678131e","snapshot":"evidence/64224bc8afef5a9fbdbb28be1bb5737326f349bede657784ce060783f678131e"},{"id":"dec21","observed_at":"2026-12-24T05:31:42.943889+00:00","provenance":"미국 시장 자료 공개 수집판 84de0c32fc4ed91db4687f14a6772f27a851998e data/market_data.json (공개 시각은 해당 파일의 커밋 시각)","published_at":"2026-12-22T10:58:39Z","sha256":"9d58d9fdc327c9cb0a4ba7c2cadc72a90083cd5f84f5fb8f123c84607f6ef53d","snapshot":"evidence/9d58d9fdc327c9cb0a4ba7c2cadc72a90083cd5f84f5fb8f123c84607f6ef53d"},{"id":"macro_lens","observed_at":"2026-12-24T05:31:42.943889+00:00","provenance":"미국 시장 자료 공개 수집판 062a1513944ce36b296e5b2091a434760a93cda5 data/macro_lens.json (공개 시각은 해당 파일의 커밋 시각)","published_at":"2026-12-23T22:08:06Z","sha256":"c9b9b11b9149a2cdc5cccc39d15f4a6db191c72175f23ef6eb8119e73862c836","snapshot":"evidence/c9b9b11b9149a2cdc5cccc39d15f4a6db191c72175f23ef6eb8119e73862c836"},{"id":"indicators","observed_at":"2026-12-24T05:31:42.943889+00:00","provenance":"미국 시장 자료 공개 수집판 062a1513944ce36b296e5b2091a434760a93cda5 data/econ_indicators.json (공개 시각은 해당 파일의 커밋 시각)","published_at":"2026-12-23T22:08:06Z","sha256":"ec9d661189e956a22897f88ec65203a840c1cb6dac6d0a31e740d575677c5cd6","snapshot":"evidence/ec9d661189e956a22897f88ec65203a840c1cb6dac6d0a31e740d575677c5cd6"},{"id":"bea","observed_at":"2026-12-24T05:31:42.943889+00:00","provenance":"미국 시장 자료 공개 수집판 062a1513944ce36b296e5b2091a434760a93cda5 data/releases/pce.txt (공개 시각은 해당 파일의 커밋 시각)","published_at":"2026-12-23T22:08:06Z","sha256":"1745a906cea3441ebcd39407b0a94cb7809cda10b9f69e57fe0f0925367b94f3","snapshot":"evidence/1745a906cea3441ebcd39407b0a94cb7809cda10b9f69e57fe0f0925367b94f3"}],"type":"cycle","unresolved":[{"hypothesis_id":"us-2026-12-17-claims-cyber-distortion","reason":"12월 12일 주 수치가 최신이다. 19일 주 신규 청구 속보와 접속 제한 주별 내역, 12일 주 수정치를 24일 10시(미 동부시간)까지 확인한다."}]}

Codex proposed macro book (review target):
{
  "report_date": "2026-12-23",
  "horizon": "3-6개월",
  "regime": {
    "growth": 0,
    "inflation": 1,
    "since": "2026-11-10",
    "thesis": "성장 점수는 -0.104로 보합이다. 고용 개선과 생산·주택 부진이 엇갈린다. 가용 지표 기준 물가 점수는 +0.801로 재가속을 가리켜 비용압박 국면을 유지한다. 11월 근원 PCE의 월간 상승률이 둔화했지만 전년비는 높아졌다."
  },
  "policy_path": {
    "stance": "향후 6개월 동결을 기본 전망으로 유지하되 확신은 낮다.",
    "timing": "12월 9일 25bp 인상으로 4.00~4.25%. 2027년 1월 27일과 3월 17일을 포함해 6월까지 동결이 기본 전망이다. 12월 연준 전망 중간값 4.6%는 2027년 말 기준이며 인상 시점을 특정하지 않는다.",
    "prob_status": "unverified",
    "prob_note": "12월 23일 Fox Business와 CNBC가 인용한 CME FedWatch의 1월 27일 25bp 인상 확률은 85%로 22일 보도치와 같다. CME 원자료의 23일 마감 확률과 발표 직전·직후 변화는 확인하지 못했다.",
    "thesis": "11월 실질 소비 반등과 가용 지표 기준 근원 PCE 전년비 상승으로 6개월 동결 전망의 근거가 약해졌다. 월간 근원 물가는 둔화했고 주택 판매 감소와 실질임금 하락으로 상반기 수요가 둔화할 것으로 본다. 1월 회의 직후 내재금리는 4.355%, 6월물은 4.695%다. 연준의 2027년 성장률 전망과 달리 상반기에는 고용과 주택 부진이 가격 전가를 제약할 것으로 본다.",
    "falsifier": "12월 10일에 정한 전망 변경 기준을 유지한다. 12월 근원 CPI 전월비가 0.3% 이상이면 6개월 전망을 25bp 인상으로, 0.4% 이상이면 50bp 인상으로 바꾼다.",
    "outlook": {
      "horizon": "6개월",
      "direction": "동결",
      "change_bp": 0,
      "basis": "가용 지표 기준 11월 근원 PCE 3개월 연율 3.71%는 목표 2%를 웃돌고 실업률 4.0%는 연준 장기 전망 4.2%보다 낮으며 실질 정책금리 0.83%도 중립 추정치 1.40%에 못 미치지만, 신규 고용 둔화와 실질임금 감소, 주택 거래 위축이 소비와 서비스 가격 상승을 제약할 것으로 봐 6개월 동결을 예상한다.",
      "vs_market_bp": -57
    }
  },
  "transmission": {
    "equities": {
      "direction": 0,
      "since": "2026-08-17",
      "channel": "11월 실질 소비가 반등했지만 신규주택 판매와 항공기 제외 비국방 자본재 주문이 줄었다. 내구재와 설비업체의 매출 회복이 지연될 수 있다.",
      "confirm": "ISM 제조업 확장세 강화와 산업생산 반등 또는 10년물 4.5% 하회"
    },
    "bonds": {
      "direction": 1,
      "since": "2026-12-10",
      "channel": "동결 시 6월물에 반영된 57bp 인상 기대가 약해지며 중단기 국채 가격이 오를 여지가 있다. 30년물은 21~23일 사흘 연속 5.4%를 넘었다.",
      "confirm": "12월 근원 CPI가 전월비 0.3% 이상이면 재검토하고 30년물이 5.4%를 넘어 5거래일 머물면 장기채 전망을 낮춘다."
    },
    "fx": {
      "direction": 0,
      "since": "2026-11-10",
      "channel": "미국과 독일·일본의 2년물 금리차는 한 주 새 확대됐다. 연준의 인상 기대가 낮아지면 달러의 금리 우위가 줄 수 있다.",
      "confirm": "DXY 20일 -3% 이상 하락 또는 FedWatch 인하 확률 재등장 시 비우호, 1월 회의 50bp 인상 가능성이 선물에 나타나면 우호"
    },
    "energy": {
      "direction": 0,
      "since": "2026-08-17",
      "channel": "WTI 근월물 프리미엄은 한 주 전보다 커졌다. 이라크 수출 중단 보도 이후 선적 차질이 장기화하면 단기 공급이 부족해질 수 있다.",
      "confirm": "호르무즈 통항 차질 지속과 근월물 프리미엄 추가 확대 또는 운송 정상화"
    },
    "metals": {
      "direction": 0,
      "since": "2026-11-10",
      "channel": "실질금리가 오르면 금 보유의 기회비용이 커진다. 금 내재변동성은 낮아졌지만 수요의 방향을 보여주지는 않는다.",
      "confirm": "10Y 실질금리(TIPS) 추가 하락 또는 금 20일 수익률 +15% 상회"
    },
    "memory": {
      "direction": 1,
      "since": "2026-08-17",
      "channel": "내년 고대역폭 메모리 판매 계약은 매출을 뒷받침하지만 마이크론의 비용 증가가 이익률 상승을 제한한다. 저장장치주 대비 상대 약세가 이어졌다.",
      "confirm": "메모리 계약가격 상승세 둔화나 마이크론 매출총이익률 하락 시 재검토"
    },
    "ai_infra": {
      "direction": 0,
      "since": "2026-08-17",
      "channel": "30년물이 5.4%를 넘어 자금조달 부담이 커졌지만 광통신 주문 감소나 투자계획 축소는 확인되지 않았다. 광통신주의 반등폭은 엔비디아보다 작았다.",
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
      "2026-11-01",
      -1.64
    ],
    "New Home Sales": [
      "2026-11-01",
      562.0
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
      "2026-11-01",
      3.75
    ],
    "Core PCE YoY": [
      "2026-11-01",
      3.41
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
