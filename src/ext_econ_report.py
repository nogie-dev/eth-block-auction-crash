"""Korean numerical report for the archived G3 builder evidence."""
from src.ext_economics import BUILDERNET, METHODS, distribution, sensitivity
from src.ext_market import grouped
from src.ext_outflows import CODES, REFUND, SAFE
from src.ext_report import eth, pct, short
from src.g3_report import table
from src.g3_windows import select

TITLES = {"gross": "차감 없음", "adjusted": "R1 · 조정", "r1_r2": "R1 + R2",
          "r1_r2_r3": "R1 + R2 + R3", "safe_only": "R3만", "net": "R1–R5 전체"}
GALLERY = [
    ("01-timeline", "ETHUSDT 가격과 블록 가치"),
    ("02-searchers", "실행 주소별 청산 거래 입금 점유율"),
    ("03-flows", "실행 주소와 FR 사이의 입금 흐름"),
    ("04-matrix", "주요 실행 주소와 FR의 입금 행렬"),
    ("05-values", "FR별 블록 가치 분포"),
    ("06-auctions", "규칙 사례와 사후 선정 사례의 입찰"),
    ("07-payout", "FR별 제안자 지급 비율과 Safe 민감도"),
    ("08-concentration", "블록 내 입금 집중도와 블록 가치"),
    ("09-comparison", "사건과 비교일의 릴레이 관측 지표"),
    ("10-allocation", "대표 블록의 지급과 유출"),
    ("11-position", "청산 실행 거래의 블록 내 위치")]


