"""Korean Dune checks report. No account data or credentials."""
from fractions import Fraction as F
from statistics import median

from src.ext_charts import cases
from src.ext_dune_sql import START, END
from src.ext_evidence import ENTRY, SAFE
from src.ext_market import grouped
from src.ext_outflows import REFUND
from src.ext_report import eth, pct, short
from src.g3_report import table


def total(rows, key):
    return sum(int(t[key]) for t in rows)


def report(tables,focus,h1,labels):
    a = tables["coverage"]
    old=[r for r in a if r["date_utc"]=="2025-10-10"]
    added=[r for r in a if r["query"]=="A"]
    now=[r for r in a if r["date_utc"]=="2026-12-04"]
    c1=[r for r in now if r["block_class"]=="C1"]
    prior=tables["prior"]
    tx=tables["entry"]
    paths=tables["safe"]
    frs=tables["fr"]
    pairs=tables["pairs"]
    cdf=tables["percentiles"]
    jobs=tables["executions"]
    doc=["# Dune과 보관 원본의 교차 검증\n"]
    put=doc.append
    put("**판정** · 지정 Safe 수취액은 표본과 C1 조건에 따라 달라진다. 주요 실행 주소의 청산 거래와 "
        "집중 구간의 블록 가치는 Dune에서 재현됐다. 사업자 귀속과 주문 경로는 미확정이다. "
        "아래 금액·분포는 관측한 공개 거래와 트레이스에서 계산했다. 입찰 시각과 C1 판정은 기존 Xatu 기록을 썼다.\n")
    put("사건 집중 구간은 2026-12-04 22:48:49 UTC 전후 10분, 선행 표본은 2025-10-10의 정규 블록 "
        f"{old[0]['block_number']}–{old[-1]['block_number']}이다. FR은 블록 수수료 수취 주소다. "
        "C1은 릴레이 전달값과 온체인 지급액이 wei 단위로 일치한 블록이다.\n")
    put("[조회 범위와 SQL](searcher-dune-plan.md) · [응답별 원장](../data/provenance.md#g3-확장-dune-api) · "
        "[판정 기준](../docs/decisions.md) · [사건 시각](../docs/g1-event-freeze.md)\n")
    put("## A · B　지정 Safe의 수취 범위\n")
    put(f"주소 `{SAFE}`를 최종 수취자로 대조했다. A는 기존 실행 자료가 비어 있던 "
        f"{min(t['block_number'] for t in added)}–{max(t['block_number'] for t in added)}의 정규 해시와 "
        "전체 거래 가스 합계, 거래 수와 루트 호출 수, 자식 호출 수와 전체 트레이스 수를 대조했다. "
        "A에서는 성공 거래의 루트와 수취 후보의 호출 트리를, B에서는 수취 후보의 호출 트리와 블록별 커버리지를 조회했다. "
        "상위 호출이 실패한 경로와 제안자 지급을 제외하고 FR 발신 거래에서 최종 도착한 금액만 한 번 더했다.\n")
    table(doc,["구간","블록","수취 거래","도착 경로","수취 ETH"],
          [[name,len(g),total(g,"safe_tx"),total(g,"safe_paths"),eth(total(g,"received_wei"))]
           for name,g in [("선행 표본 중 A 보완",added),("선행 표본 중 B 대조",[r for r in old if r["query"]=="B"]),
                           ("선행 표본 전체",old),("사건 집중 전체",now),("사건 집중 C1",c1)]])
    ref=sum(focus[t["block_number"]]["ref_wei"] for t in c1)
    put(f"B에서 블록·거래 해시, 인덱스, 경유 주소, 최종 수취 경로와 금액을 대조한 {len(paths)}개 경로는 모두 일치했다. "
        f"일반 이체는 {sum(t['trace_kind']=='call' for t in paths)}개, SELFDESTRUCT는 "
        f"{sum(t['trace_kind']=='suicide' for t in paths)}개다. 사건 C1에서만 계산한 수취액 ÷ Ref는 "
        f"{pct(F(total(c1,'received_wei'),ref))}다. Ref 합계는 {eth(ref)} ETH다. "
        "예비 수치 P4·P5에 대응하는 표본 계산이다. 원래 집계 기간과 Safe의 역할은 미확정이다.\n")
    put("[블록별 커버리지](../data/derived/dune-coverage.csv) · [거래별 경로](../data/derived/dune-safe.csv)\n")
    put("## C · D　주요 실행 주소와 라벨\n")
    put(f"최상위 목적지 `{ENTRY}`의 성공 거래에 대해 직접 입금부터 거래별로 합산했다. "
        "로그의 주소와 topic0 쌍을 [동결 목록](../data/liquidation-allowlist.json)으로 다시 판정했다. "
        "한 거래에서 같은 이벤트가 반복돼도 입금은 한 번만 반영했다. 보관 목록과 블록·거래 해시, 인덱스, "
        "송신자, 지급 주소 집합, FR, 청산 정의, 입금액을 대조했다.\n")
    table(doc,["정의","거래","블록","송신자","상대 FR","직접 입금 ETH","차이 wei"],
          [[label,len(g),len({r["block_number"] for r in g}),len({r["sender"] for r in g}),
            len({r["fee_recipient"] for r in g}),eth(total(g,"deposit_wei")),total(g,"delta_wei")]
           for label,g in [("넓은 L1",tx),("좁은 L1",[r for r in tx if r["narrow_l1"]])]])
    parties=tables["addresses"]
    main,=[r for r in parties if r["address"]==ENTRY]
    put(f"D는 거래 관련 주소 {len(parties)}개의 배포 이력과 Dune의 라벨·소유자 테이블을 조회했다. "
        f"주요 주소의 생성 블록은 {main['creation_block']}, 배포 주소는 `{main['deployer']}`다. "
        f"최신 갱신 시각이 {main['max_update']}인 라벨은 사건 시점의 운영자 판정에 쓰지 않았다. "
        "모델 생성일도 소유 관계의 유효 시작일을 뜻하지 않는다. Dune 한 출처의 라벨은 최대 C등급으로 두고 사업자 병합은 하지 않았다.\n")
    relevant={SAFE}|{t["fee_recipient"] for t in tx}
    table(doc,["주소","Dune 라벨","모델","갱신 시각 UTC","사건 시점 운영자"],
          [[short(t["address"]),t["name"],t["model_name"],t["updated_at"].split(".")[0],"미확정"]
           for t in labels if t["address"] in relevant and t["model_name"] in ("ens","safe_ethereum")])
    put("[거래 대조](../data/derived/dune-entry.csv) · [주소별 근거](../data/derived/dune-addresses.csv) · "
        "[라벨 출처와 갱신 시각](../data/derived/dune/D.csv)\n")
    put("## E · F　선행 표본과 사건 블록 가치\n")
    put(f"선행 표본 {len(prior)}개 중 {sum(t['source']=='Dune E' for t in prior)}개는 Dune 로그와 트레이스, "
        f"{sum(t['source']=='G3 receipts' for t in prior)}개는 [기존 회귀 검증](g3-block-metrics.md#2025-10-10-회귀-검증)의 "
        "dRPC 영수증과 Xatu 실행 자료로 재계산했다. Aave V3 Core·Comet USDC/USDT의 청산, 담보 매입 이벤트 수, "
        "청산 거래 수와 LINK 표지는 선행 표와 블록별로 일치했다. "
        f"좁은 L1 총 {total(prior,'liquidation_tx')}건의 직접 입금은 {eth(total(prior,'l1_dep_wei'))} ETH다. "
        "선행 표에는 거래별 입금 열이 없어 이 합계는 신규 계산값이다.\n")
    vals=tables["values"]
    put("F에서는 전체 거래의 가스 사용량과 실효 가스 가격으로 P를 계산했다. 직접 입금은 성공한 ETH 이동을 "
        "루트 호출부터 세고 실패한 상위 호출과 자기 이체를 제외했다. 블록별 FR, 해시, 가스 사용량, 기본 수수료와 거래 수도 대조했다.\n")
    table(doc,["사건 집중 구간","블록","Dune 합계 ETH","블록별 최대 절대 차이 wei"],
          [[label,len(vals),eth(total(vals,k)),max(abs(r["delta_"+k]) for r in vals)]
           for label,k in [("직접 입금 Dep","dep_wei"),("우선순위 수수료 P","p_wei"),("블록 가치 V","v_wei")]])
    put("[선행 사건 대조](../data/derived/dune-prior.csv) · [사건 블록별 차이](../data/derived/dune-values.csv)\n")
    put("## G　집중 구간 직전의 기준선\n")
    n=total(frs,"blocks")
    put(f"집중 구간과 겹치지 않도록 {START} UTC 이상 {END} UTC 미만을 사용했다. "
        f"정규 블록 {n:,}개를 시간순으로 나누어 한 번씩 집계했다. 기존 주차별 비교 구간의 행은 더하지 않았다. "
        f"가스 검사에 표시된 {total(frs,'bad_blocks')}개는 [별도 조회](../data/derived/dune/Gcheck.csv)에서 "
        "거래 수와 헤더 가스 사용량이 모두 0이었다. 이 빈 블록은 가치 0으로 분포에 포함했다.\n")
    put(f"기준선의 수수료 수취 주소는 {len(frs):,}개다. 양의 직접 입금 {total(frs,'deposit_tx'):,}건, "
        f"{eth(total(frs,'dep_wei'))} ETH를 {len(pairs):,}개 주소 조합에 배정했다. "
        "동결 프로토콜 직접 호출은 송신자, 생성 거래는 생성 주소, 나머지는 최상위 목적지를 사용했다. "
        "공용 인프라 여부를 별도로 확인할 수 없는 주소는 분리하지 않았다. "
        "G의 보조 열은 양의 입금 거래에서만 우선순위 수수료를 더했다. V는 전체 거래의 수수료를 쓴다.\n")
    put("**주요 실행 주소의 상대 FR** · 기준선은 모든 양의 입금 거래이고 사건 열은 넓은 L1이다. "
        "선정 조건과 표본 노출 기간이 달라 두 열의 차이를 주문 경로의 변화로 해석하지 않는다.\n")
    selected=grouped([r for r in pairs if r["unit_address"]==ENTRY and r["unit_type"]=="contract"],"fee_recipient")
    by_fr=grouped(tx,"fee_recipient")
    shares={r["fee_recipient"]:r["block_share"] for r in frs}
    table(doc,["FR","기준선 블록 점유율","기준선 거래","기준선 입금 ETH","사건 거래","사건 입금 ETH"],
          [[short(fr),pct(shares.get(fr)),total(selected[fr],"deposit_tx"),eth(total(selected[fr],"dep_wei")),
            len(by_fr[fr]),eth(total(by_fr[fr],"deposit_wei"))] for fr in sorted(set(selected)|set(by_fr))])
    ranks=[r["percentile"] for r in cdf]
    put(f"동일 값까지 포함한 경험 백분위는 기준선에서 V가 해당 사건 블록 이하인 비중이다. 사건 블록의 "
        f"중앙 백분위는 {pct(median(ranks)/100)}이고, 기준선 99백분위 이상은 {sum(x>=99 for x in ranks)}개다. "
        "기준선에는 변동이 큰 날도 포함돼 있다. 이 자료로 전속·독점·계약은 판정하지 않았다.\n")
    targets={int(t["block_number"]) for t in cases() if t["posthoc"]=="1"}
    table(doc,["사후 선정 블록","사건 V (ETH)","이보다 V가 큰 기준선 블록","경험 백분위"],
          [[t["block_number"],eth(t["v_wei"]),n-t["baseline_le"],pct(t["percentile"]/100)]
           for t in cdf if t["block_number"] in targets])
    put("[주소별 점유율](../data/derived/dune-fr.csv) · [직접 입금 행렬](../data/derived/dune-pairs.csv) · "
        "[사건 블록별 백분위](../data/derived/dune-percentiles.csv)\n")
    put("## H　활동 이력과 기간별 입출금\n")
    before=[r for r in h1 if r["period"]=="prior"]
    put(f"배포 이후 집중 구간 전에 주요 주소가 최상위 목적지인 거래는 {total(before,'transactions')}건이었다. "
        f"그중 성공은 {total(before,'successful')}건이며 첫 관측 시각은 {min(r['first_time'] for r in before)}다. "
        "배포 이전 기준선까지 포함한 블록 점유율과 이 주소의 실제 활동 기간은 다르다.\n")
    put(f"공개 환급 주소는 [문헌 검토 L8](literature-review.md)의 `{REFUND}`다. "
        "각 주소의 실제 ETH 입출금만 집계했다. 두 주소 사이의 직접 이체도 별도로 확인했다. "
        "아래 선행 사건일은 UTC 하루 전체이며 위의 블록 표본보다 넓다. 연간 합계는 산출하지 않았다.\n")
    periods={"prior_day":"선행 사건일","baseline":"사건 전 기준선","focus":"사건 집중"}
    table(doc,["기간","주소","블록","유입 ETH","유출 ETH","상대 주소로 보낸 ETH"],
          [[periods[t["period"]],"Safe" if t["account"]==SAFE else "공개 환급",f"{t['blocks']:,}",
            *(eth(t[k]) for k in ("incoming_wei","outgoing_wei","between_targets_wei"))]
           for p in periods for t in tables["flows"] if t["period"]==p])
    put("주소 사이의 직접 전송만으로 간접 경로, 토큰이나 장외 정산을 판정할 수 없다.\n")
    put("[주요 주소 일별 활동](../data/derived/dune/H1.csv) · [기간별 흐름](../data/derived/dune-flows.csv)\n")
    put("## 실행 기록과 재현\n")
    put(f"SQL 완료 {sum(t['state']=='completed' for t in jobs)}건, 실패 {sum(t['state']=='failed' for t in jobs)}건이다. "
        f"완료된 CSV의 합계 {sum(t['rows'] or 0 for t in jobs):,}행에는 서로 다른 단위의 집계와 대조용 행이 포함된다. "
        f"완료·실패 최종 상태에서 확인한 실행 비용은 합계 {sum(t['credits'] for t in jobs):.9f} 크레딧이다. "
        "이 값은 내보내기 비용을 포함하지 않는다. 초기 small 요청은 구독 등급 문제로 실행 ID가 나오지 않았다. "
        "medium을 사용했고 G의 문법 오류는 수정해 같은 기간을 다시 조회했다. 실패 결과는 집계에서 제외했다.\n")
    put("[실행 ID·시각·원본 해시](../data/derived/dune-executions.csv) · [SQL 전문](../src/dune/) · "
        "[응답 원본](../data/derived/dune/) · [Dune 비용 안내](https://dune.com/docs/api-reference/overview/billing)\n")
    put("저장소의 표와 원장만으로 아래 명령을 실행한다. API에 다시 접속하지 않는다. "
        "보관 실행 원본이 있으면 `make ext-dune-regression-verify`로 기존 회귀 거래를 별도 검증할 수 있다.\n")
    put("```sh\nmake ext-dune\nmake ext-dune-verify\nmake check\n```")
    return "\n".join(doc)+"\n"
