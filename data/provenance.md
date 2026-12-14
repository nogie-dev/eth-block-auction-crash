# Data provenance

다운로드한 모든 파일은 여기에 한 줄씩 기록한다. 대용량 원자료는 git에 넣지 않고 해시로 식별한다.

| 파일 | 출처 (URL/API·쿼리) | 수집 시각 (UTC) | 행 수 | sha256 | 비고 |
|---|---|---|---|---|---|
| prior-2025-1010/* | Mac `~/Documents/ChatGPT/학회 리서치/1010-블록경매/`에서 이관 | 2026-12-14 | - | - | seo 선행 작업 원자료, 읽기 전용 |

## G0 이후 기록 규칙

공개 데이터의 응답 본문마다 아래 표에 추가한다. 이전 기록은 덮어쓰지 않는다.
파일명 또는 메모리 검사명, HTTP 메서드와 전체 URL(쿼리 포함), POST인 경우 공개 요청 본문,
UTC 수집 시각, 행 수, 원본 바이트의 SHA-256, 상태 코드와 크기를 기록한다.
인증 정보와 세션 헤더는 기록하지 않는다. G0 실측은 메모리에서 검증했고 원본은 저장하지 않았다.
향후 원본 보관 위치는 Git에서 제외한 `data/raw/`다.

ZIP은 압축된 바이트의 해시와 내부 CSV의 데이터 행 수를 기록한다. 체크섬은 별도 응답이다.
영수증은 객체 수, 내부 호출은 페이지별 `items` 수로 세며 다음 페이지 유무를 남긴다.
파싱 실패 시 행 수를 `?`로 표시하고 분석 입력에서 제외한다. 재수집도 별도 행으로 남긴다.
HEAD, 본문을 읽기 전 차단된 요청, 문헌 열람 및 합성 테스트는 다운로드 목록에서 제외한다.
G0의 실패 내역과 문헌 출처는 [소스 보고서](../reports/g0-astra-data-sources.md)에 기록한다.

## G0 일별 HEAD 실측

[선정 기준 초안](../docs/g1-event-freeze.md)의 UTC 날짜별로 아래 URL을 조회했다.
표의 모든 셀은 HTTP 200이다. 각 셀은 `2026-12-14`에 응답을 확인한 `시:분:초 UTC / Content-Length (B)`다.
HEAD는 본문을 받지 않아 행 수와 SHA-256이 적용되지 않는다. 파일 크기는 전송한 데이터량과 구분한다.

- Binance는 `HEAD https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-{YYYY-MM-DD}.zip`을 urllib으로 조회했다.
- Xatu는 `HEAD https://data.ethpandaops.io/xatu/mainnet/databases/default/{table}/{YYYY}/{M}/{D}.parquet`를 curl로 조회했다. 월·일 앞에 0을 붙이지 않는다. 아래 표의 정규 블록, 전달, 입찰은 각각 `canonical_beacon_block`, `mev_relay_proposer_payload_delivered`, `mev_relay_bid_trace`다.

<details>
<summary>파일 날짜별 응답 시각과 크기</summary>

| 파일 날짜 (UTC) | Binance | 정규 블록 | 전달 | 입찰 |
|---|---:|---:|---:|---:|
| 2026-09-15 | 15:17:46 / 2206944 | 15:58:32 / 1920237 | 16:00:00 / 1505991 | 16:01:28 / 2003847162 |
| 2026-09-16 | 15:17:46 / 2107216 | 15:58:33 / 1922500 | 16:00:01 / 1510973 | 16:01:29 / 2110856067 |
| 2026-09-17 | 15:17:47 / 1943106 | 15:58:34 / 1921527 | 16:00:02 / 1518023 | 16:01:30 / 1810751031 |
| 2026-09-18 | 15:17:47 / 2294791 | 15:58:35 / 1925273 | 16:00:03 / 1516984 | 16:01:31 / 1477645826 |
| 2026-09-19 | 15:17:48 / 1928084 | 15:58:36 / 1916356 | 16:00:04 / 1506514 | 16:01:32 / 1406438475 |
| 2026-09-20 | 15:17:48 / 1995891 | 15:58:37 / 1919451 | 16:00:04 / 1509266 | 16:01:33 / 1375368261 |
| 2026-09-21 | 15:17:49 / 2543850 | 15:58:38 / 1915487 | 16:00:05 / 1491826 | 16:01:34 / 1546993424 |
| 2026-09-22 | 15:17:49 / 2305339 | 15:58:39 / 1915620 | 16:00:06 / 1471177 | 16:01:35 / 1570560568 |
| 2026-09-23 | 15:17:50 / 2194078 | 15:58:40 / 1915027 | 16:00:07 / 1449614 | 16:01:36 / 1517262010 |
| 2026-09-24 | 15:17:50 / 2100816 | 15:58:41 / 1912812 | 16:00:08 / 1463141 | 16:01:38 / 1522179652 |
| 2026-09-25 | 15:17:51 / 1965738 | 15:58:42 / 1916333 | 16:00:09 / 1473149 | 16:01:39 / 1630769624 |
| 2026-09-26 | 15:17:51 / 1552913 | 15:58:43 / 1915710 | 16:00:10 / 1470225 | 16:01:41 / 1443179665 |
| 2026-09-27 | 15:17:52 / 1682819 | 15:58:44 / 1913114 | 16:00:11 / 1466038 | 16:01:41 / 1406540527 |
| 2026-09-28 | 15:17:52 / 2116242 | 15:58:45 / 1922053 | 16:00:12 / 1501477 | 16:01:42 / 1652136573 |
| 2026-09-29 | 15:17:53 / 2048451 | 15:58:46 / 1923287 | 16:00:13 / 1510970 | 16:01:44 / 1557094612 |
| 2026-09-30 | 15:17:53 / 2028863 | 15:58:47 / 1921084 | 16:00:14 / 1514619 | 16:01:44 / 1644632557 |
| 2026-10-01 | 15:17:54 / 1939134 | 15:58:48 / 1924030 | 16:00:15 / 1526995 | 16:01:45 / 1653806952 |
| 2026-10-02 | 15:17:54 / 2107739 | 15:58:48 / 1921141 | 16:00:16 / 1504725 | 16:01:46 / 1711086413 |
| 2026-10-03 | 15:17:55 / 1441181 | 15:58:50 / 1919807 | 16:00:17 / 1520657 | 16:01:47 / 1386828476 |
| 2026-10-04 | 15:17:55 / 1511339 | 15:58:51 / 1919695 | 16:00:18 / 1510675 | 16:01:48 / 1367794189 |
| 2026-10-05 | 15:17:56 / 1861596 | 15:58:51 / 1922011 | 16:00:19 / 1523581 | 16:01:49 / 1583540776 |
| 2026-10-06 | 15:17:57 / 1861888 | 15:58:52 / 1922116 | 16:00:20 / 1514094 | 16:01:50 / 1475707510 |
| 2026-10-07 | 15:17:57 / 2236398 | 15:58:53 / 1921902 | 16:00:21 / 1513064 | 16:01:51 / 1475045797 |
| 2026-10-08 | 15:17:58 / 2213317 | 15:58:54 / 1920892 | 16:00:22 / 1546499 | 16:01:52 / 1351941289 |
| 2026-10-09 | 15:17:59 / 1840635 | 15:58:55 / 1922694 | 16:00:23 / 1554001 | 16:01:53 / 1082071943 |
| 2026-10-10 | 15:17:59 / 1677971 | 15:58:56 / 1921315 | 16:00:23 / 1543644 | 16:01:54 / 957235747 |
| 2026-10-11 | 15:18:00 / 1902282 | 15:58:57 / 1917644 | 16:00:24 / 1534803 | 16:01:55 / 963653175 |
| 2026-10-12 | 15:18:00 / 1916889 | 15:58:58 / 1924282 | 16:00:25 / 1534032 | 16:01:56 / 1072457469 |
| 2026-10-13 | 15:18:01 / 1987341 | 15:58:59 / 1922202 | 16:00:26 / 1539410 | 16:01:56 / 1107155024 |
| 2026-10-14 | 15:18:01 / 2140666 | 15:59:00 / 1922585 | 16:00:27 / 1517184 | 16:01:57 / 1052539124 |
| 2026-10-15 | 15:18:02 / 2322109 | 15:59:01 / 1922654 | 16:00:28 / 1529665 | 16:01:58 / 1138985570 |
| 2026-10-16 | 15:18:02 / 2042527 | 15:59:02 / 1922622 | 16:00:29 / 1537179 | 16:01:59 / 1050338658 |
| 2026-10-17 | 15:18:03 / 1576349 | 15:59:03 / 1917919 | 16:00:30 / 1531988 | 16:02:00 / 873008235 |
| 2026-10-18 | 15:18:04 / 1707750 | 15:59:04 / 1919432 | 16:00:31 / 1533368 | 16:02:01 / 948903241 |
| 2026-10-19 | 15:18:04 / 1803454 | 15:59:05 / 1921170 | 16:00:32 / 1539209 | 16:02:02 / 1227798685 |
| 2026-10-20 | 15:18:05 / 1901317 | 15:59:06 / 1923767 | 16:00:33 / 1542026 | 16:02:03 / 1284637181 |
| 2026-10-21 | 15:18:05 / 2017405 | 15:59:07 / 1925260 | 16:00:34 / 1546399 | 16:02:04 / 1368603581 |
| 2026-10-22 | 15:18:06 / 2020152 | 15:59:08 / 1924866 | 16:00:35 / 1499755 | 16:02:05 / 1331426567 |
| 2026-10-23 | 15:18:06 / 1937417 | 15:59:08 / 1923220 | 16:00:36 / 1502720 | 16:02:06 / 1398443397 |
| 2026-10-24 | 15:18:07 / 1756677 | 15:59:09 / 1924859 | 16:00:37 / 1542373 | 16:02:07 / 1328735780 |
| 2026-10-25 | 15:18:08 / 1624383 | 15:59:10 / 1919647 | 16:00:38 / 1523110 | 16:02:08 / 1300357075 |
| 2026-10-26 | 15:18:08 / 2009866 | 15:59:12 / 1924528 | 16:00:39 / 1532294 | 16:02:09 / 1562481505 |
| 2026-10-27 | 15:18:09 / 1851181 | 15:59:13 / 1925633 | 16:00:40 / 1545802 | 16:02:10 / 1446520798 |
| 2026-10-28 | 15:18:09 / 1845943 | 15:59:13 / 1927451 | 16:00:41 / 1535413 | 16:02:11 / 1424249136 |
| 2026-10-29 | 15:18:10 / 2178027 | 15:59:14 / 1922598 | 16:00:42 / 1557538 | 16:02:12 / 1586640059 |
| 2026-10-30 | 15:18:10 / 2292322 | 15:59:15 / 1923066 | 16:00:43 / 1553094 | 16:02:12 / 1613142736 |
| 2026-10-31 | 15:18:11 / 1413463 | 15:59:16 / 1918277 | 16:00:44 / 1549610 | 16:02:13 / 1412561860 |
| 2026-11-01 | 15:18:11 / 1518924 | 15:59:17 / 1916967 | 16:00:45 / 1549096 | 16:02:14 / 1346362128 |
| 2026-11-02 | 15:18:12 / 1914443 | 15:59:19 / 1923778 | 16:00:46 / 1574347 | 16:02:15 / 1459739892 |
| 2026-11-03 | 15:18:12 / 1737784 | 15:59:20 / 1924070 | 16:00:47 / 1581317 | 16:02:16 / 1550172311 |
| 2026-11-04 | 15:18:13 / 2148886 | 15:59:21 / 1924890 | 16:00:48 / 1554836 | 16:02:17 / 1761774949 |
| 2026-11-05 | 15:18:14 / 2206662 | 15:59:22 / 1927422 | 16:00:49 / 1542778 | 16:02:18 / 1725324956 |
| 2026-11-06 | 15:18:14 / 2061334 | 15:59:23 / 1925964 | 16:00:50 / 1544519 | 16:02:19 / 1738854454 |
| 2026-11-07 | 15:18:15 / 1359551 | 15:59:23 / 1919688 | 16:00:51 / 1573046 | 16:02:20 / 1398491576 |
| 2026-11-08 | 15:18:15 / 1470653 | 15:59:24 / 1924145 | 16:00:52 / 1557535 | 16:02:21 / 1459774905 |
| 2026-11-09 | 15:18:16 / 2140578 | 15:59:25 / 1927035 | 16:00:53 / 1554678 | 16:02:22 / 1842704471 |
| 2026-11-10 | 15:18:16 / 2030961 | 15:59:26 / 1925078 | 16:00:54 / 1546871 | 16:02:23 / 1717414205 |
| 2026-11-11 | 15:18:17 / 1844767 | 15:59:27 / 1924996 | 16:00:56 / 1563276 | 16:02:24 / 1588085087 |
| 2026-11-12 | 15:18:17 / 1871840 | 15:59:28 / 1925323 | 16:00:56 / 1597807 | 16:02:25 / 1447364833 |
| 2026-11-13 | 15:18:18 / 2214214 | 15:59:29 / 1925523 | 16:00:57 / 1604050 | 16:02:26 / 1651209457 |
| 2026-11-14 | 15:18:18 / 2343701 | 15:59:30 / 1925568 | 16:00:58 / 1606412 | 16:02:27 / 1687626232 |
| 2026-11-15 | 15:18:19 / 2284495 | 15:59:31 / 1923501 | 16:00:59 / 1615280 | 16:02:28 / 1612153540 |
| 2026-11-16 | 15:18:19 / 2104438 | 15:59:32 / 1924444 | 16:01:00 / 1608645 | 16:02:29 / 1560480178 |
| 2026-11-17 | 15:18:20 / 2205514 | 15:59:33 / 1922640 | 16:01:01 / 1613614 | 16:02:30 / 1569927082 |
| 2026-11-18 | 15:18:20 / 2026029 | 15:59:34 / 1925879 | 16:01:02 / 1629751 | 16:02:31 / 1607193518 |
| 2026-11-19 | 15:18:21 / 2087095 | 15:59:35 / 1924263 | 16:01:03 / 1607888 | 16:02:31 / 1698677796 |
| 2026-11-20 | 15:18:22 / 2481326 | 15:59:36 / 1924085 | 16:01:04 / 1591331 | 16:02:32 / 1788640509 |
| 2026-11-21 | 15:18:22 / 2302833 | 15:59:37 / 1921634 | 16:01:05 / 1589345 | 16:02:33 / 1800546484 |
| 2026-11-22 | 15:18:23 / 1845982 | 15:59:38 / 1921125 | 16:01:06 / 1582321 | 16:02:35 / 1805093177 |
| 2026-11-23 | 15:18:23 / 2121249 | 15:59:39 / 1921963 | 16:01:07 / 1601909 | 16:02:36 / 1615780724 |
| 2026-11-24 | 15:18:24 / 2119786 | 15:59:40 / 1926255 | 16:01:08 / 1612740 | 16:02:37 / 1560273155 |
| 2026-11-25 | 15:18:24 / 2212985 | 15:59:41 / 1922214 | 16:01:08 / 1550079 | 16:02:38 / 1581249840 |
| 2026-11-26 | 15:18:25 / 1820129 | 15:59:43 / 1920364 | 16:01:09 / 1545064 | 16:02:39 / 1737220561 |
| 2026-11-27 | 15:18:25 / 1970186 | 15:59:44 / 1924408 | 16:01:10 / 1565104 | 16:02:40 / 1822990886 |
| 2026-11-28 | 15:18:26 / 1616077 | 15:59:45 / 1922664 | 16:01:11 / 1566119 | 16:02:41 / 1768321356 |
| 2026-11-29 | 15:18:26 / 1721430 | 15:59:46 / 1921925 | 16:01:12 / 1547636 | 16:02:42 / 1654685924 |
| 2026-11-30 | 15:18:27 / 2017953 | 15:59:46 / 1927181 | 16:01:13 / 1540920 | 16:02:43 / 1589543056 |
| 2026-12-01 | 15:18:27 / 2075871 | 15:59:47 / 1921575 | 16:01:14 / 1554124 | 16:02:44 / 1653668123 |
| 2026-12-02 | 15:18:28 / 1914674 | 15:59:48 / 1923942 | 16:01:16 / 1557179 | 16:02:45 / 1658294051 |
| 2026-12-03 | 15:18:28 / 2722956 | 15:59:49 / 1926784 | 16:01:17 / 1578120 | 16:02:46 / 1805993651 |
| 2026-12-04 | 15:18:29 / 2779472 | 15:59:50 / 1925742 | 16:01:18 / 1667492 | 16:02:47 / 2010497739 |
| 2026-12-05 | 15:18:30 / 3033160 | 15:59:51 / 1926982 | 16:01:19 / 1713752 | 16:02:48 / 3038897683 |
| 2026-12-06 | 15:18:30 / 2442846 | 15:59:52 / 1925984 | 16:01:20 / 1652355 | 16:02:49 / 2716918670 |
| 2026-12-07 | 15:18:31 / 2400825 | 15:59:53 / 1924316 | 16:01:21 / 1385705 | 16:02:50 / 2504264145 |
| 2026-12-08 | 15:18:31 / 2141150 | 15:59:54 / 1907761 | 16:01:22 / 1362018 | 16:02:51 / 2380795279 |
| 2026-12-09 | 15:18:32 / 2279230 | 15:59:55 / 1922357 | 16:01:23 / 1352843 | 16:02:52 / 2295310735 |
| 2026-12-10 | 15:18:32 / 2084618 | 15:59:56 / 1923367 | 16:01:24 / 1359918 | 16:02:53 / 2255577862 |
| 2026-12-11 | 15:18:33 / 2025213 | 15:59:57 / 1922157 | 16:01:25 / 1353190 | 16:02:54 / 2172049470 |
| 2026-12-12 | 15:18:33 / 1590056 | 15:59:58 / 1919827 | 16:01:26 / 1377942 | 16:02:55 / 1864084513 |
| 2026-12-13 | 15:18:34 / 1665029 | 15:59:59 / 1922265 | 16:01:27 / 1388795 | 16:02:56 / 1916261294 |

</details>

### 본문을 받지 않았거나 읽기 전에 중단한 추가 요청

아래 시각은 모두 2026-12-14 UTC다. HEAD 표에 중복 집계하지 않았다. Blockscout의 URL과 요청 본문은 아래 `receipt`와 `internal` 행과 같다.

| 시각 | 요청 | 결과 |
|---|---|---|
| 15:03:16, 15:54:08 | curl HEAD 정규 블록 `2026/9/15.parquet` | 응답 Date 기준, 각각 HTTP 200, Content-Length 1920237 B |
| 15:17:46 | urllib POST receipt | HTTP 403, Content-Length 17 B, 한도·Retry-After 헤더 없음 |
| 15:18:35 | urllib HEAD 정규 블록 `2026/9/15.parquet` | HTTP 403, Content-Length 17 B |
| 15:32:33 | urllib GET internal | HTTP 403, Content-Length 17 B, 한도·Retry-After 헤더 없음 |
| 15:58:12~15:58:32 | curl GET internal | 20초 제한에서 시간 초과, 수신 0 B |

## 공개 응답 기록

| 파일 또는 검사 | 출처 (메서드·URL·쿼리·공개 본문) | 수집 시각 (UTC) | 행 수 | sha256 | 비고 |
|---|---|---|---|---|---|
| checksum | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-09-15.zip.CHECKSUM` | 2026-12-14T15:17:45Z | 1 | `137bee176a339cb247d13c9a44bec11c7c15451b5e3639da1c3e56f50ffa2896` | HTTP 200, 91 B, memory only, expected ZIP SHA-256=589a066a08f0048f00a5a7ec4c6ea5d5f193e79d8a5002b844e00e2882ad538f |
| ETHUSDT-1s | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-09-15.zip` | 2026-12-14T15:17:45Z | 86400 | `589a066a08f0048f00a5a7ec4c6ea5d5f193e79d8a5002b844e00e2882ad538f` | HTTP 200, 2206944 B, memory only, SHA-256 verified, CSV bytes=12277555, 12 columns, no header, open/close us=1789430400000000..1789516799999999, continuous 1s |
| receipt | `POST https://eth.blockscout.com/api/eth-rpc {"jsonrpc":"2.0","id":1,"method":"eth_getTransactionReceipt","params":["0x3fb79e94694348e8c08bea037fe507ee267b704fc0a8dd6c54cc1d57a2320d89"]}` | 2026-12-14T15:58:11Z | 1 | `2733f75571559dd37f4b603d211abd5e9e6fb5ce17929673809d349a7013c65b` | HTTP 200, 4176 B, memory only, root=id,jsonrpc,result, result=blockHash,blockNumber,contractAddress,cumulativeGasUsed,effectiveGasPrice,from,gasUsed,logs,logsBloom,status,to,transactionHash,transactionIndex,type, logs=5, log fields=address,blockHash,blockNumber,data,logIndex,removed,topics,transactionHash,transactionIndex, rate-limit/retry headers={"x-ratelimit-limit": "10", "x-ratelimit-remaining": "9", "x-ratelimit-reset": "114634"} |
| internal | `GET https://eth.blockscout.com/api/v2/transactions/0x3fb79e94694348e8c08bea037fe507ee267b704fc0a8dd6c54cc1d57a2320d89/internal-transactions` | 2026-12-14T16:03:47Z | 11 | `bb9690a5a3cb590fac1f288214c2abe0bf4f3bff6f9887cd28be1439692c164d` | HTTP 200, 35234 B, memory only, root=items,meta,next_page_params, next_page=False, fields=block_number,created_contract,error,from,gas_limit,index,success,timestamp,to,transaction_hash,transaction_index,type,value, rate-limit/retry headers={"x-ratelimit-limit": "180", "x-ratelimit-remaining": "179", "x-ratelimit-reset": "48254"} |

## G1 Binance 현물 ETHUSDT 1초봉

[가격 자료 검사기](../src/g1_prices.py)를 `python3 -m src.g1_prices --download`로 실행했다. 저장 위치는 `data/raw/binance/`이고 수집 시각은 응답 본문을 모두 읽은 UTC 시각이다. 파일별 SHA-256과 크기는 수신한 원본 바이트 기준이다. ZIP 행 수는 내부 CSV의 관측 봉 수다. 각 UTC 날짜의 자정부터 다음 자정 직전까지 시가·종가 시각을 순서대로 검증했다. CHECKSUM 행에는 체크섬 파일 자체의 해시를 기록했다.

| 파일 | 출처 (메서드·URL) | 수집 시각 (UTC) | 행 수 | SHA-256 | 상태·크기·검사 |
|---|---|---|---:|---|---|
| ETHUSDT-1s-2026-09-15.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-09-15.zip.CHECKSUM` | 2026-12-14T16:17:20Z | 1 | `137bee176a339cb247d13c9a44bec11c7c15451b5e3639da1c3e56f50ffa2896` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-09-15.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-09-15.zip` | 2026-12-14T16:17:20Z | 86400 | `589a066a08f0048f00a5a7ec4c6ea5d5f193e79d8a5002b844e00e2882ad538f` | HTTP 200, 2206944 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-09-16.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-09-16.zip.CHECKSUM` | 2026-12-14T16:17:21Z | 1 | `0db532b629b1c87357503909c24a20247387f7fa471c5fa6545d3c69f82a76e8` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-09-16.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-09-16.zip` | 2026-12-14T16:17:21Z | 86400 | `55365df1f4081eb7318d1b8406637476c35c91e721656d221f443e7d72fbebb5` | HTTP 200, 2107216 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-09-17.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-09-17.zip.CHECKSUM` | 2026-12-14T16:17:22Z | 1 | `892779fd33ea77c1ac650c396f8e8c1eeed34f0597121593a3666db5cdc03da4` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-09-17.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-09-17.zip` | 2026-12-14T16:17:22Z | 86400 | `1c04b152feea547fc979d45788205dabeea19654b7fefdd874afea6b8a2ec90c` | HTTP 200, 1943106 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-09-18.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-09-18.zip.CHECKSUM` | 2026-12-14T16:17:22Z | 1 | `c7ad645c10d2f76eac0e4b87236d47dae0d17033d1b35b8b81f3c1198307f8f4` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-09-18.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-09-18.zip` | 2026-12-14T16:17:23Z | 86400 | `e54d9444d14328090c22fb09d2a6f026cc9de835eb3ce624db1e9fa0d33e5ade` | HTTP 200, 2294791 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-09-19.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-09-19.zip.CHECKSUM` | 2026-12-14T16:17:24Z | 1 | `300e1ad04b94a9a79883566268c30b8abe07db943ecc6b539412840d585f6caf` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-09-19.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-09-19.zip` | 2026-12-14T16:17:26Z | 86400 | `dc38dd129fd9176335bd50f471f11c669cd3be13ca2180dba0d31cef28b8588e` | HTTP 200, 1928084 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-09-20.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-09-20.zip.CHECKSUM` | 2026-12-14T16:17:27Z | 1 | `86e62e85d792e4b8a07de6fef17c3e722ae460907f5986f79b78f923e0f650ab` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-09-20.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-09-20.zip` | 2026-12-14T16:17:27Z | 86400 | `d878ee385c03cf2a4869e46eefd2d1f045b18817624820b41edf64bcf95e87f3` | HTTP 200, 1995891 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-09-21.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-09-21.zip.CHECKSUM` | 2026-12-14T16:17:28Z | 1 | `3a734871930dd44f6ca4563abd531c56a40a3fe5ffeb7d8ddd789687dfa72842` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-09-21.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-09-21.zip` | 2026-12-14T16:17:28Z | 86400 | `69fe045bfc258e35f97f5b11109680f5ddb451c99ab3d23495b94ba9ee7f9af1` | HTTP 200, 2543850 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-09-22.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-09-22.zip.CHECKSUM` | 2026-12-14T16:17:29Z | 1 | `b56b0e5417217ac1259a6b0492b93102815ba898719c3f7feea585e1f82d3496` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-09-22.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-09-22.zip` | 2026-12-14T16:17:29Z | 86400 | `d86e6236271985c9698aae5f9c58d92fcb91cb5f92dda87b347d1aecac59704a` | HTTP 200, 2305339 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-09-23.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-09-23.zip.CHECKSUM` | 2026-12-14T16:17:30Z | 1 | `e472b75e3fe77b62712f4abaafa484e8a992a76bf9c91a1c6aa3997b0a1101c9` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-09-23.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-09-23.zip` | 2026-12-14T16:17:30Z | 86400 | `c6a4113d5ce5fdc395b5abd91200bf1cb7ec65808e947b735300e018356921f5` | HTTP 200, 2194078 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-09-24.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-09-24.zip.CHECKSUM` | 2026-12-14T16:17:31Z | 1 | `c66fafef7b91c2c1fc2ce242b0bc23b55a11fba0e60736650ec27d7c09e2ce67` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-09-24.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-09-24.zip` | 2026-12-14T16:17:31Z | 86400 | `8fcd73d3270d1e93567fbf85ce89967d5b100bc6549f09cbac0cc291ebb432e0` | HTTP 200, 2100816 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-09-25.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-09-25.zip.CHECKSUM` | 2026-12-14T16:17:32Z | 1 | `73231e8f5998f293c4e2cfc644024d3c73690734db5b933bc5b037fce4040b38` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-09-25.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-09-25.zip` | 2026-12-14T16:17:32Z | 86400 | `6b73123737882c9e243d2b310a6d4f30c8435809f1bb77f0f51fb6084c55b5ba` | HTTP 200, 1965738 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-09-26.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-09-26.zip.CHECKSUM` | 2026-12-14T16:17:32Z | 1 | `66b69f22430594eea527b2a6d59b9ee2845240ca0372c827ecdd50a164beda49` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-09-26.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-09-26.zip` | 2026-12-14T16:17:33Z | 86400 | `471c147dcf3a21214a26a5c1c16c7614c1a25702ef128704d189aa19f4d19b1e` | HTTP 200, 1552913 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-09-27.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-09-27.zip.CHECKSUM` | 2026-12-14T16:17:33Z | 1 | `272ec3a841deba311e625de3594f55acb16b77906bb54a9fef43fed259380dc5` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-09-27.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-09-27.zip` | 2026-12-14T16:17:34Z | 86400 | `e7e57c9c2c30f8317a0b14f987d7e2b9280c798408524533919f8e5db75304fd` | HTTP 200, 1682819 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-09-28.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-09-28.zip.CHECKSUM` | 2026-12-14T16:17:34Z | 1 | `558fbb67f25ceb0d1077f7ecc3add7ae2e7fbae9df24d1add25f66ce3fd111d5` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-09-28.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-09-28.zip` | 2026-12-14T16:17:34Z | 86400 | `ded4dc3d4e7a2e2f45c3e343ca18a5dfcaa6df5331dc51af2dc7fca50e6f3c45` | HTTP 200, 2116242 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-09-29.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-09-29.zip.CHECKSUM` | 2026-12-14T16:17:35Z | 1 | `e79f185a91b794021f3b3fbe3eeac9706c6434502c550398524184bcc5f23f3c` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-09-29.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-09-29.zip` | 2026-12-14T16:17:35Z | 86400 | `e81e492817c45b605283083c9f5cdef3510ec7011f70e86963067f1cf3f7cbfc` | HTTP 200, 2048451 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-09-30.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-09-30.zip.CHECKSUM` | 2026-12-14T16:17:36Z | 1 | `096bbf971c5de6e7f1c3c2ef9637beb1de9510f408f9896df2d1eb6f60473812` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-09-30.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-09-30.zip` | 2026-12-14T16:17:36Z | 86400 | `1a8e81906323d99b88819ae3d52e1883d2a23b30e6ca2fca2073fe5660ea64fb` | HTTP 200, 2028863 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-10-01.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-01.zip.CHECKSUM` | 2026-12-14T16:17:37Z | 1 | `be04885bf425cacb42c5dd2429ebcd0737231bfb3e1d8a34097aaa85dc6dcef7` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-10-01.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-01.zip` | 2026-12-14T16:17:37Z | 86400 | `9672ee25ec2d7944c8ae86c267b729a92e84ae0e87d8021675b7d89d849a3a29` | HTTP 200, 1939134 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-10-02.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-02.zip.CHECKSUM` | 2026-12-14T16:17:38Z | 1 | `b450be96f6a01ed860bed32b5567f8eac259694628b74f809ab0de5ecc29f882` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-10-02.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-02.zip` | 2026-12-14T16:17:38Z | 86400 | `6e9704edd4b755fa9f3480e62ba249a7b5773d1e7112e1219582fc6b9d61fee7` | HTTP 200, 2107739 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-10-03.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-03.zip.CHECKSUM` | 2026-12-14T16:17:39Z | 1 | `d6056068d2c4ed06ee683e61824e91f19d47018926c1a7b9758b732fbc30c0a9` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-10-03.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-03.zip` | 2026-12-14T16:17:39Z | 86400 | `c7b19c07bf4aa3d6f1a6b86a153716d6d1a0997501315665546498f9a9cfcbbf` | HTTP 200, 1441181 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-10-04.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-04.zip.CHECKSUM` | 2026-12-14T16:17:39Z | 1 | `6411aa6c930aff734f011309529a5247fbe714c829da2441c8a8bc22a294146b` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-10-04.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-04.zip` | 2026-12-14T16:17:40Z | 86400 | `d0ba56ff1a59412d0a4a00680834289b2ccba76b3d044fd40b7de56e63334665` | HTTP 200, 1511339 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-10-05.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-05.zip.CHECKSUM` | 2026-12-14T16:17:41Z | 1 | `85f87e40452f77331ab62fc99665db19fd8ee9437b703520d4f9731fe3050ecc` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-10-05.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-05.zip` | 2026-12-14T16:17:41Z | 86400 | `69dd98ce322f1a6785313e9882e59bfd972e302fe58212d666de3dd314f4f222` | HTTP 200, 1861596 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-10-06.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-06.zip.CHECKSUM` | 2026-12-14T16:17:41Z | 1 | `ae58d235b5a48f42081cc7fe4f994d0619ee3153fa018143f665d1b3d471cfa2` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-10-06.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-06.zip` | 2026-12-14T16:17:42Z | 86400 | `1027ddff24044a2441dcf15b804aa0c8b638650323765bc493261c4798445272` | HTTP 200, 1861888 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-10-07.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-07.zip.CHECKSUM` | 2026-12-14T16:17:42Z | 1 | `63f941a5659f2ff617220e9ab0b205dee1da61f2f3671336c388eedb6586ce4b` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-10-07.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-07.zip` | 2026-12-14T16:17:43Z | 86400 | `44efe4849a73e142e05cfae606f3477671a4b5e7aeeba11a7061df5c0988a5d4` | HTTP 200, 2236398 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-10-08.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-08.zip.CHECKSUM` | 2026-12-14T16:17:43Z | 1 | `478783736d7f078d32371f7746a13fbd18d869e835ab5b5dade8636fdadf49c8` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-10-08.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-08.zip` | 2026-12-14T16:17:44Z | 86400 | `75f8af63a3cc02b4809d3b8f6f9b432076d54c8950e6132c1c4736c616d6cf5d` | HTTP 200, 2213317 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-10-09.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-09.zip.CHECKSUM` | 2026-12-14T16:17:44Z | 1 | `3073fdec076a49fb300a73259b705bcb991ab2c6996331df71a6fe2ea11c7bc3` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-10-09.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-09.zip` | 2026-12-14T16:17:45Z | 86400 | `45b7d3df1e686fd2d8f92355434f1b6da60318596dee765956d3ab08eb99811a` | HTTP 200, 1840635 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-10-10.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-10.zip.CHECKSUM` | 2026-12-14T16:17:45Z | 1 | `01ab23b0fbce795b1a1ea1352979037fdee13013e73bb956d9b7a367c380486b` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-10-10.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-10.zip` | 2026-12-14T16:17:46Z | 86400 | `9ebfece501db384b0b604bab676083c68847e36bc8c1bb1511e9d6db50b084d4` | HTTP 200, 1677971 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-10-11.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-11.zip.CHECKSUM` | 2026-12-14T16:17:46Z | 1 | `fabc6bbf421c7ae954774285facae74604f5ee90f6266e534f4c8f33006d24d3` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-10-11.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-11.zip` | 2026-12-14T16:17:47Z | 86400 | `32a3af8faadd86f0f8471e9512fe9452de08296dc0c45f73bb16e0c3993a6cef` | HTTP 200, 1902282 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-10-12.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-12.zip.CHECKSUM` | 2026-12-14T16:17:47Z | 1 | `3f9aa205a65d28f1600ee3fae4adeae5fbe2fd48ded8e7287e27aca2df973644` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-10-12.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-12.zip` | 2026-12-14T16:17:47Z | 86400 | `5aa177f0c7c4105befd89639486402a2fbf2d7302553bcaeaa78b0b24446669f` | HTTP 200, 1916889 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-10-13.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-13.zip.CHECKSUM` | 2026-12-14T16:17:48Z | 1 | `1b2528a57deb04074f6f23dcf618d6aef054e438b84bf7e3cfe86dc6bf125d83` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-10-13.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-13.zip` | 2026-12-14T16:17:48Z | 86400 | `64ab3607dd3e8160dfbeb61fc58f0c80945ea6327aaa3811cb66b39c892ff640` | HTTP 200, 1987341 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-10-14.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-14.zip.CHECKSUM` | 2026-12-14T16:17:49Z | 1 | `942f6f15cb6cb23b5f80f4b93d4ff50e640d7f011692005bd5d13f92c4ad3583` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-10-14.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-14.zip` | 2026-12-14T16:17:49Z | 86400 | `a0c2f3fee9544b56517c33efca192cb072e264f1cc2857414bae56eaa2162325` | HTTP 200, 2140666 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-10-15.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-15.zip.CHECKSUM` | 2026-12-14T16:17:50Z | 1 | `43832e26daea8dd71b78f94f8cc8e3211e6fa48b6793af53126c21195f1accb5` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-10-15.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-15.zip` | 2026-12-14T16:17:50Z | 86400 | `e549542424b0e3513fff4ac648485abbe6340f17302bc55995a2e0604b3da97e` | HTTP 200, 2322109 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-10-16.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-16.zip.CHECKSUM` | 2026-12-14T16:17:51Z | 1 | `4963dc1e0c068a9c182b58b01ffca3b81db35daf4941aae1a22becd0a677e5ab` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-10-16.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-16.zip` | 2026-12-14T16:17:51Z | 86400 | `346476edffe87b387d462c9d46dad706191c68fe56013f4ad442d60f4fc371d2` | HTTP 200, 2042527 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-10-17.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-17.zip.CHECKSUM` | 2026-12-14T16:17:52Z | 1 | `e495850a4542cfa8961434260df55e335964b87d207de04ef13a63f5e3406ee8` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-10-17.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-17.zip` | 2026-12-14T16:17:52Z | 86400 | `cb2e5ff523aa60a429b3a2b3ef8ccc4e44001c45fe28db31251e65fb9a24e996` | HTTP 200, 1576349 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-10-18.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-18.zip.CHECKSUM` | 2026-12-14T16:17:53Z | 1 | `a7539086547cd5c4968de6fb832e96e4eed9d910340aeea69c4a9a2621123597` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-10-18.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-18.zip` | 2026-12-14T16:17:53Z | 86400 | `61c8b88d778116d09ebc1d56a99faea3519e85c5f01c2e6e54334fad1ac8cf90` | HTTP 200, 1707750 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-10-19.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-19.zip.CHECKSUM` | 2026-12-14T16:17:54Z | 1 | `60b6e3c56cbacb831e86475b5f75ad45866e80a744caa3ef61c96fd61edb44c0` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-10-19.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-19.zip` | 2026-12-14T16:17:54Z | 86400 | `4955ea4f5de41a88e3686cf35b354c58d6f14054efd2a36ad6570c61df1910e2` | HTTP 200, 1803454 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-10-20.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-20.zip.CHECKSUM` | 2026-12-14T16:17:54Z | 1 | `c7277520f7715f6aba3ed4f2d0425b757a781bc7d7376a887fdc7b97bab96c13` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-10-20.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-20.zip` | 2026-12-14T16:17:55Z | 86400 | `bad8b830d757b7de88f9a797292324fa9b50a1fed79e51575655d99cb665fdc9` | HTTP 200, 1901317 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-10-21.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-21.zip.CHECKSUM` | 2026-12-14T16:17:55Z | 1 | `125de15f0a146372fe54ceaabd3e61f4eb4c6801760ca610d53b2a7efaa525f4` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-10-21.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-21.zip` | 2026-12-14T16:17:56Z | 86400 | `28f6d21cc90ae1cd05fe65b0c9b3e61b59b9a5a33bb443d39c1a7101848136b2` | HTTP 200, 2017405 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-10-22.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-22.zip.CHECKSUM` | 2026-12-14T16:17:56Z | 1 | `dd47fac4095601cfbe9c8fa7bc81ad0ab51f8e475ff4ada86963f70d8ecdc8a4` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-10-22.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-22.zip` | 2026-12-14T16:17:57Z | 86400 | `af11c7b32f060f8160c97d88f897d15c899a3fada57f8433df036e09781189c5` | HTTP 200, 2020152 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-10-23.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-23.zip.CHECKSUM` | 2026-12-14T16:17:57Z | 1 | `88177e475afb19f5bda8757ec0aa1edb9b808c1095c16986a727193c82fdb40c` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-10-23.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-23.zip` | 2026-12-14T16:17:58Z | 86400 | `b00a048988d1aab80c48e7aa40a2ab64e56112f58dd775fdfc90f24642905be3` | HTTP 200, 1937417 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-10-24.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-24.zip.CHECKSUM` | 2026-12-14T16:17:58Z | 1 | `0982f955c3979d91c6e1c91a66bc0c2e377c6dd7060cb8c253cf74159dac9a7b` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-10-24.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-24.zip` | 2026-12-14T16:17:58Z | 86400 | `13fe20f791b72b4108ece8175933a73f422005246f2b3d2888f6631e2b6f0db9` | HTTP 200, 1756677 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-10-25.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-25.zip.CHECKSUM` | 2026-12-14T16:17:59Z | 1 | `87de5f22d56f71b0bf5edebbb55613162567e4baeaba7410f29c10b1f4010f7d` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-10-25.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-25.zip` | 2026-12-14T16:17:59Z | 86400 | `75e2c7e66b91bca1c498cef79ecc3f498ab41f7a830fbb19898acb212706848a` | HTTP 200, 1624383 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-10-26.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-26.zip.CHECKSUM` | 2026-12-14T16:18:00Z | 1 | `7fb1fd2cdf81b56032088e6ee15d6b363d20c9b5d1818eb109a1f4a9d4550f6e` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-10-26.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-26.zip` | 2026-12-14T16:18:00Z | 86400 | `7d9541010ba6dbaad64e2c8f51eda35a07e3f6d240d1b18a26f7da5d79b71de5` | HTTP 200, 2009866 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-10-27.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-27.zip.CHECKSUM` | 2026-12-14T16:18:01Z | 1 | `8e2879f3e3186f6cb6ce16d42276cabf12b541581bda880f3185afa64dccccad` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-10-27.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-27.zip` | 2026-12-14T16:18:01Z | 86400 | `04acc401374bf5ea21e0842608c99e60077185b2cba647217ff162a5e21de1f5` | HTTP 200, 1851181 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-10-28.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-28.zip.CHECKSUM` | 2026-12-14T16:18:02Z | 1 | `7414bb805cc146dca866a8bcd2a5e8d4868df87daf90d4da69802cfbed62d121` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-10-28.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-28.zip` | 2026-12-14T16:18:02Z | 86400 | `f5d63b9614c5d08c01a86f9862fd3bee71629cba8a240c4824d25f38ce55db06` | HTTP 200, 1845943 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-10-29.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-29.zip.CHECKSUM` | 2026-12-14T16:18:02Z | 1 | `ba78b5258678c5a7267407d24f4b16e67b2c9a1ca5d7b36877ee490c0e5a6e4c` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-10-29.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-29.zip` | 2026-12-14T16:18:03Z | 86400 | `c5ea65fe8a56c7390811a9ed467abc1248bea76bb750014ebbad78a7e859b356` | HTTP 200, 2178027 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-10-30.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-30.zip.CHECKSUM` | 2026-12-14T16:18:03Z | 1 | `e0a6e61eafe594377d5af46f473e6c2c99e588448198c832eb2ff265bf8275df` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-10-30.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-30.zip` | 2026-12-14T16:18:04Z | 86400 | `4a4f4877dd5e6409e924e4392a69d44843615dd81eb971939d53844a101fb951` | HTTP 200, 2292322 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-10-31.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-31.zip.CHECKSUM` | 2026-12-14T16:18:04Z | 1 | `7c48c02007e444b407295ed952dae5d78696825164c3f012404afc1581208638` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-10-31.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-10-31.zip` | 2026-12-14T16:18:04Z | 86400 | `fc3b2ce612df659eb58f697573c76727cf5e3e184865f0c4ad1ee891c92dab94` | HTTP 200, 1413463 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-11-01.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-01.zip.CHECKSUM` | 2026-12-14T16:18:05Z | 1 | `fb9d87061ed22e91369bce0d6bf0fd2a2bed4173f007c1a0382e771c3873e32b` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-11-01.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-01.zip` | 2026-12-14T16:18:05Z | 86400 | `05fc05ce94fc1d2f06dacf86b3f9f5d06d1cc3ced19af844dfdb1bf044417fec` | HTTP 200, 1518924 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-11-02.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-02.zip.CHECKSUM` | 2026-12-14T16:18:06Z | 1 | `fe63a394580bce25597c5076307354ddfb5340f3f7f364a44a0d40ea325da575` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-11-02.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-02.zip` | 2026-12-14T16:18:06Z | 86400 | `175194e50e6b9bba6c6f1e142ca4edda5bea3926401ffd9599f2fd39ad732856` | HTTP 200, 1914443 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-11-03.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-03.zip.CHECKSUM` | 2026-12-14T16:18:07Z | 1 | `2e71a09f376806e3baf721f89db7dfe3b187d225c33704c856f88204f3d974d5` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-11-03.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-03.zip` | 2026-12-14T16:18:07Z | 86400 | `65e9c405acb7e02eae0a5b69d9dcf47e1a74ea54a7f1f40ac9bd7b04fc56a25f` | HTTP 200, 1737784 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-11-04.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-04.zip.CHECKSUM` | 2026-12-14T16:18:07Z | 1 | `10e9e715f4233707f77e952bb9f7b158f526edc2a16119d8b7b4cd1c5b6b18fe` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-11-04.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-04.zip` | 2026-12-14T16:18:08Z | 86400 | `bfcb5e6cf13dca24adf3b266fc55c64c6cdb581cbaec5a4ad3a1405e64d77cb7` | HTTP 200, 2148886 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-11-05.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-05.zip.CHECKSUM` | 2026-12-14T16:18:08Z | 1 | `e7aba23a9e628736422d8bc2805eb002f6b0fcdf190b3ed6bfbe025ca1e0835a` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-11-05.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-05.zip` | 2026-12-14T16:18:09Z | 86400 | `c295d864fb52222c00683e3fa505ebcd7215cd300614c4f32cc41c523a006c47` | HTTP 200, 2206662 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-11-06.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-06.zip.CHECKSUM` | 2026-12-14T16:18:09Z | 1 | `ba66b0479038d706e4d9a76a325d503b5cc3c8b8418738e039c348e45b204200` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-11-06.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-06.zip` | 2026-12-14T16:18:10Z | 86400 | `eec6d3911721f4f0f4ff285d35e31b69b5d3cee55746e216fabbadde9abe40d9` | HTTP 200, 2061334 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-11-07.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-07.zip.CHECKSUM` | 2026-12-14T16:18:10Z | 1 | `b070204487c5e42ef20e5473f966ca1f5c5eca40714c98f826c07a225f407403` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-11-07.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-07.zip` | 2026-12-14T16:18:10Z | 86400 | `7360c5cc9b070acfb859d9f1d8c7793c269b125ffcbcf0012508fe70146f7c5e` | HTTP 200, 1359551 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-11-08.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-08.zip.CHECKSUM` | 2026-12-14T16:18:11Z | 1 | `2e45c8b98ff98d52698bd0a37bdcfa86a1b679fd24a9715786f02854423312ac` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-11-08.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-08.zip` | 2026-12-14T16:18:11Z | 86400 | `8f6a258937cb74fb06135f682e74aab77ec962d40e2af7998a038f78e4e7687c` | HTTP 200, 1470653 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-11-09.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-09.zip.CHECKSUM` | 2026-12-14T16:18:12Z | 1 | `f80403db2495f59c330c7f6497b62fce6582745272185fdd9ab39b45a51eee3d` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-11-09.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-09.zip` | 2026-12-14T16:18:12Z | 86400 | `5df3260effd4c151033568c46702ea3d4eb2a5df555feabb2e6be8ab8929c891` | HTTP 200, 2140578 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-11-10.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-10.zip.CHECKSUM` | 2026-12-14T16:18:13Z | 1 | `47343ddc177e93d1158c48b8ce3ecab39d3b4201e9bb74cf90dcf955f19b814f` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-11-10.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-10.zip` | 2026-12-14T16:18:13Z | 86400 | `413cf9a30483f6bc58665e27bdf6c0bf933729d8664591e6c28324b40c3ecbfe` | HTTP 200, 2030961 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-11-11.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-11.zip.CHECKSUM` | 2026-12-14T16:18:14Z | 1 | `9ce4bd08e139f0cdbe4a9ed6b902ae4cf0bb4411c0877725f21681728390588a` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-11-11.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-11.zip` | 2026-12-14T16:18:14Z | 86400 | `897ab6db8d5641af324ad5684c0f028cc8aced0a0c1128a29bd4b5e07392a775` | HTTP 200, 1844767 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-11-12.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-12.zip.CHECKSUM` | 2026-12-14T16:18:15Z | 1 | `a67cd60bdecc1b8f54f3e55786aa9783d4afda2f4ca525f26dd5102b9929347a` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-11-12.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-12.zip` | 2026-12-14T16:18:15Z | 86400 | `de28300e02453ff8adcefe00512f9e0579a6e862e310e00d77e5fe00d5423389` | HTTP 200, 1871840 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-11-13.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-13.zip.CHECKSUM` | 2026-12-14T16:18:16Z | 1 | `505edb64cc24785cc97002f1d8e320fc8b9b000eb97fe3e39847a9adf2cb6629` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-11-13.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-13.zip` | 2026-12-14T16:18:16Z | 86400 | `bbdd2509512370eb47aa09ca9b5b5c84b0bb833fe2bc42d870b49e01d43f0e87` | HTTP 200, 2214214 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-11-14.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-14.zip.CHECKSUM` | 2026-12-14T16:18:17Z | 1 | `8ae94fe27dc1ecc3c2c640190ac9d7d23f4ba92bba76fc67f4cf896548b93bc6` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-11-14.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-14.zip` | 2026-12-14T16:18:17Z | 86400 | `c0fdb44b472572115adfc3bcf534401cf4c49c219d4526ecb3eca8aace2a7a27` | HTTP 200, 2343701 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-11-15.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-15.zip.CHECKSUM` | 2026-12-14T16:18:18Z | 1 | `61df59b9e51768b718a06cad9e409dd1d606e49f409e57889893ff9d34dc32ff` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-11-15.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-15.zip` | 2026-12-14T16:18:18Z | 86400 | `d0f4e517ec797bf20da0769839b88394f19dace0370e8f554af1e930bf7c03e5` | HTTP 200, 2284495 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-11-16.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-16.zip.CHECKSUM` | 2026-12-14T16:18:19Z | 1 | `2b9c5d909d8c877cfb585312ff5f44ca233c7ea65f8237c4ec483e6e36551f93` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-11-16.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-16.zip` | 2026-12-14T16:18:19Z | 86400 | `9d582e4d21c3db33830fb6c832a21de8e5f533adfbc32bdbd0e2f1d64c48ab49` | HTTP 200, 2104438 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-11-17.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-17.zip.CHECKSUM` | 2026-12-14T16:18:20Z | 1 | `579f56ef05dbc07f6777b7bf5c76a1fdffdbfc69884d926564abd27d567ebfab` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-11-17.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-17.zip` | 2026-12-14T16:18:20Z | 86400 | `90c7ed09a3f6d929ada9fa4a1e17374dde5f574ebd358e887aa9ee4c866fb42f` | HTTP 200, 2205514 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-11-18.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-18.zip.CHECKSUM` | 2026-12-14T16:18:21Z | 1 | `3bce4c0c3552afde7c4624d8921dea8a393f14750be0fe1950b36fc290b164d2` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-11-18.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-18.zip` | 2026-12-14T16:18:21Z | 86400 | `9b693db2b4f59a4d57490a0be0d4fc75682e7eb274b7cd0200d0ff8074fe1a1c` | HTTP 200, 2026029 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-11-19.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-19.zip.CHECKSUM` | 2026-12-14T16:18:21Z | 1 | `2ebed43eef886d42771eed277be75d999f33ed4be933eeab4b84adc566fc18c7` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-11-19.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-19.zip` | 2026-12-14T16:18:22Z | 86400 | `478c9faec59d0961e1ad9a7d071a08f71b4c3da394b26f5aa60c8f963a5057d7` | HTTP 200, 2087095 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-11-20.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-20.zip.CHECKSUM` | 2026-12-14T16:18:22Z | 1 | `05e41afc05766aa54e6868280938a03818a281c6a7fdc0eec1abcee3b8022fec` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-11-20.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-20.zip` | 2026-12-14T16:18:23Z | 86400 | `799b15cec8d0558e5738d93f4a7cfb683cf2641d9993dd88a6739a7e527fc89c` | HTTP 200, 2481326 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-11-21.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-21.zip.CHECKSUM` | 2026-12-14T16:18:23Z | 1 | `7f76ac6d348595ae38bb437becf6c2fd425e65759b9f8c6304dac0c0699671a3` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-11-21.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-21.zip` | 2026-12-14T16:18:24Z | 86400 | `c813ed72c863eef91114e2473fcaafb7de94718e8aeea3d7d7964edd45579321` | HTTP 200, 2302833 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-11-22.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-22.zip.CHECKSUM` | 2026-12-14T16:18:24Z | 1 | `d690ceb1662dd9a498fc103d534c9623a84af660c87d00b12fa2896a8d5911fe` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-11-22.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-22.zip` | 2026-12-14T16:18:25Z | 86400 | `5de07c12e7d156078485a5326a291141ca91866a7736ae2fd870fef5f870990a` | HTTP 200, 1845982 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-11-23.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-23.zip.CHECKSUM` | 2026-12-14T16:18:26Z | 1 | `21cc1b7e6d0385224280cbfbc992514f2154da1714231e7355479b19eecd2ff6` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-11-23.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-23.zip` | 2026-12-14T16:18:26Z | 86400 | `7a669a9190d68cf85d3b12c70656c14def3068325e104b7130d1b4d56cc07163` | HTTP 200, 2121249 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-11-24.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-24.zip.CHECKSUM` | 2026-12-14T16:18:26Z | 1 | `cd4a97d6bd9a128d23f9996da25695c6aa1072afc525f593894a040bc0aeb4c2` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-11-24.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-24.zip` | 2026-12-14T16:18:27Z | 86400 | `f2d2779a19852f5bb2a284af32f30fe84e9b9f2f00174126e0045e29abb8dba7` | HTTP 200, 2119786 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-11-25.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-25.zip.CHECKSUM` | 2026-12-14T16:18:28Z | 1 | `65092c2f2b540af23ea532d46ec3fb293c2b0cee42558a76e5297aba5f9cc2cb` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-11-25.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-25.zip` | 2026-12-14T16:18:28Z | 86400 | `21e848834f56864e9fb99ea674e4c61b70be897a191237b387e128a42f030c2b` | HTTP 200, 2212985 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-11-26.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-26.zip.CHECKSUM` | 2026-12-14T16:18:28Z | 1 | `3246f16ab2b2a6ff5b9fe1b0a7cab472a5371d0ce010e1c64cbff220301b7902` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-11-26.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-26.zip` | 2026-12-14T16:18:29Z | 86400 | `92e3b8433736aa686b9ff96d67b17d4d4e0ce593797af688f8e68bf14873ba91` | HTTP 200, 1820129 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-11-27.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-27.zip.CHECKSUM` | 2026-12-14T16:18:29Z | 1 | `bc3c4e14dd825c82d892a697d6884c3cd5641794ca6a890d19cfa8abb5f607d4` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-11-27.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-27.zip` | 2026-12-14T16:18:30Z | 86400 | `4e6e184a250cd927da49bffde849258ddacdfdf2f90d0f64bed83d2d90868dc5` | HTTP 200, 1970186 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-11-28.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-28.zip.CHECKSUM` | 2026-12-14T16:18:30Z | 1 | `04e5d5d85437c0d4814164ab41b0861ced6568cadda31d921032313d63c250af` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-11-28.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-28.zip` | 2026-12-14T16:18:30Z | 86400 | `05b7e8f87c4b7778c501ac618054fd9188727e98d6d63c7518ae1d67c007a131` | HTTP 200, 1616077 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-11-29.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-29.zip.CHECKSUM` | 2026-12-14T16:18:31Z | 1 | `034e10dba4a44c8c7e84abf543e9d19c00de49891d2cee1b89fb0c4d565a444b` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-11-29.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-29.zip` | 2026-12-14T16:18:31Z | 86400 | `a00010c72c28efd82a6991f3b426bd8fb07e1c03c7fc17f492758c9ec089ebf0` | HTTP 200, 1721430 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-11-30.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-30.zip.CHECKSUM` | 2026-12-14T16:18:32Z | 1 | `f3adaced1cd904dbea9c6ac222ac8e8fac376649455bc8f976c54ac937d3c7a3` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-11-30.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-11-30.zip` | 2026-12-14T16:18:32Z | 86400 | `368d52373228a020c4dc1f411969163f7425e383228bef362b772955a39bde40` | HTTP 200, 2017953 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-12-01.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-12-01.zip.CHECKSUM` | 2026-12-14T16:18:33Z | 1 | `7c7e013319e5072c0fff6bc3ffc5f2def1ec3962f03f6521d7cfed804a766581` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-12-01.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-12-01.zip` | 2026-12-14T16:18:33Z | 86400 | `c10c541090e7f76ae096fa51c26fe6b87289b8a40258b534029429fd39cd095b` | HTTP 200, 2075871 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-12-02.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-12-02.zip.CHECKSUM` | 2026-12-14T16:18:34Z | 1 | `53da004da37e48946f9d01c122aec57206ef0f959bdaff447e6e512c44f52ca9` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-12-02.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-12-02.zip` | 2026-12-14T16:18:34Z | 86400 | `758c06b16e4e8da1d3758b8611806540fdc1d61c626910ba2c043f49db73d835` | HTTP 200, 1914674 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-12-03.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-12-03.zip.CHECKSUM` | 2026-12-14T16:18:34Z | 1 | `bb9180ec4dac509977d06486d9e1b49d4446372dd09432639e3d101dca04c52d` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-12-03.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-12-03.zip` | 2026-12-14T16:18:35Z | 86400 | `46c111e3519d0441f0ab79223966e09447f94375e35481c294cdb1d30a98035c` | HTTP 200, 2722956 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-12-04.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-12-04.zip.CHECKSUM` | 2026-12-14T16:18:35Z | 1 | `2ce98145b980bbde24d362e80d6c1df6aa84776527cede808a4624a37f0f0503` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-12-04.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-12-04.zip` | 2026-12-14T16:18:36Z | 86400 | `ad55e0402b654002af9433ecc1093f99b4fb7e34ac509905025305b5806493ba` | HTTP 200, 2779472 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-12-05.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-12-05.zip.CHECKSUM` | 2026-12-14T16:18:36Z | 1 | `cc58ed90ef5e90ace754fd9de1bfc5f0b8f33083621af11872db85ca0659ac9b` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-12-05.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-12-05.zip` | 2026-12-14T16:18:36Z | 86400 | `487b6cb1315295b62557d79677574f94df0a076e463b74f92604ebbfb89e24de` | HTTP 200, 3033160 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-12-06.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-12-06.zip.CHECKSUM` | 2026-12-14T16:18:37Z | 1 | `6e9f0ea1f8eaac90f3ca6e9ca4c3fa6583350ab50b47de8ca88dcb14492edf41` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-12-06.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-12-06.zip` | 2026-12-14T16:18:38Z | 86400 | `0399ab769d363d4d4601b32beb406fc622f31ef3eb8c5a6a0f3374e8f91bd13a` | HTTP 200, 2442846 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-12-07.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-12-07.zip.CHECKSUM` | 2026-12-14T16:18:38Z | 1 | `00debb0ab999ac704b64c6e72858b9a5b1f9fd7e61bad404ef4cfed0c1ba96ab` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-12-07.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-12-07.zip` | 2026-12-14T16:18:38Z | 86400 | `41ed5e673f1a6c72e28c85128c3a3926e1e3bad50f8566077e9b30eeaed2651f` | HTTP 200, 2400825 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-12-08.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-12-08.zip.CHECKSUM` | 2026-12-14T16:18:39Z | 1 | `62c3b590b157f9d608268e5d32eff355eb253f9d22b4851408031e6a6b039867` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-12-08.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-12-08.zip` | 2026-12-14T16:18:39Z | 86400 | `71533ca5825b9f15d7c8d64ba2ff05611339b6a657a425d4f5455e27bb036a52` | HTTP 200, 2141150 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-12-09.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-12-09.zip.CHECKSUM` | 2026-12-14T16:18:40Z | 1 | `34f6d6753f0bf7d05463fb60848ee0c7c6d281a7c7e00bd707c13464dfae89c9` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-12-09.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-12-09.zip` | 2026-12-14T16:18:40Z | 86400 | `9376f7a0eda2e64d85b35a192c69901fc6db153d25667d4ca32ab8610c1637b1` | HTTP 200, 2279230 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-12-10.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-12-10.zip.CHECKSUM` | 2026-12-14T16:18:41Z | 1 | `c2434ecbdfda72c401a85bfa553181a8de0d04ea202cf442dc638e616fa539c5` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-12-10.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-12-10.zip` | 2026-12-14T16:18:42Z | 86400 | `c2391c715d9fd09a4692bebb6fb157e122220d3592324bfdccb868ccc31a262e` | HTTP 200, 2084618 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-12-11.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-12-11.zip.CHECKSUM` | 2026-12-14T16:18:42Z | 1 | `98bb860cc24a69c4aef9dfaa70c50b0bec9ef0eec2ac8e47a00a71dbcad2b0bb` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-12-11.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-12-11.zip` | 2026-12-14T16:18:43Z | 86400 | `c8bbb665e9ce9ad714269ac947de3496f3573ff7e0c95774c00abc9980902f1b` | HTTP 200, 2025213 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-12-12.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-12-12.zip.CHECKSUM` | 2026-12-14T16:18:43Z | 1 | `cebe86860246f797ebc058eadd2469496d5520fc56920cf31424e57f0e822ff1` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-12-12.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-12-12.zip` | 2026-12-14T16:18:43Z | 86400 | `0b323b814d7ab1fbb1bfd1365b9e4d0c760e7303ebc8e39c071c4d18dc01285f` | HTTP 200, 1590056 B, SHA-256 일치, 결측·중복·역순 각 0 |
| ETHUSDT-1s-2026-12-13.zip.CHECKSUM | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-12-13.zip.CHECKSUM` | 2026-12-14T16:18:44Z | 1 | `5fd5b8b06e44cae449a3de03c0d0e4aa817bb8704bc9793c6b696afc88cc8676` | HTTP 200, 91 B, ZIP 파일명 확인 |
| ETHUSDT-1s-2026-12-13.zip | `GET https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-12-13.zip` | 2026-12-14T16:18:44Z | 86400 | `a90c316e577c2fd150cecf6938dbbac8dced1b95e9587a9ef68a2f664920a8bb` | HTTP 200, 1665029 B, SHA-256 일치, 결측·중복·역순 각 0 |

## G2 분석 환경

| 파일 | 요청 | 수집 시각 (UTC) | 행 수 | SHA-256 | 비고 |
|---|---|---|---:|---|---|
| pyarrow-21.0.0-cp39-cp39-macosx_12_0_x86_64.whl | `GET https://files.pythonhosted.org/packages/1f/c2/7a860931420d73985e2f340f06516b21740c15b28d24a0e99a900bb27d2b/pyarrow-21.0.0-cp39-cp39-macosx_12_0_x86_64.whl` | 2026-12-14T16:33:57Z | 해당 없음 | `203003786c9fd253ebcafa44b03c06983c9c8d06c3145e37f1b76a1f317aeae1` | HTTP 200, 32676896 B, venv wheel |

## G2 Xatu

`data/raw/xatu/` 아래의 상대 경로다. UTC 시각은 수신 완료 기준이고 SHA-256은 응답 본문의 원본 바이트 기준이다. 일별 파일은 Parquet 메타데이터의 전체 행 수를 센다. 부분 요청은 Range와 조각별 용도를 별도로 표시한다. HEAD는 본문이 없어 [G2 보고서](../reports/g2-coverage.md)에 기록한다.

| 파일 | 요청 | 수집 시각 (UTC) | 행 수 | SHA-256 | 상태·크기·검사 |
|---|---|---|---:|---|---|
| `canonical_beacon_block/2026-11-06.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_beacon_block/2026/11/6.parquet` | 2026-12-14T16:35:06Z | 7175 | `c3a21a3fa357aba5f02d502349c42bce8075f8a9bc2eccd55ef060ed3cb4d508` | HTTP 200, 1925964 B, 56열 |
| `mev_relay_proposer_payload_delivered/2026-11-06.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/mev_relay_proposer_payload_delivered/2026/11/6.parquet` | 2026-12-14T16:35:14Z | 55168 | `7d2d47c32da72ce881c353f36029d27159fba102fe9485398e74303f22a85fa4` | HTTP 200, 1544519 B, 37열 |
| `canonical_beacon_block/2026-11-13.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_beacon_block/2026/11/13.parquet` | 2026-12-14T16:35:14Z | 7183 | `45d8002d70421be1c9d12e350f942a75621c0323f2ac5646edbfd1b2e94260c3` | HTTP 200, 1925523 B, 56열 |
| `mev_relay_proposer_payload_delivered/2026-11-13.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/mev_relay_proposer_payload_delivered/2026/11/13.parquet` | 2026-12-14T16:35:15Z | 56641 | `4aae5ca403e6c4836ee6807ec878ab34def7c7758bee682885a24dde74e22d3f` | HTTP 200, 1604050 B, 37열 |
| `canonical_beacon_block/2026-11-20.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_beacon_block/2026/11/20.parquet` | 2026-12-14T16:35:16Z | 7172 | `8355016f45dbc16146258647e508b4b065b47c278d462e1cc16d49965fbcf8b0` | HTTP 200, 1924085 B, 56열 |
| `mev_relay_proposer_payload_delivered/2026-11-20.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/mev_relay_proposer_payload_delivered/2026/11/20.parquet` | 2026-12-14T16:35:17Z | 60790 | `edbd530b88179d79ad216ec1a8d252e131448a6fa12531a6b927dd48d180ab02` | HTTP 200, 1591331 B, 37열 |
| `canonical_beacon_block/2026-11-27.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_beacon_block/2026/11/27.parquet` | 2026-12-14T16:35:18Z | 7176 | `c537a250cc57cf0cd9bc7ce5a0f2eba70e6a6ec540f937638f1e1b33ff5ec9ff` | HTTP 200, 1924408 B, 56열 |
| `mev_relay_proposer_payload_delivered/2026-11-27.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/mev_relay_proposer_payload_delivered/2026/11/27.parquet` | 2026-12-14T16:35:19Z | 58932 | `f98564786d8b94059e003c6b7d6b65b7fc366175267f4cc5ce1c46c0345e7e4f` | HTTP 200, 1565104 B, 37열 |
| `headers/15598742.json` | `GET https://ethereum-beacon-api.publicnode.com/eth/v1/beacon/headers/15598742` | 2026-12-14T16:36:59Z | 1 | `5e012932a495368b08a8e5c19c5f5260db574753639579836acd2807c32dbbef` | HTTP 200, 671 B, finalized, canonical, root 일치 |
| `headers/15649142.json` | `GET https://ethereum-beacon-api.publicnode.com/eth/v1/beacon/headers/15649142` | 2026-12-14T16:36:59Z | 1 | `851475b7008761fcb1522709c2c18ede2fba078a21f39bf424b7a756c62156a4` | HTTP 200, 672 B, finalized, canonical, root 일치 |
| `headers/15699542.json` | `GET https://ethereum-beacon-api.publicnode.com/eth/v1/beacon/headers/15699542` | 2026-12-14T16:37:00Z | 1 | `606c819dd6592c5ee0c2cc0e09f86fb70e8ab57658f978f583364d5c6be0123c` | HTTP 200, 672 B, finalized, canonical, root 일치 |
| `headers/15749942.json` | `GET https://ethereum-beacon-api.publicnode.com/eth/v1/beacon/headers/15749942` | 2026-12-14T16:37:01Z | 1 | `ec14b38d702c30c01311989a29e184dc499607b54c3e94cae0079ae20098204e` | HTTP 200, 672 B, finalized, canonical, root 일치 |
| `canonical_beacon_block/2026-12-04.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_beacon_block/2026/12/4.parquet` | 2026-12-14T16:38:05Z | 7175 | `0950a00938ded137bb25e79e12c2a3392a05abced785b7e22a921539e5889a72` | HTTP 200, 1925742 B, 56열 |
| `mev_relay_proposer_payload_delivered/2026-12-04.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/mev_relay_proposer_payload_delivered/2026/12/4.parquet` | 2026-12-14T16:38:07Z | 54287 | `a217859ab307205c5e8bfe7ac6b3423c13832520149a3d2d15b4c27ede54cdb4` | HTTP 200, 1667492 B, 38열 |
| `headers/15800342.json` | `GET https://ethereum-beacon-api.publicnode.com/eth/v1/beacon/headers/15800342` | 2026-12-14T16:38:09Z | 1 | `d4f50a42bb9f64864a44296baff18cb0124a62566cd80f4c60c229eb3fd7b1cf` | HTTP 200, 672 B, finalized, canonical, root 일치 |
| `sample/canonical_execution_transaction/26358000.footer` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_transaction/1000/26358000.parquet Range: bytes=65315679-65381214` | 2026-12-14T16:39:30Z | 해당 없음 | `cb544352d9b15083a2251acb052395be7a1f695c2407a2baa038fc37dfd7ae5e` | HTTP 206, 65536 B, footer, 원본 287457행 |
| `sample/canonical_execution_transaction/26358000.block_number` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_transaction/1000/26358000.parquet Range: bytes=380-4662` | 2026-12-14T16:39:31Z | 287457 | `11ce40834c8c68ae0218eca10d84459061facb83ed234c4e64d1e2087e9d2690` | HTTP 206, 4283 B, row group 0, block_number |
| `sample/canonical_execution_traces/26358000.footer` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_traces/1000/26358000.parquet Range: bytes=155778028-155843563` | 2026-12-14T16:39:32Z | 해당 없음 | `643d03671f9bc0bb3b9ab6040ab5a029ebcc77898e86173f956ddc9a79937d94` | HTTP 206, 65536 B, footer, 원본 2191597행 |
| `sample/canonical_execution_traces/26358000.block_number` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_traces/1000/26358000.parquet Range: bytes=218-1607` | 2026-12-14T16:39:33Z | 628656 | `480beb77135cc579fb16654d0dda9e84e2ecc27ca1bdf57ed62b12ee59ba502a` | HTTP 206, 1390 B, row group 0, block_number |
| `sample/canonical_execution_logs/26358000.footer` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_logs/1000/26358000.parquet Range: bytes=37519082-37584617` | 2026-12-14T16:39:34Z | 해당 없음 | `4022451a7622baff765aae6ad956d295a7ce71f3b1e15fb62c0306fa9086f393` | HTTP 206, 65536 B, footer, 원본 835737행 |
| `sample/canonical_execution_logs/26358000.block_number` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_logs/1000/26358000.parquet Range: bytes=389-5074` | 2026-12-14T16:39:34Z | 835737 | `3b3d0e34634900bd1fe381a480f94afa82d9974f6a517404353c0219234007aa` | HTTP 206, 4686 B, row group 0, block_number |