def report(days, ratios, pairs):
    event = next(iter(days.values()))
    focus = select(event, "focus")
    c1 = [r for r in focus if r["block_class"] == "C1"]
    groups = sorted(grouped(c1, "fee_recipient").items(), key=lambda pair: -len(pair[1]))
    doc = ["# 블록 가치와 제안자 지급 · G3 확장\n"]
    put = doc.append
    put("**범위** · [기준점](../docs/g1-event-freeze.md) 2026-12-04 22:48:49 UTC 전후 10분과 60분, 직전 4주 같은 UTC 시각이다. "
        "슬롯 시작 시각을 쓰며 왼쪽 경계를 포함하고 오른쪽을 제외한다. 거래·이체·릴레이 기록은 관측값이다. "
        "분류·합계·비율·순위상관은 계산값이다. 자료는 [보관 Xatu 원본](../data/provenance.md)과 "
        "[블록 표](../data/derived/block-metrics.csv)다. [Dune 검증](searcher-dune-results.md)에서 집중 구간의 Dep·P·V와 지정 Safe 경로를 대조했다.\n")
    put("## 합산 지급 비율과 Safe 민감도\n")
    put("블록 가치 V는 수수료 수취 주소(FR)의 직접 ETH 입금과 우선순위 수수료의 합이다. "
        "Pay는 전달값과 온체인 지급액이 일치하는 C1만 인정한다. Ref는 FR 총유출에서 Pay를 한 번 뺀 값이다. "
        "합산 비율은 ΣPay ÷ Σ분모다. 중앙값은 각 블록 비율의 중앙값이다. 분모 0은 개별 비율을 비우고 음수와 100% 초과는 유지한다.\n")
    headline = [sensitivity(focus, m) for m in METHODS]
    h = headline[0]
    put(f"집중 구간 정규 블록 {len(focus)}개 중 C1 {len(c1)}개의 V는 {eth(h['v_wei'])} ETH, "
        f"Pay는 {eth(h['pay_wei'])} ETH, Ref는 {eth(h['ref_wei'])} ETH다. "
        "조정 기준은 같은 블록 지급자 주소로 돌아간 R1만 차감한다. 지정 Safe를 차감하는 행은 가정별 민감도다.\n")
    table(doc, ["분모에서 뺀 금액", "분모 합계 ETH", "합산 지급 비율", "중앙값", "음수 분모", "0 분모", "100% 초과"],
          [[TITLES[r["method"]], eth(r["denominator_wei"]), pct(r["ratio"]), pct(r["median_ratio"]),
            r["negative"], r["zero"], r["over_100"]] for r in headline])
    put("## 유출의 수취 주소 대조\n")
    put("성공한 FR 발신 거래의 최상위 금액을 출발점으로 삼았다. 자식 이체의 발신자가 바로 전 수취 주소이고 "
        "성공한 자식 금액의 합이 부모 금액과 같을 때만 경유 경로를 이어 갔다. 실패한 조상 아래 이체와 "
        "중복된 내부 호출 금액은 제외했다. 제안자 지급은 최종 도착분에서 한 번 제거했다. "
        "각 경로는 최종 주소 하나에 배정했다. 모든 정규 블록에서 R1–R5의 합과 Ref의 차이가 0 wei다.\n")
    meanings = ["같은 블록의 FR 입금 거래 송신자·실행 주소·실제 지급 주소 중 하나",
                "공개된 환급 지급 주소와 최종 수취 주소 일치", "지정 Safe 도착", "제안자 측 도착 중 Pay 제외분", "기타 수취 주소"]
    table(doc, ["분류", "도착 주소 기준", "집중 구간 C1 블록 수", "합계 ETH"],
          [[code.upper(), name, sum(r[code+"_wei"] > 0 for r in c1), eth(h[code+"_wei"])]
           for code, name in zip(CODES, meanings)])
    put(f"R2 대조 주소는 [문헌 검토 L8](literature-review.md)의 `{REFUND}`다. "
        f"R3은 `{SAFE}`다. 주소가 같아도 귀속 주체, 수취 목적, 특정 거래와의 정산 관계는 미확정이다. "
        "R5는 그 밖의 경로다. C3·C4의 Ref에는 Pay로 확인되지 않은 유출도 남아 있다. "
        "다른 블록의 정산과 장외 지급은 분리할 수 없으므로 V − Pay − Ref는 순이익으로 해석할 수 없다.\n")
    put("## 수취 주소별 C1 비교\n")
    put("FR 단위로 묶었다. 운영자 수는 판정하지 않았다. C4의 역할은 미확정이다. 표본 크기 차이가 있어 주소 간 검정은 하지 않았다.\n")
    table(doc, ["FR", "C1", "V 합계 ETH", "Pay ETH", "R1 ETH", "R3 ETH", "총수취", "조정", "R1+R2+R3 차감", "Ref 차감"],
          [[short(fr), len(group), eth(s["v_wei"]), eth(s["pay_wei"]), eth(s["r1_wei"]), eth(s["r3_wei"]),
            *(pct(sensitivity(group, name)["ratio"]) for name in ("gross", "adjusted", "r1_r2_r3", "net"))]
           for fr, group in groups for s in [sensitivity(group, "gross")]])
    net = sensitivity(dict(groups)[BUILDERNET], "gross")
    put(f"BuilderNet의 공개 코인베이스 주소 `{BUILDERNET}`에서 R1은 {eth(net['r1_wei'])} ETH, "
        f"R2는 {eth(net['r2_wei'])} ETH다. [기존 조사](literature-review.md)에는 주문 제공자에게 사후 지급하는 경로와 "
        "같은 블록의 지정 주소로 지급하는 시범 방식이 구분돼 있다. R2는 공개된 **발신** 주소를 여기서는 **수취** 주소와 대조한 값이다. "
        "다른 수취 주소, 사후 환급, 시범 기능의 사건 당시 운영 여부는 이 대조로 확인할 수 없다.\n")
    put("## 고가치 블록과 구간 비교\n")
    put("집중 구간의 정규 블록을 V 내림차순으로 정렬했다. 상위 5개 표는 사후 기술 통계다. "
        "사후 선정 경매와 규칙 사례는 [밀리초 복원](auction-microstructure.md)에 구분해 기록했다.\n")
    table(doc, ["블록", "FR", "V ETH", "Pay ETH", "R1 ETH", "R3 ETH", "총수취", "조정"],
          [[r["block_number"], short(r["fee_recipient"]), eth(r["v_wei"]), eth(r["pay_wei"]) if r["pay_wei"] else "—",
            eth(r["r1_wei"]), eth(r["r3_wei"]), pct(r["gross_ratio"]), pct(r["adjusted_ratio"])]
           for r in sorted(focus, key=lambda r: (-r["v_wei"], r["block_number"]))[:5]])
    put("가치 합계와 중앙값은 정규 블록 전체, 지급 비율은 C1 기준이다. 주별 값은 각각 독립적으로 계산했다.\n")
    table(doc, ["UTC", "구간", "블록", "V 합계 ETH", "V 중앙값 ETH", "C1", "총수취", "조정"],
          [[day, label, len(group), eth(dist["v_sum_wei"]), eth(dist["v_median_wei"]), dist["c1"],
            pct(sensitivity(group, "gross")["ratio"]), pct(sensitivity(group, "adjusted")["ratio"])]
           for day, rows in days.items() for period, label in (("focus", "±10분"), ("full", "±60분"))
           for group in [select(rows, period)] for dist in [distribution(group)]])
    put("## 경쟁 지표와 지급 비율\n")
    put("BloXroute Regulated에서 같은 정규 부모가 관측된 집중 구간이다. [사전 정의](g3-extension-methodology.md)에 따라 "
        "슬롯 시작 시각과 채택 입찰 기록 시각을 분리했다. 격차는 공개키별 최고가 상위 두 값의 차이를 1위 값으로 나눈 값이다. "
        "관측 수는 지표가 있는 모든 블록이고, 계산 쌍은 지급 비율도 있는 C1이다. 동률은 평균 순위를 부여했다. "
        "이 릴레이의 관측 상관으로 인과관계나 전체 경매의 경쟁 수준을 판정할 수 없다.\n")
    table(doc, ["시점", "X", "Y", "관측", "C1 쌍", "Spearman ρ"],
          [["슬롯 시작" if r["when"]=="start" else "채택 기록", "공개키 수" if r["x"].endswith("pk") else "격차",
            "총수취" if r["y"]=="gross_ratio" else "조정", r["observed"], r["c1_pairs"], f"{r['spearman']:.6f}"]
           for r in pairs])
    put("## 자료와 재현\n")
    put("[블록별 경제 지표](../data/derived/builder-economics.csv) · [유출 경로](../data/derived/builder-outflows.csv) · "
        "[지급 민감도](../data/derived/payout-sensitivity.csv) · [가치 분포](../data/derived/value-distribution.csv) · "
        "[상관 표](../data/derived/builder-correlations.csv)\n")
    put("CSV는 wei와 소수 비율을 쓴다. 집중 구간은 ±1분·±5분 이동창도 포함한다. 가치 분포의 90·95백분위수는 "
        "오름차순에서 표본 수 × 비율을 올림한 순번이다. 직접 입금 거래 전체(U2)의 블록별 HHI는 "
        "입금액 기준 주소별 백분율 점유율의 제곱합이다. 거래가 없으면 비워 뒀다. "
        "R1 계산은 송신자, 최상위 목적지(생성 거래는 생성 주소), 실제 이체 주소를 각각 대조한다.\n")
    put("보관 원본은 앞의 두 명령에만 필요하다. 이후 명령은 저장소의 계산 표, 고정 PyArrow와 macOS Swift를 사용한다.\n")
    put("```sh\nmake ext-outflows\nmake ext-outflows-verify\nmake ext-economics\nmake ext-economics-verify\nmake ext-figures\nmake ext-figures-verify\nmake check\n```\n")
    put("## 확장 그림 목록\n")
    for name, label in GALLERY:
        put(f"- [{label}](figures/ext-{name}.png)")
    put("- [블록별 입찰 그림과 재현 명령](auction-microstructure.md)\n")
    return "\n".join(doc)
