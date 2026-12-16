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
## G2 청산 allowlist 검증 자료 (Fable)

원본은 Git에서 제외한 `data/raw/g2-allowlist/`에 보관한다(`sources/`는 공식 주소록·소스 파일, `blockscout/`는 API 응답).
행 수는 텍스트 파일의 줄 수이고, JSON API 응답은 객체 1개로 센다. 사건 구간의 청산 로그는 조회하지 않았다.

| 파일 또는 검사 | 출처 (메서드·URL) | 수집 시각 (UTC) | 행 수 | sha256 | 비고 |
|---|---|---|---|---|---|
| sources/AaveV3Ethereum.sol | `GET https://raw.githubusercontent.com/bgd-labs/aave-address-book/main/src/AaveV3Ethereum.sol` | 2026-12-14T16:33:21Z | 1637 | `ffeba816559cfbfd10e953a98c78028ea815810a16a4df3e8153464ea9170cb9` | HTTP 200, 82226 B |
| sources/AaveV3EthereumLido.sol | `GET https://raw.githubusercontent.com/bgd-labs/aave-address-book/main/src/AaveV3EthereumLido.sol` | 2026-12-14T16:33:21Z | 334 | `19e5b45f0639278ed7cb38d85995ea7ada8fb58def6588714f7248c1862336b8` | HTTP 200, 16874 B |
| sources/AaveV3EthereumEtherFi.sol | `GET https://raw.githubusercontent.com/bgd-labs/aave-address-book/main/src/AaveV3EthereumEtherFi.sol` | 2026-12-14T16:33:22Z | 187 | `1142b946bac2c6680ed4c12b57f647cbb6a840b4858fc8c4184b61d3d2ef29f5` | HTTP 200, 9670 B |
| sources/AaveV2Ethereum.sol | `GET https://raw.githubusercontent.com/bgd-labs/aave-address-book/main/src/AaveV2Ethereum.sol` | 2026-12-14T16:33:22Z | 739 | `472d54fc767440e88fe507fe6b1996566826357fcbe0a3fc4e49543bbfda1269` | HTTP 200, 37839 B |
| sources/spark_Ethereum.sol | `GET https://raw.githubusercontent.com/sparkdotfi/spark-address-registry/master/src/Ethereum.sol` | 2026-12-14T16:33:23Z | 485 | `a2f6997027244a20d8aa5b2a969d109a81c4f106a46ef3b0d292bdd05170ce22` | HTTP 200, 44405 B |
| sources/chainlog.json | `GET https://chainlog.sky.money/api/mainnet/active.json` | 2026-12-14T16:33:24Z | 507 | `6e020d9eda33b40ad6fd7c2439c36659beb509517f88c6b472105b18298899ae` | HTTP 200, 34625 B |
| sources/euler_core.json | `GET https://raw.githubusercontent.com/euler-xyz/euler-interfaces/master/addresses/1/CoreAddresses.json` | 2026-12-14T16:33:24Z | 9 | `6c8d828f8e496a3fb6b0dbafe02dc90d2c214a8f1ba759374cabb200d7fa6422` | HTTP 200, 521 B |
| sources/aave_IPool.sol | `GET https://raw.githubusercontent.com/aave-dao/aave-v3-origin/main/src/contracts/interfaces/IPool.sol` | 2026-12-14T16:33:48Z | 848 | `ee58bacafc0b033adeaf673da3b08130d9f3a9a3eb563f7f19a03240e488eba7` | HTTP 200, 36349 B |
| sources/spark_IPool.sol | `GET https://raw.githubusercontent.com/sparkdotfi/sparklend-v1-core/master/contracts/interfaces/IPool.sol` | 2026-12-14T16:33:49Z | 744 | `49fd5939fcc8e148e0b9a58de929e9a3582b0775a40cb3b2629838ca4f7aa8c9` | HTTP 200, 32887 B |
| sources/aavev2_ILendingPool.sol | `GET https://raw.githubusercontent.com/aave/protocol-v2/master/contracts/interfaces/ILendingPool.sol` | 2026-12-14T16:33:49Z | 410 | `37c69077c0ca06d708395260ad6f45317e12d54aade2ae97b9b0b11266d6ab74` | HTTP 200, 17358 B |
| sources/CometMainInterface.sol | `GET https://raw.githubusercontent.com/compound-finance/comet/main/contracts/CometMainInterface.sol` | 2026-12-14T16:33:50Z | 151 | `8dab837c9ef1d3805413b2d5c948d8c1f5b009da4e4f9505795b2a1535ec0d1b` | HTTP 200, 7469 B |
| sources/comet_roots_usdc.json | `GET https://raw.githubusercontent.com/compound-finance/comet/main/deployments/mainnet/usdc/roots.json` | 2026-12-14T16:33:50Z | 29 | `689cf0e940bfdc440eba854201d8ed738be5a442802ee5723a05a4b2d16f6c57` | HTTP 200, 2003 B |
| sources/comet_roots_usds.json | `GET https://raw.githubusercontent.com/compound-finance/comet/main/deployments/mainnet/usds/roots.json` | 2026-12-14T16:33:50Z | 6 | `a6964f5b9b1869cea0a7d41379df9d20366ad02004fb38b51427650e33beec21` | HTTP 200, 306 B |
| sources/comet_roots_usdt.json | `GET https://raw.githubusercontent.com/compound-finance/comet/main/deployments/mainnet/usdt/roots.json` | 2026-12-14T16:33:51Z | 6 | `f9bdf169737ca52454101128f6f637779e89564ef78b0ac8b7384cf4494c3dde` | HTTP 200, 306 B |
| sources/comet_roots_wbtc.json | `GET https://raw.githubusercontent.com/compound-finance/comet/main/deployments/mainnet/wbtc/roots.json` | 2026-12-14T16:33:51Z | 7 | `d57988e6bcd6c638c7f7fa47389ddde20ee6d88434ba17d23363f2e64fa08fd4` | HTTP 200, 360 B |
| sources/comet_roots_weth.json | `GET https://raw.githubusercontent.com/compound-finance/comet/main/deployments/mainnet/weth/roots.json` | 2026-12-14T16:33:51Z | 5 | `9ddf2ad2ad3b50683aa4f5017eaf26f50f257f7b9fa80d27da892585a8a1e5d6` | HTTP 200, 248 B |
| sources/comet_roots_wsteth.json | `GET https://raw.githubusercontent.com/compound-finance/comet/main/deployments/mainnet/wsteth/roots.json` | 2026-12-14T16:33:52Z | 5 | `96feabf84423687a0b50ceaf29c2ecd2d3dc80972906110bb89e57d748569631` | HTTP 200, 248 B |
| sources/morpho_EventsLib.sol | `GET https://raw.githubusercontent.com/morpho-org/morpho-blue/main/src/libraries/EventsLib.sol` | 2026-12-14T16:33:52Z | 150 | `8e53577ef3367eb2a9fdf97b0ba32179ae00339eaeaa905973760e7222f0126b` | HTTP 200, 6220 B |
| sources/euler_Events.sol | `GET https://raw.githubusercontent.com/euler-xyz/euler-vault-kit/master/src/EVault/shared/Events.sol` | 2026-12-14T16:33:52Z | 127 | `528b56bea6834cd1ac6b8266bd9984b071094247da65ef701757b6632555719d` | HTTP 200, 5530 B |
| sources/euler_GenericFactory.sol | `GET https://raw.githubusercontent.com/euler-xyz/euler-vault-kit/master/src/GenericFactory/GenericFactory.sol` | 2026-12-14T16:33:53Z | 208 | `fb2f048598dcec7053fae385c2a5deebc50a167d2d51cbdd48a9a9da0ba2f349` | HTTP 200, 8348 B |
| sources/dss_dog.sol | `GET https://raw.githubusercontent.com/makerdao/dss/master/src/dog.sol` | 2026-12-14T16:33:53Z | 249 | `274f7c5df8a13e535b496236436ebf726228fbe9285d94c542e2c9d2a78671de` | HTTP 200, 9029 B |
| sources/dss_clip.sol | `GET https://raw.githubusercontent.com/makerdao/dss/master/src/clip.sol` | 2026-12-14T16:33:53Z | 473 | `1ea897fc0e8e0964a2e5098716d86fdcd93d11e0b2e4f65998eb1b7650d167de` | HTTP 200, 17250 B |
| sources/LockstakeClipper.sol | `GET https://raw.githubusercontent.com/sky-ecosystem/lockstake/master/src/LockstakeClipper.sol` | 2026-12-14T16:33:54Z | 516 | `b8cb7253621cbc7a77141dd437355b27db28f95e68b989bf8c2f9261c06ae292` | HTTP 200, 20087 B |
| sources/AaveV3EthereumHorizon.sol | `GET https://raw.githubusercontent.com/bgd-labs/aave-address-book/main/src/AaveV3EthereumHorizon.sol` | 2026-12-14T16:34:01Z | 367 | `ecc1934e08e4fe66d39b188cb797aa1b10bce1924e9097cb9c2240fdbb192678` | HTTP 200, 18137 B |
| sources/AaveV4Ethereum.sol | `GET https://raw.githubusercontent.com/bgd-labs/aave-address-book/main/src/AaveV4Ethereum.sol` | 2026-12-14T16:34:02Z | 1078 | `71cabc7e80875036487effcca32f083b02eb11b3fe3283d9cec7749fdbe8ea76` | HTTP 200, 57782 B |
| sources/AaveV4.sol | `GET https://raw.githubusercontent.com/bgd-labs/aave-address-book/main/src/AaveV4.sol` | 2026-12-14T16:34:02Z | 26 | `d62b3026fbaf185d04a67d3cbbbfef949cb78c2255154639886266780a6cf0e8` | HTTP 200, 1547 B |
| sources/AaveV4EthereumSentoraCurated.sol | `GET https://raw.githubusercontent.com/bgd-labs/aave-address-book/main/src/AaveV4EthereumSentoraCurated.sol` | 2026-12-14T16:34:02Z | 280 | `4201c99ce1d211fa8de946b29664dc1f1485b96d3e756400a3f627821773e01c` | HTTP 200, 14128 B |
| sources/AaveV4Arc.sol | `GET https://raw.githubusercontent.com/bgd-labs/aave-address-book/main/src/AaveV4Arc.sol` | 2026-12-14T16:34:03Z | 225 | `d3e045c2486a25b3497dbfa0a139420c49c2f8b94716b2a9048643ec1d46c10c` | HTTP 200, 11421 B |
| sources/llama_protocols.json | `GET https://api.llama.fi/protocols` | 2026-12-14T16:34:25Z | 1 | `996ca9afc20bae62b8b4f7e14175205a595a9d58517db758e0cc16da374d0ee6` | HTTP 200, 9880833 B |
| sources/spark_SparkLend.sol | `GET https://raw.githubusercontent.com/sparkdotfi/spark-address-registry/master/src/SparkLend.sol` | 2026-12-14T16:34:36Z | 155 | `3b33b7cd9c71f51652309cbc2777d0b5dffcd1f89b6b0cbd14f80c73994d63bb` | HTTP 200, 11841 B |
| sources/morpho_sdk_addresses.ts | `GET https://raw.githubusercontent.com/morpho-org/sdks/main/packages/blue-sdk/src/addresses.ts` | 2026-12-14T16:34:36Z | 29 | `85315f757a0be4204acd2b2f33a361313d4ee0b07f80904eb16906df87a69606` | HTTP 200, 706 B |
| sources/aavev4_ISpoke.sol | `GET https://raw.githubusercontent.com/aave/aave-v4/main/src/spoke/interfaces/ISpoke.sol` | 2026-12-14T16:34:37Z | 787 | `c5ad0f57edfa767a2308ebbc6c1498b6e06edbf866b37a9b947bac9d3ab29118` | HTTP 200, 38717 B |
| sources/aavev4_IHubBase.sol | `GET https://raw.githubusercontent.com/aave/aave-v4/main/src/hub/interfaces/IHubBase.sol` | 2026-12-14T16:35:09Z | 336 | `0fe4842c6956a16638b910e6719519bc000cd6eae1c56b6297b20337e1f531d9` | HTTP 200, 17133 B |
| sources/morpho_docs_addresses.html | `GET https://docs.morpho.org/get-started/resources/addresses/` | 2026-12-14T16:35:11Z | 25 | `6f7f73963d553f1ea7b8d56f9b0da9ba2fad5460c77669a50da514c1661b2afc` | HTTP 200, 2762224 B |
| sources/midnight_EventsLib.sol | `GET https://raw.githubusercontent.com/morpho-org/midnight/main/src/libraries/EventsLib.sol` | 2026-12-14T16:43:09Z | 36 | `b6aef134c1498d9a2f3b80b25992798c5660eec370d9a7946e38e3fe91973c61` | HTTP 200, 3155 B |
| sources/preliq_EventsLib.sol | `GET https://raw.githubusercontent.com/morpho-org/pre-liquidation/main/src/libraries/EventsLib.sol` | 2026-12-14T16:47:57Z | 23 | `2beeb9aa7456a6df1ce43c8e670ef4b599d4dd99688ce2f0373a672ec5f902ce` | HTTP 200, 793 B |
| sources/preliq_README.md | `GET https://raw.githubusercontent.com/morpho-org/pre-liquidation/main/README.md` | 2026-12-14T16:48:10Z | 104 | `bfb87e497f4dcc6218117ffdcd476bc1bb70119c4706a0990d64a983a8990bc7` | HTTP 200, 6021 B |
| sources/morpho_ts_addresses.ts | `GET https://raw.githubusercontent.com/morpho-org/sdks/main/packages/morpho-ts/src/addresses.ts` | 2026-12-14T16:48:16Z | 2591 | `17fb5505547b402a04abb7e0ff4ad1d6a237db4d2c96711915a2184b7981d082` | HTTP 200, 119184 B |
| blockscout/7a94675be5a988f5743f6a3d.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x87870Bca3F3fD6335C3F4ce8392D69350B4fA4E2` | 2026-12-14T16:36:11Z | 1 | `7526d9ed34e6bac8e01f698f120031c242a0d75e12b15bc865e3383d22569385` | HTTP 200, 25508 B, 컨트랙트 ABI |
| blockscout/2382d6fe2cdd8a44dee45be5.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x4295Fe69b3e978Eb511e4558B4407AD871612fCb` | 2026-12-14T16:36:14Z | 1 | `2394634a0440b3ceb1644a19b466f135d53f3dff7ffd817124526a692ae86557` | HTTP 200, 483188 B, 컨트랙트 ABI |
| blockscout/c2a75ec507f1cca7cdd50a0f.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x4e033931ad43597d96D6bcc25c280717730B58B1` | 2026-12-14T16:36:21Z | 1 | `bf2bde11fa1a06bb2ff8581e074650c4cce131768b951e0498dd8500572e1406` | HTTP 200, 82577 B, 컨트랙트 ABI |
| blockscout/3e6e377c175ff7e53255df32.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x13Fa6017A1d0479ad3117e7E80B785Cc1372D0F3` | 2026-12-14T16:36:23Z | 1 | `6d6bff522fee870013653fa0d949cd7be16921829897eb78a8c7f01fd6a938b5` | HTTP 200, 483188 B, 컨트랙트 ABI |
| blockscout/a0c2029fff85834621da98c1.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x0AA97c284e98396202b6A04024F5E2c65026F3c0` | 2026-12-14T16:36:30Z | 1 | `dc5f87094bca92a1ea58b22cfdbac1b271636c3cf0ea0054801ad0dee43e0f2f` | HTTP 200, 82577 B, 컨트랙트 ABI |
| blockscout/6da8f0493a7118102e162c09.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x0F3bCeb6b3b2dfb7f0ac58fCbF6DaDd23cf34244` | 2026-12-14T16:36:38Z | 1 | `e79b084c3dccbb9e349b888ae06c49a47f73d774d32b0cba7201a972f6b641f7` | HTTP 200, 468252 B, 컨트랙트 ABI |
| blockscout/d669e99100d3ac0b22cd5985.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0xAe05Cd22df81871bc7cC2a04BeCfb516bFe332C8` | 2026-12-14T16:36:47Z | 1 | `1a7f380a0352c0fb8d8fd19eddb607f97fe124b57d2be6d8d57f993c0b582ff9` | HTTP 200, 31915 B, 컨트랙트 ABI |
| blockscout/d604e05d4ed22aac007a14c1.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0xcD8B9aC3B72E81fD8A0c9a0dBba583597E48A23a` | 2026-12-14T16:36:53Z | 1 | `be1e6a7af47a522129dbf45b3aaab39c353040c3a000bd6586a294c2c5cc8749` | HTTP 200, 463044 B, 컨트랙트 ABI |
| blockscout/dfd2c5972ee52be16596a0d5.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0xC13e21B648A5Ee794902342038FF3aDAB66BE987` | 2026-12-14T16:36:58Z | 1 | `6820107712e00a8f9042942dfbec13cdc690b9316363b04f8e01bece28889a98` | HTTP 200, 28316 B, 컨트랙트 ABI |
| blockscout/48fda82149ec16f819642faa.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x5aE329203E00f76891094DcfedD5Aca082a50e1b` | 2026-12-14T16:37:00Z | 1 | `b89e5d5a689a465a4b02c5f64945cfa86fd2c1b6cdd57ca19c5c42ee0bc3f741` | HTTP 200, 451094 B, 컨트랙트 ABI |
| blockscout/ffe6ee76f366225f013cb1b6.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x7d2768dE32b0b80b7a3454c06BdAc94A69DDc7A9` | 2026-12-14T16:37:21Z | 1 | `71a371fe84e79e4a152b45aa9cc1e421944632e461a43453961400c3b782a894` | HTTP 200, 22231 B, 컨트랙트 ABI |
| blockscout/fa1c84c94cefaa5306c4c407.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x02D84abD89Ee9DB409572f19B6e1596c301F3c81` | 2026-12-14T16:37:29Z | 1 | `5c5812afd8033a61aff481c98d1c314e3dc5d0b9962b5f601b6882bae7db576d` | HTTP 200, 270394 B, 컨트랙트 ABI |
| blockscout/6afac3fae7ea88e83fc31e1d.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0xBBBBBbbBBb9cC5e90e3b3Af64bdAF62C37EEFFCb` | 2026-12-14T16:37:31Z | 1 | `ae665d7e787a96cd31a7ad87dc6f523869a4385dc2fa32b1d590d65a84cf6410` | HTTP 200, 143437 B, 컨트랙트 ABI |
| blockscout/68fce5bc4f8bb95ab89381e0.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x29a56a1b8214D9Cf7c5561811750D5cBDb45CC8e` | 2026-12-14T16:37:33Z | 1 | `df48d3a2457acde574cb62fb083b010ec1934397f6bc74075e8bb145e68bd8a8` | HTTP 200, 43024 B, 컨트랙트 ABI |
| blockscout/2079e84d7e0ce1a164e8ddb4.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x8Ff1C814719096b61aBf00Bb46EAd0c9A529Dd7D` | 2026-12-14T16:37:36Z | 1 | `1d0bba23d7b8dec62085ab844a8e948d664f6985a40a9a8cd9bc35744993e395` | HTTP 200, 382385 B, 컨트랙트 ABI |
| blockscout/279957f445d31e9c964355c6.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x135954d155898D42C90D2a57824C690e0c7BEf1B` | 2026-12-14T16:37:39Z | 1 | `b7b65968f2db33959945c92c8064141700e90a8088edd72d63d8aef7b9295e1e` | HTTP 200, 48342 B, 컨트랙트 ABI |
| blockscout/3bd15c66ef73245cb0979639.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0xc3d688B66703497DAA19211EEdff47f25384cdc3` | 2026-12-14T16:37:42Z | 1 | `97b197c46caabbe41c77f3e413bb10118815fb6f5e7fa0ec034ba8553d8f2e36` | HTTP 200, 43608 B, 컨트랙트 ABI |
| blockscout/34311f359c7bfeca58e31b45.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x0B07565A8ef48170e15918b251EbD95109B23255` | 2026-12-14T16:37:46Z | 1 | `fa769f0900f8db87fe330e4b0d10fe28c8a807c9c41d4ba08bd7c813655ae0a3` | HTTP 200, 738240 B, 컨트랙트 ABI |
| blockscout/a61b44487cfda2529ed54994.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x3Afdc9BCA9213A35503b077a6072F3D0d5AB0840` | 2026-12-14T16:37:51Z | 1 | `14e842b501c3ac3d0c34de3857cc797cf1aab6dc0c1c5695acc05138ae606d79` | HTTP 200, 44137 B, 컨트랙트 ABI |
| blockscout/fb30345c2388859a335caee4.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0xd8E843ABa728b375Acc45E47d08F1879bF7B80B9` | 2026-12-14T16:37:52Z | 1 | `4f74a8db98152e901f0f91fef48a10aed67499aa3b417bb89a02c4786332d70d` | HTTP 200, 741426 B, 컨트랙트 ABI |
| blockscout/be64447ff61eaac9c49552ff.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0xA17581A9E3356d9A858b789D68B4d866e593aE94` | 2026-12-14T16:37:58Z | 1 | `bdc33406d0ed2aaaf549a3e2ea17201baee86eb77f879ae9d264b294ad15e48f` | HTTP 200, 43952 B, 컨트랙트 ABI |
| blockscout/a0f6bb6f7f01679b9de9263f.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x2a0c96f742DBe81BAb9B13628f7F070fF1a5C8f9` | 2026-12-14T16:38:21Z | 1 | `b60f2bd3699b6f19ab15c0317fc8b89b403354d72a4d5c370f9d73bd3139efa9` | HTTP 200, 742548 B, 컨트랙트 ABI |
| blockscout/0071f9d5a419b33de177ef48.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x3D0bb1ccaB520A66e607822fC55BC921738fAFE3` | 2026-12-14T16:38:24Z | 1 | `f8088f204e0c121e1f88e25150d833900a312ee4e9600205fb9e7b2947ed0db5` | HTTP 200, 44137 B, 컨트랙트 ABI |
| blockscout/1f9de8a497f634c9be283be0.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x4881f67B54944f0f6ce11409C0A911d4fE6A23f9` | 2026-12-14T16:38:27Z | 1 | `a4e8b2788af521475727069788f8597a2955d320c6388d5b5392aa22aea892a0` | HTTP 200, 184334 B, 컨트랙트 ABI |
| blockscout/dd9b1db72b403c6030dd8280.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x5D409e56D886231aDAf00c8775665AD0f9897b56` | 2026-12-14T16:38:56Z | 1 | `5d1c9d2b2029b52d347cd11763088f04bad6f8637020792cc78fe513ea54995d` | HTTP 200, 44137 B, 컨트랙트 ABI |
| blockscout/a737e64c3877e1591e9ef37f.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x9f12A1E87987941Daa709297317fC33052Fe1830` | 2026-12-14T16:38:58Z | 1 | `0f5b8c4df53b0a3a2fc2cfce14d593fdbecc729d49232501cd795a640e0d6d79` | HTTP 200, 185678 B, 컨트랙트 ABI |
| blockscout/36f506eed0b86dda4f13431e.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0xe85Dc543813B8c2CFEaAc371517b925a166a9293` | 2026-12-14T16:38:59Z | 1 | `729ce3265ddbc471f49b8cb9ef238ecb4a6c1000524cef90dea2a55da70cb423` | HTTP 200, 44069 B, 컨트랙트 ABI |
| blockscout/6a2c9d742e35ca91e20130e6.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0xB7f86b94E5C302E66FaFD5b61B909A9ddd573ed6` | 2026-12-14T16:39:01Z | 1 | `775a36cf5f5f9a04dbc68ab781b53083702c3bf063c9bd6953a67695b1c82549` | HTTP 200, 189536 B, 컨트랙트 ABI |
| blockscout/4677e805b6ab31aaaead040f.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x832Dd5f17B30078a5E46Fdb8130A68cBc4a74dC0` | 2026-12-14T16:39:06Z | 1 | `4b826d93841fe3bbbaca26469a53eca49d5237cfae662fa3eda91f08e9b9fad0` | HTTP 200, 89258 B, 컨트랙트 ABI |
| blockscout/eb1b5f6df76f2a751505f5bf.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x9daCc11dcD0aa13386D295eAeeBBd38130897E6f` | 2026-12-14T16:39:07Z | 1 | `e01b876c601c7326c4df40d637dc47c865be9f26cbdbde28b91ac3c82931f7a3` | HTTP 200, 89263 B, 컨트랙트 ABI |
| blockscout/354daec8e4035732ebf63ddd.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0xc67963a226eddd77B91aD8c421630A1b0AdFF270` | 2026-12-14T16:39:14Z | 1 | `f1a8b2355c828053233ebc633b699db5d5ed0142f1c20f57b2e0cb24f5885820` | HTTP 200, 89309 B, 컨트랙트 ABI |
| blockscout/d2681d3f323c2821d5b79327.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x71eb894330e8a4b96b8d6056962e7F116F50e06F` | 2026-12-14T16:39:15Z | 1 | `54d7f183c213a7a536f8d4652bb086bf47d0ac638b65e41fb73ebb766a68a0f2` | HTTP 200, 89309 B, 컨트랙트 ABI |
| blockscout/f2656c62c006325cd8e8c67f.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0xc2b12567523e3f3CBd9931492b91fe65b240bc47` | 2026-12-14T16:39:18Z | 1 | `6c8aa2a8427a6c56f48c8b042cb0b91ff3b3c38e9cb8c4c8edf536b015751166` | HTTP 200, 89309 B, 컨트랙트 ABI |
| blockscout/d97e8f894fc0e142baae7bf7.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x0227b54AdbFAEec5f1eD1dFa11f54dcff9076e2C` | 2026-12-14T16:39:21Z | 1 | `cfb183279645b2013b1608261594bf6b79778c7f1fcebced05d9eca4fa5f45d2` | HTTP 200, 89309 B, 컨트랙트 ABI |
| blockscout/caa108f57f12f16471a02b10.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x3D22e6f643e2F4c563fD9db22b229Cbb0Cd570fb` | 2026-12-14T16:39:26Z | 1 | `aeb481742c37d9b5b868d41f4d8b2e07e07db670b02505316c718112617a222d` | HTTP 200, 89309 B, 컨트랙트 ABI |
| blockscout/e8b77b1b4e89323f6ee95c7a.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0xdc90d461E148552387f3aB3EBEE0Bdc58Aa16375` | 2026-12-14T16:39:28Z | 1 | `3731a1088056ee86ebec7ac10cb367e8f00257343a7d0149b2aaf859cbda70a0` | HTTP 200, 89309 B, 컨트랙트 ABI |
| blockscout/d00a4bbc329676c5ad3d12a1.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x006Aa3eB5E666D8E006aa647D4afAB212555Ddea` | 2026-12-14T16:39:31Z | 1 | `a1a1000634fdae7a1586075f4114708687b2a36f8b673becd681241c171433ab` | HTTP 200, 89213 B, 컨트랙트 ABI |
| blockscout/d41a996eba7918f7370f112c.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0xF5C8176E1eB0915359E46DEd16E52C071Bb435c0` | 2026-12-14T16:39:38Z | 1 | `2170b37b00c842da8a1f0a673c65d4f22d3fce19e96f2d869fda1e5c32a65019` | HTTP 200, 89213 B, 컨트랙트 ABI |
| blockscout/2ab1e0a6917f1415716de8af.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x2Bb690931407DCA7ecE84753EA931ffd304f0F38` | 2026-12-14T16:39:51Z | 1 | `c4ffe54f4574f42c8641d7d19322db548509078fc8a2c422a64b9c8fadeb3ca4` | HTTP 200, 89213 B, 컨트랙트 ABI |
| blockscout/f96f0608df0f56430381d637.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x81C5CDf4817DBf75C7F08B8A1cdaB05c9B3f70F7` | 2026-12-14T16:39:52Z | 1 | `a0dd8d111f259667f4f145d5cd2e4306bd1db6597f9f82fd75ed73954982aa36` | HTTP 200, 89309 B, 컨트랙트 ABI |
| blockscout/165b3da13113343d63ca8a93.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x6AAc067bb903E633A422dE7BE9355E62B3CE0378` | 2026-12-14T16:39:54Z | 1 | `d2284b67921c006c639ee5d6067d8d5d0199754751fd5e9b9d74c8d9c5e54d17` | HTTP 200, 89213 B, 컨트랙트 ABI |
| blockscout/18029f95ee583cb49fabca81.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x3713F83Ee6D138Ce191294C131148176015bC29a` | 2026-12-14T16:39:55Z | 1 | `5862983ab07f4d5ebc3eeef230c49c6f115d8f5b8c1eb6de8d6bda8d30917603` | HTTP 200, 89241 B, 컨트랙트 ABI |
| blockscout/7edb9fbe2bb627e2d3afa2f9.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x834719BEa8da68c46484E001143bDDe29370a6A3` | 2026-12-14T16:39:57Z | 1 | `294a24015a2fdf30d88f4ac1368d7fe267dea581564cefa58c9f3c56be64fae8` | HTTP 200, 89213 B, 컨트랙트 ABI |
| blockscout/3df4445b7806e917d3ca94fc.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x8723b74F598DE2ea49747de5896f9034CC09349e` | 2026-12-14T16:40:41Z | 1 | `bc736c101c7fdf2d1900cd18f1a8c8bccdc0573c77db3ad74c6c4544fe3ad6c1` | HTTP 200, 89213 B, 컨트랙트 ABI |
| blockscout/6eaff7f8b598e2f3a05bd33c.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x9F6981bA5c77211A34B76c6385c0f6FA10414035` | 2026-12-14T16:40:46Z | 1 | `557249fdcbf3a3c4e4ac40f9309fce87d2fcb279daff211970dba28e68cae018` | HTTP 200, 89213 B, 컨트랙트 ABI |
| blockscout/f21a908d8290d902c5deaf74.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x93AE03815BAF1F19d7F18D9116E4b637cc32A131` | 2026-12-14T16:40:47Z | 1 | `067e657d31a342048c670bd9eb00e68d28f97267a8d991cafa473288a643ca92` | HTTP 200, 89309 B, 컨트랙트 ABI |
| blockscout/d8260267a12a2f496a693175.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x2aC4C9b49051275AcB4C43Ec973082388D015D48` | 2026-12-14T16:40:52Z | 1 | `72307ca5136fe3183f45819ac93fc903435dea785ebbdcecf6bf72cf11e6f598` | HTTP 200, 89213 B, 컨트랙트 ABI |
| blockscout/37e9d4718b218c1cd9750be6.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x4fC53a57262B87ABDa61d6d0DB2bE7E9BE68F6b8` | 2026-12-14T16:40:57Z | 1 | `ed033fe9cde82b6f0e682094bd50a928541dddb40e7354fde61d54f124a26bab` | HTTP 200, 89213 B, 컨트랙트 ABI |
| blockscout/b40ee4dea759ff4e4c25e726.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0xb15afaB996904170f87a64Fe42db0b64a6F75d24` | 2026-12-14T16:41:01Z | 1 | `bc4300338ce7bd65613d762d560ec7ee340bc943ed6a9154160d0932729e678e` | HTTP 200, 89213 B, 컨트랙트 ABI |
| blockscout/9f7e320bc513f0837dd43004.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x6aa0520354d1b84e1C6ABFE64a708939529b619e` | 2026-12-14T16:41:03Z | 1 | `cf6cff7fa7a05b2f6aa51b8ca377cc1ada235b1c920085c5d3cec6a93ef8eb22` | HTTP 200, 89213 B, 컨트랙트 ABI |
| blockscout/d6f4ade8c565ff2810c9c51f.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0xb0ece6F5542A4577E2f1Be491A937Ccbbec8479e` | 2026-12-14T16:41:08Z | 1 | `692515cc318b16d50628c5c82079776ae44940a1de892ca9ac60aca6078f3a86` | HTTP 200, 89213 B, 컨트랙트 ABI |
| blockscout/ec68b8a4394fe83eefd7cfc5.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x854b252BA15eaFA4d1609D3B98e00cc10084Ec55` | 2026-12-14T16:41:10Z | 1 | `fd1ded1b0afc883525cd8b67b91e8980fff578618cd89637594d2367e4c41faf` | HTTP 200, 89291 B, 컨트랙트 ABI |
| blockscout/c2241e985cb4919a5352e316.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0xe4B82Be84391b9e7c56a1fC821f47569B364dd4a` | 2026-12-14T16:41:21Z | 1 | `aba3343dd1554da456d20579600107cc2354d6cc8f77d48d37b361e66d4ff167` | HTTP 200, 89241 B, 컨트랙트 ABI |
| blockscout/41840329ff0c0237e3a01b9e.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x046b1A5718da6A226D912cFd306BA19980772908` | 2026-12-14T16:41:22Z | 1 | `1115820ac0c92f1bc4853ea3af2f4e0dabc34d043a2125a1dc0447324729ecc9` | HTTP 200, 89213 B, 컨트랙트 ABI |
| blockscout/fc07002e016b0dffcbf9ad78.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x5590F23358Fe17361d7E4E4f91219145D8cCfCb3` | 2026-12-14T16:41:26Z | 1 | `fad3eadf2dd10f3c77f9f35bb4dc689dddf70f81ea700458207710f071f3dc7d` | HTTP 200, 89213 B, 컨트랙트 ABI |
| blockscout/5a390d40804250f0485b3e18.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x0F6f88f8A4b918584E3539182793a0C276097f44` | 2026-12-14T16:41:29Z | 1 | `bd4f0d7f5100c852eba7faecc1c28b3c2c261bfda0c4f1d3d17055de19efac23` | HTTP 200, 89309 B, 컨트랙트 ABI |
| blockscout/c313b18a1b5ac99a25abdf5d.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0xFC9D6Dd08BEE324A5A8B557d2854B9c36c2AeC5d` | 2026-12-14T16:41:32Z | 1 | `a3a8fa406fbcf7359fffa76d642cfa78f981f594289739236ceb849a5078d027` | HTTP 200, 89213 B, 컨트랙트 ABI |
| blockscout/f004f5d81024f3a939f2aff1.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0xBCb396Cd139D1116BD89562B49b9D1d6c25378B0` | 2026-12-14T16:41:33Z | 1 | `095a40cb8a657348e9b6aa7fbcae6847c9c0dcb3d4e2b2b304361877a8173acb` | HTTP 200, 89291 B, 컨트랙트 ABI |
| blockscout/d5e393838d63e7e19a5ecfe3.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0xa47D68b9dB0A0361284fA04BA40623fcBd1a263E` | 2026-12-14T16:41:45Z | 1 | `383602316188cf9d36e861ac4b73d488d88f4fb60f96827b043e83d7a2da6409` | HTTP 200, 89213 B, 컨트랙트 ABI |
| blockscout/79cb80909864a994e42bffec.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x9B3310708af333f6F379FA42a5d09CBAA10ab309` | 2026-12-14T16:41:46Z | 1 | `1b0b388a96d3007b7f20551b46de03961fec39e9cae568fa1a9847b6a1448f9f` | HTTP 200, 89213 B, 컨트랙트 ABI |
| blockscout/dc57e8126f63a9837ae0d6e7.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0xA85621D35cAf9Cf5C146D2376Ce553D7B78A6239` | 2026-12-14T16:42:02Z | 1 | `a238e9c029e97e25386d220db236a5de52e1aaabfe909473c7ccfd4b9c30b5f6` | HTTP 200, 71268 B, 컨트랙트 ABI |
| blockscout/0aaceba2108ba90edc986591.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x29342F530ed6120BDB219D602DaFD584676293d1` | 2026-12-14T16:42:04Z | 1 | `bfe80ed37d3666c36e9684d481978df7e7ddb3c1a527a2144409110e5494c9b2` | HTTP 200, 89349 B, 컨트랙트 ABI |
| blockscout/fa0763e5b5c07a6934d63565.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x5048c5Cd3102026472f8914557A1FD35c8Dc6c9e` | 2026-12-14T16:42:26Z | 1 | `5d37613584a790242e36ec22cff9ad247c7c7f43ac19e11c9346103595f5324b` | HTTP 200, 89213 B, 컨트랙트 ABI |
| blockscout/66bb7b630ad751874b17e471.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x49A33A28C4C7D9576ab28898F4C9ac7e52EA457A` | 2026-12-14T16:42:28Z | 1 | `da62cd5d006e1f9166857b850f4e681dce53a6424a553b1d94a08fda61b9b175` | HTTP 200, 89388 B, 컨트랙트 ABI |
| blockscout/3c855ea2a58bc7e7f76ad92b.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x471686c42792F93528B000beF54bC10E3aa2045f` | 2026-12-14T16:43:27Z | 1 | `17114df60e7c3b25ce2e1b338d776045fc55aca97d7dcfd4ce29254d5269a557` | HTTP 200, 223086 B, 컨트랙트 ABI |
| blockscout/3c9a0258563793c8c2bdd512.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0xe30663C6f83A06eDeE6273d72274AE24f1084a22` | 2026-12-14T16:43:28Z | 1 | `120a1e6aaf9d7d2a8b060fd60f717b9fd051fd0ac14ee4a3d89028affbbb2c13` | HTTP 200, 89241 B, 컨트랙트 ABI |
| blockscout/25eaefb7a7ed62111ecb5669.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x39F29773Dcb94A32529d0612C6706C49622161D1` | 2026-12-14T16:43:30Z | 1 | `44e3831fc30defffb0c752d1b5410104eba5c230420ab852da2db8df5c046d6d` | HTTP 200, 58251 B, 컨트랙트 ABI |
| blockscout/f9c8f5796a489412ae469684.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0xB55da3d3100C4eBF9De755b6DdC24BF209f6cc06` | 2026-12-14T16:43:32Z | 1 | `6587bf16910b7f863dd03807b7a74a7c5f55590b57dfa5b24ecd7b80c67d241f` | HTTP 200, 89292 B, 컨트랙트 ABI |
| blockscout/8fd8dfdbe0945cd5282f147e.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x1926862F899410BfC19FeFb8A3C69C7Aed22463a` | 2026-12-14T16:43:53Z | 1 | `306c4d3cc520d117525c37fc0b607238b3555befad5e90ae927efde2337dcc83` | HTTP 200, 65225 B, 컨트랙트 ABI |
| blockscout/cf97a57c6dddb158d3d9c4eb.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x3ea60191b7d5990a3544B6Ef79983fD67e85494A` | 2026-12-14T16:43:55Z | 1 | `bf663975909bc8b7ede6f8114e2c84185faaf3abda07a6e7b63293e81bfd15a8` | HTTP 200, 89653 B, 컨트랙트 ABI |
| blockscout/e43ac8bd1ce80800cc8b54db.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x27CA5E525ea473eD52Ea9423CD08cCc081d96a98` | 2026-12-14T16:43:56Z | 1 | `9130268daaee24fbf1372ca5bf0d1c3bca0a3914e4f8ceaf1cd8ca9e2752c59f` | HTTP 200, 89585 B, 컨트랙트 ABI |
| blockscout/1476b460db09aba59a34b8df.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0xd9e758bd239e5d568f44D0A748633f6a8d52CBbb` | 2026-12-14T16:43:58Z | 1 | `0bd91585c521d7cfeb22a65f01915b6d8303f46ac62c41be0984938fab1b8107` | HTTP 200, 89291 B, 컨트랙트 ABI |
| blockscout/9989366452246eb707f592a6.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x836F56750517b1528B5078Cba4Ac4B94fBE4A399` | 2026-12-14T16:43:59Z | 1 | `90a4dcf217ff91095401212658801b837d76283da804048e14a002884633c457` | HTTP 200, 76895 B, 컨트랙트 ABI |
| blockscout/2a55711dfa29e501a99f8342.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x973a023A77420ba610f06b3858aD991Df6d85A08` | 2026-12-14T16:44:00Z | 1 | `4bee77e6057b75448b3681e627e92e15c6f335026a803e36d6808be0dcfaaf19` | HTTP 200, 56263 B, 컨트랙트 ABI |
| blockscout/90f7aac3a649c308ee6de701.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x7a603B734EA48CD02ef38671b6CD3e06573f7450` | 2026-12-14T16:44:02Z | 1 | `26eb96f5942d24c0a826cab519e480b1b66abbc45d0579742334aab070af2059` | HTTP 200, 563904 B, 컨트랙트 ABI |
| blockscout/b8571ef80a3e2f9bdde96c9c.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x58131E79531caB1d52301228d1f7b842F26B9649` | 2026-12-14T16:44:07Z | 1 | `c4851d3e75bc06d76f7808e079b1a126719ad1e847c6683e4d5dd44b18e4432f` | HTTP 200, 56263 B, 컨트랙트 ABI |
| blockscout/c3dae1b33ec2f9eeb918e8d0.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x0dA228131d6a8c685c94d6b73440d6E21a7e7340` | 2026-12-14T16:44:10Z | 1 | `6208847833e4f8a2db956e1f1b0af9c2cae15f74931cb3079bbc63d44c61c84f` | HTTP 200, 563903 B, 컨트랙트 ABI |
| blockscout/0e782c1c800161b318ef2d3a.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0xba1B3D55D249692b669A164024A838309B7508AF` | 2026-12-14T16:44:29Z | 1 | `2a6e9b246d1fc9e2de5e4cb895e726fd60c31a177febc1c3c83c20e566e5c465` | HTTP 200, 56263 B, 컨트랙트 ABI |
| blockscout/71cdc6660472b271a939d00d.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x9711eaA68eB932faacf1555536BfEf3Eee4BdfFA` | 2026-12-14T16:44:31Z | 1 | `08e4136ce15ec006615670efd12c50548a2c8d8545c80f6e8bbcd8f9dd174543` | HTTP 200, 563904 B, 컨트랙트 ABI |
| blockscout/c36271a70f594a7c44084be7.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0xD8B93635b8C6d0fF98CbE90b5988E3F2d1Cd9da1` | 2026-12-14T16:44:33Z | 1 | `f9a674e5d440929854b466d78f68f281bbb4929931d5e96f1a917bc38a4a7647` | HTTP 200, 56263 B, 컨트랙트 ABI |
| blockscout/4cf90571c0bdcd1df63c93ca.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x20dF646124bE8B2067d0EdE32Caf143DF851573F` | 2026-12-14T16:44:36Z | 1 | `8310d7c0b021779862f71ae626f6b8c91ad01c05ef2cdfe95d31625220c15b73` | HTTP 200, 563904 B, 컨트랙트 ABI |
| blockscout/d685bff65cf9dfe50adfd105.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x65407b940966954b23dfA3caA5C0702bB42984DC` | 2026-12-14T16:44:41Z | 1 | `6ab2952416b6cb983a7fd81f23cad2c5b44c9add4195f40988aa8dc22c42aa4d` | HTTP 200, 56263 B, 컨트랙트 ABI |
| blockscout/55635f8a1b58ac2b9dbbe261.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x70ed94A65Df287Dc54184963d7A9EdC83Dd34223` | 2026-12-14T16:44:44Z | 1 | `6dfb48cf86c1bd6032c2cda5789e931f9768ef554ed34d7ce63644bb8e6a2053` | HTTP 200, 563901 B, 컨트랙트 ABI |
| blockscout/b435cedd3bd3ad66bf6b0826.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x7EC68b5695e803e98a21a9A05d744F28b0a7753D` | 2026-12-14T16:44:46Z | 1 | `0158058e4095725703500dd3fb4e73def7c993a757a5cb5112fbe04e016a7b03` | HTTP 200, 56263 B, 컨트랙트 ABI |
| blockscout/d20d38364c845ea2db7031d2.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0xd315ae3d19D8F9701Ba15574339ba192bAAc33C3` | 2026-12-14T16:44:49Z | 1 | `92d6bc747dd57d9e35f44b405468e3107601444bb43ca8847a2acace02b1a45f` | HTTP 200, 563903 B, 컨트랙트 ABI |
| blockscout/8691f6bdccc67a2bc7bf044f.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x94e7A5dCbE816e498b89aB752661904E2F56c485` | 2026-12-14T16:44:51Z | 1 | `0f428a9184fe9af47c224eeed2367776d8410c8bb8fc1bfd7b1bb6a14a9593c2` | HTTP 200, 56263 B, 컨트랙트 ABI |
| blockscout/6f272fb0ff36ed332dd71d51.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0xABd0E26FE17BDe4F1f1187Ed8aA80C274E03D8b5` | 2026-12-14T16:45:44Z | 1 | `2c3e2e8bbf838c1f6ee5847d6a7bacc784135e1e99b3b095532c43fb24d627b0` | HTTP 200, 563903 B, 컨트랙트 ABI |
| blockscout/f6f3a07d3af09dbfddf0cad4.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0xAD75cE6354f87F3135cE10621d385d8D1e2562C2` | 2026-12-14T16:45:46Z | 1 | `8fe455780fbd18a5bb9b7cff550d5ef9e7289f6fcca46aada84bdce70a7ca75c` | HTTP 200, 56500 B, 컨트랙트 ABI |
| blockscout/1d25c1122f64a88c09232867.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x1211D406FfF1446CCE8D2C167623764c5c2Db6e4` | 2026-12-14T16:45:49Z | 1 | `35dd077acc65a2d018b296f6be20f9b5a79e49fabdadf8c1e63d2c2c3b09a672` | HTTP 200, 563828 B, 컨트랙트 ABI |
| blockscout/144ea4f73255f754b082b09e.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x956d8e0A89cfa3744428C4641b5a53B56167a7f9` | 2026-12-14T16:45:52Z | 1 | `c8b6c6e6a57cf18eec7bc899a8af0777542aa5c176c592e74b8e2dbd2503cd47` | HTTP 200, 56263 B, 컨트랙트 ABI |
| blockscout/fb2926aefdbeee44afde5c70.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0xf5c2dEeE8ccB3341449aA020E23FB34A22e7D989` | 2026-12-14T16:45:54Z | 1 | `f20150088d7bbc586537bab95c5fe5f244c476612e0b69664b302e062fc9ecd4` | HTTP 200, 563903 B, 컨트랙트 ABI |
| blockscout/3cf1e530529169f68cc1c74f.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0xbF10BDfE177dE0336aFD7fcCF80A904E15386219` | 2026-12-14T16:45:58Z | 1 | `87417cb8acf568c3884e8d038f7d95023eb6a4bffcae1f09005ed7d6aed5f463` | HTTP 200, 56263 B, 컨트랙트 ABI |
| blockscout/8e784dcd5b83737488010457.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x9DE5a0A5c61A1891946aAf28b0B332dDad2a975D` | 2026-12-14T16:46:02Z | 1 | `767659f34334a957aaca75852bea682eecbded28d30192dab15ab58e7e517d63` | HTTP 200, 563904 B, 컨트랙트 ABI |
| blockscout/5405f9293a3db9eb60e91eef.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x3131FE68C4722e726fe6B2819ED68e514395B9a4` | 2026-12-14T16:46:18Z | 1 | `1ba1c5e479d3c54ca8c059e12cf7946dc38fcabeee5659f589f5dce58cfc3f20` | HTTP 200, 55493 B, 컨트랙트 ABI |
| blockscout/7b674c88085b1e7dfa018f53.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0xcf07444e37d4f53E3D94f95D62315C8f5E8a369d` | 2026-12-14T16:46:22Z | 1 | `11958fa40d1b62151f9104e60e626874e166844c39ae2e3d86ee19ec5ac42fcc` | HTTP 200, 563903 B, 컨트랙트 ABI |
| blockscout/ff8add6364a42c9d0892d420.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0xe1900480ac69f0B296841Cd01cC37546d92F35Cd` | 2026-12-14T16:46:24Z | 1 | `253bfc486ee2a68de986553f1390d574910533cd91f0390752de0d08fc2aeda2` | HTTP 200, 56263 B, 컨트랙트 ABI |
| blockscout/4d9da0758300f41ae4e9d8f3.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0xF5B962FeE67fB810BCdFDc2a39BecAD4Fb1b687A` | 2026-12-14T16:46:27Z | 1 | `bd49e33cec96325e1528d4ca6731c6328dc2511683ccf9648b206f5d2e66a5bc` | HTTP 200, 563903 B, 컨트랙트 ABI |
| blockscout/21452155d9bd1a4d1ea74f4d.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x115aF1C2db26cD8ECa3f29055E4E424AF4edF616` | 2026-12-14T16:46:28Z | 1 | `0ee0bbab8629d59865975ce1503eb51d2a2e6c40cb467640afd8b3039069a50c` | HTTP 200, 56452 B, 컨트랙트 ABI |
| blockscout/c654d19a1d089d5de0c7086d.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x3E2A7AA92D5849D3FAd6Def1D11c379c7218223d` | 2026-12-14T16:47:02Z | 1 | `cbf44e0e258fffeba468a7b57339b088381b9c238db35ef73f208ae68a850627` | HTTP 200, 563780 B, 컨트랙트 ABI |
| blockscout/7f5354ec6145a1e193e3b19d.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x774b9655413c34809c1f1b16b654465A89EBE989` | 2026-12-14T16:47:04Z | 1 | `06ea31fd9df4d2f2717e394da97a3a27a88c9aaa1de83be07d14fe260d73b6ee` | HTTP 200, 56263 B, 컨트랙트 ABI |
| blockscout/9af7873cccacbea2dd4db3e5.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x45AA74FE29E62f4Da87B188e32435F94A7f37B79` | 2026-12-14T16:47:06Z | 1 | `78fee5de402581f327c31464f406e6d354c8e16d8646ba410a9f8fda9f1783e5` | HTTP 200, 563951 B, 컨트랙트 ABI |
| blockscout/5e04c66e40c551e5e35658ee.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x9EbF0C19BF7dFE859820Cc09E846114b53814e52` | 2026-12-14T16:47:08Z | 1 | `46b4a9fb79d719ed868141f68b491597c5f2a41c8f73dc9a2e1c0c6a0d757e2b` | HTTP 200, 56452 B, 컨트랙트 ABI |
| blockscout/d541b03cf233d6b591eee84b.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0xA95178B8E119Eaed1ea34671891e0491FA711418` | 2026-12-14T16:47:26Z | 1 | `a2e8d85118159b57b9e1bf1fc0e82e3d8ed7fc3b8fad803efbf2f8992c55a21e` | HTTP 200, 563780 B, 컨트랙트 ABI |
| blockscout/578b980e70831067db76e4dc.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0xbb97b61Ad6747D337E5805F2d159d275BB1f0828` | 2026-12-14T16:47:28Z | 1 | `bcd863954018277963ef96b0655f2b3ab5703a6fe72b40ee1f5f4d194795779d` | HTTP 200, 56452 B, 컨트랙트 ABI |
| blockscout/37e132f0c63272869d3b36d4.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0xA6A479dFA1431fF3dc14dEc07821164aaC16b5cb` | 2026-12-14T16:47:30Z | 1 | `b6660d3cfceba47c5bde5e8e16e4614c37cc995516f9f10947132461abc782bb` | HTTP 200, 563780 B, 컨트랙트 ABI |
| blockscout/0c0d5902d8c682579da1ae2e.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0xA37e7cdC557f3C7f745FB3F337b6439979662c46` | 2026-12-14T16:47:32Z | 1 | `cbf60265ed3dc31a2261e04e2d539060eebeb78290fef245e877cd40e095cb07` | HTTP 200, 56452 B, 컨트랙트 ABI |
| blockscout/a06a5bf92b95ccfe4d8c6cac.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x7B0fc7aEc23f86375F0d386512801810D919fFB6` | 2026-12-14T16:47:34Z | 1 | `a69f7accf5f312625526f6849f813cef25115d5c2f8f22a0ae0ba4a6ad0d9b55` | HTTP 200, 563780 B, 컨트랙트 ABI |
| blockscout/fa1d3399fa3471a25d7b4536.json | `GET https://eth.blockscout.com/api?module=logs&action=getLogs&fromBlock=0&toBlock=26560184&address=0x29a56a1b8214D9Cf7c5561811750D5cBDb45CC8e&topic0=0x04e664079117e113faa9684bc14aecb41651cbf098b14eda271248c6d0cda57c` | 2026-12-14T16:48:36Z | 1 | `7f72fdc4fe5bdbfd7cc9337df7614eb4fa145e6247520e39899d5aeea4368bd3` | HTTP 200, 767873 B, 팩토리 생성 로그 또는 2025-10-10 서명 확인 로그 |
| blockscout/b6f35b495d71b581a552930f.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x6FF33615e792E35ed1026ea7cACCf42D9BF83476` | 2026-12-14T16:48:39Z | 1 | `01e339798257ca426fffda06370a6f2d136d688c6e08b9afd04a296f718b3d5c` | HTTP 200, 101889 B, 컨트랙트 ABI |
| blockscout/0d0f782441b6e89d6fa98568.json | `GET https://eth.blockscout.com/api?module=logs&action=getLogs&fromBlock=0&toBlock=26560184&address=0x6FF33615e792E35ed1026ea7cACCf42D9BF83476&topic0=0xc36ddf254f2ae7c3a2c82dc525fed9a804cdaf8102b19b3caa5aeda5afcca382` | 2026-12-14T16:48:40Z | 1 | `a81d368a05b629b63a3fdce81429dd71945abea1773f78afb2e0b41f5f25abda` | HTTP 200, 110298 B, 팩토리 생성 로그 또는 2025-10-10 서명 확인 로그 |
| blockscout/328c7626544a363acac3d1e8.json | `GET https://eth.blockscout.com/api/v2/smart-contracts/0x44D302C2aFFca85cb6ED1967E6d433780cCbA19B` | 2026-12-14T16:48:43Z | 1 | `c404902f6032980304b7cbc07c035ff50c85340078de062058126aef98280e45` | HTTP 200, 96261 B, 컨트랙트 ABI |
| blockscout/2e4a23574380a2126b1d8997.json | `GET https://eth.blockscout.com/api?module=logs&action=getLogs&fromBlock=23549900&toBlock=23549999&address=0xBBBBBbbBBb9cC5e90e3b3Af64bdAF62C37EEFFCb&topic0=0xa4946ede45d0c6f06a0f5ce92c9ad3b4751452d2fe0e25010783bcab57a67e41` | 2026-12-14T16:50:07Z | 1 | `6de56812f3861a123e5b400e43ab3fa4e476b7229e5316c9c3091f3c3fd27351` | HTTP 200, 42506 B, 팩토리 생성 로그 또는 2025-10-10 서명 확인 로그 |

## G2 비교군 입찰 일별 원본

경로는 `data/raw/xatu/` 기준이다. [대용량 파일 수집기](../src/g2_bulk.py)가 응답 본문을 파일에 받은 직후 UTC 시각을 기록했다. SHA-256은 원본 파일 전체, 행 수와 말단 열 수는 Parquet 메타데이터 기준이다. 아래는 Q3 주 릴레이 확정 전에 받은 비교일 자료다.

| 파일 | 요청 | 수집 시각 (UTC) | 행 수 | SHA-256 | 상태·크기·검사 |
|---|---|---|---:|---|---|
| `mev_relay_bid_trace/2026-11-06.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/mev_relay_bid_trace/2026/11/6.parquet` | 2026-12-14T17:26:40Z | 99182876 | `be206486863dc25ca291dbb83e845adf2a6b91f6bfea77d14632142543864e9b` | HTTP 200, 1738854454 B, 43열 |
| `mev_relay_bid_trace/2026-11-13.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/mev_relay_bid_trace/2026/11/13.parquet` | 2026-12-14T17:27:44Z | 94977848 | `963ccc19bdd8eae7034e2df091660703abfd29aec89db51afdb9bcd66ff073ff` | HTTP 200, 1651209457 B, 43열 |
| `mev_relay_bid_trace/2026-11-20.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/mev_relay_bid_trace/2026/11/20.parquet` | 2026-12-14T17:28:47Z | 100471866 | `74ae8471fca92a5a82242b4f31702b04cec701b667553bdae43cfc71d7b11733` | HTTP 200, 1788640509 B, 43열 |
| `mev_relay_bid_trace/2026-11-27.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/mev_relay_bid_trace/2026/11/27.parquet` | 2026-12-14T17:29:56Z | 96812445 | `728d55aa37a5a1c806646d7810b1cac8b4bdd74dc71a9f1ab647dbfd212c1443` | HTTP 200, 1822990886 B, 43열 |

## G2 Q3 확정 후 수집

선정 커밋 `dd2f5ee` 후 사건일 입찰, 실행 계층 원본, G0 고정값 대조용 선행일 전달 기록 순으로 받았다. 경로는 `data/raw/xatu/` 기준이며 시각과 해시 및 행·열 수는 비교일 원본과 동일한 방식으로 기록했다. `regression/`은 단위 검산 전용이다.

| 파일 | 요청 | 수집 시각 (UTC) | 행 수 | SHA-256 | 상태·크기·검사 |
|---|---|---|---:|---|---|
| `mev_relay_bid_trace/2026-12-04.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/mev_relay_bid_trace/2026/12/4.parquet` | 2026-12-14T17:32:57Z | 98569061 | `0a48d74d0356806f3a8063f9fbcb0ef18544a4e07961fa38c885b1b3aaafe403` | HTTP 200, 2010497739 B, 44열 |
| `canonical_execution_transaction/26358000.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_transaction/1000/26358000.parquet` | 2026-12-14T17:33:19Z | 287457 | `f640ba586215b9e4f2ffbd57f24737d29da0f3706d973df45f0d2f4f39e2e78a` | HTTP 200, 65381215 B, 21열 |
| `canonical_execution_traces/26358000.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_traces/1000/26358000.parquet` | 2026-12-14T17:33:25Z | 2191597 | `65b3700446265a34f190903b6c63a4d791bd16a03995e5bd81cf54b910d80f2d` | HTTP 200, 155843564 B, 23열 |
| `canonical_execution_logs/26358000.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_logs/1000/26358000.parquet` | 2026-12-14T17:33:27Z | 835737 | `9a00d324ce66989674b0fc86223b7e65fe78c73c083a7a264cbb7c5a76fba284` | HTTP 200, 37584618 B, 14열 |
| `canonical_execution_transaction/26359000.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_transaction/1000/26359000.parquet` | 2026-12-14T17:33:38Z | 256676 | `f39618533e5b796f6e825a5b1074549514f1a6974b467098494037a0bca4eb81` | HTTP 200, 54300868 B, 21열 |
| `canonical_execution_traces/26359000.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_traces/1000/26359000.parquet` | 2026-12-14T17:33:52Z | 2556207 | `898047391d08a521c76e599fe5fbd5cd0602376ef00d5ca5625bbf273a626705` | HTTP 200, 115880627 B, 23열 |
| `canonical_execution_logs/26359000.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_logs/1000/26359000.parquet` | 2026-12-14T17:33:54Z | 1139177 | `d93b637cd8fae66280d66d599e2f6521e55269a84ae6696ca0209642a327e484` | HTTP 200, 45370901 B, 14열 |
| `canonical_execution_transaction/26408000.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_transaction/1000/26408000.parquet` | 2026-12-14T17:34:05Z | 292915 | `4357c95ebb762d6ab960ac0efe8d01fdb9f0fefff5175f2aca8626b3f6fbad7b` | HTTP 200, 65395680 B, 21열 |
| `canonical_execution_traces/26408000.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_traces/1000/26408000.parquet` | 2026-12-14T17:34:16Z | 2259302 | `e451fc32edf4624ac31d4b0fc292a0dd1eb6eae33275fde40271d957bc0b7095` | HTTP 200, 126109046 B, 23열 |
| `canonical_execution_logs/26408000.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_logs/1000/26408000.parquet` | 2026-12-14T17:34:26Z | 941536 | `223e632fa794929826e28ef98e46b9b4a2f3abf4ca8e197b60ad077520d31f87` | HTTP 200, 43049029 B, 14열 |
| `canonical_execution_transaction/26409000.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_transaction/1000/26409000.parquet` | 2026-12-14T17:34:36Z | 249026 | `5edce3e72042cd00682a688b14871ac06d6d63799ffa05c9e13d047bb3f5f729` | HTTP 200, 75182726 B, 21열 |
| `canonical_execution_traces/26409000.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_traces/1000/26409000.parquet` | 2026-12-14T17:35:02Z | 2385183 | `935c908db32be01c92707322cd2e33bfd43c04e62a9e87e1afa85471ff47a0a1` | HTTP 200, 133390115 B, 23열 |
| `canonical_execution_logs/26409000.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_logs/1000/26409000.parquet` | 2026-12-14T17:35:05Z | 1318346 | `56608d7216aa773c8399e4017813117e6b97aa3fe6e8e9ce0ed7976b49f9a96d` | HTTP 200, 57476220 B, 14열 |
| `canonical_execution_transaction/26459000.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_transaction/1000/26459000.parquet` | 2026-12-14T17:35:09Z | 272851 | `a3e1aa4a68e3824aa0112320f2bb8e07747097d067613489341e6244c36a6d35` | HTTP 200, 65726590 B, 21열 |
| `canonical_execution_traces/26459000.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_traces/1000/26459000.parquet` | 2026-12-14T17:35:15Z | 2416444 | `0823bed767a87b51687ade294d03d32360ed7170d31fe900e5d89365ff0c05bf` | HTTP 200, 132295867 B, 23열 |
| `canonical_execution_logs/26459000.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_logs/1000/26459000.parquet` | 2026-12-14T17:35:18Z | 1004997 | `75d53e5436f237234018c996337cb04599f70fa7ad512e40efadf1e01e858d8b` | HTTP 200, 45178089 B, 14열 |
| `canonical_execution_transaction/26509000.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_transaction/1000/26509000.parquet` | 2026-12-14T17:35:20Z | 310065 | `92712b6e8667492aa9b8de610b85382bb4d28ff6a1cc8da29eab68e35324504f` | HTTP 200, 57974230 B, 21열 |
| `canonical_execution_traces/26509000.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_traces/1000/26509000.parquet` | 2026-12-14T17:35:43Z | 2364355 | `a4780c7c4785ec495b439b68edb0d29cc7b09971c4bfb1953c7a237beb49e7ad` | HTTP 200, 121843951 B, 23열 |
| `canonical_execution_logs/26509000.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_logs/1000/26509000.parquet` | 2026-12-14T17:35:45Z | 946867 | `11cb11adf6f600dbc13c57bbe8dfaf83d377e86262325769a1e1fdda745ddfb9` | HTTP 200, 40616892 B, 14열 |
| `canonical_execution_transaction/26559000.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_transaction/1000/26559000.parquet` | 2026-12-14T17:35:48Z | 288899 | `7768a54ca65e54f8c6d2a668867cb5f6a5784b00ebcecbbd15d4b9c8777f8342` | HTTP 200, 51456129 B, 21열 |
| `canonical_execution_traces/26559000.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_traces/1000/26559000.parquet` | 2026-12-14T17:35:53Z | 2613427 | `848a45f3135ef6e840d7f5ae1a45fa2d0cf3fd481d54b8eb3bd8c146d26a4357` | HTTP 200, 123239622 B, 23열 |
| `canonical_execution_logs/26559000.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_logs/1000/26559000.parquet` | 2026-12-14T17:35:55Z | 769899 | `a9be91d2fe6f5c91c0b6a0e7cfc67e62d2c04d2e40801d969fc225fdd716b2dd` | HTTP 200, 33676739 B, 14열 |
| `canonical_execution_transaction/26560000.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_transaction/1000/26560000.parquet` | 2026-12-14T17:35:57Z | 259065 | `03d96c616cb1021bb5706fef157652fdf67cdd67972a2377065cfdd2e0f88d03` | HTTP 200, 44436490 B, 21열 |
| `canonical_execution_traces/26560000.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_traces/1000/26560000.parquet` | 2026-12-14T17:36:01Z | 2558269 | `9a8838bacc93ceecb092dcc1f0ab70270ab3856317f9e73b0b98e9c77e5ea7cb` | HTTP 200, 115213176 B, 23열 |
| `canonical_execution_logs/26560000.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_logs/1000/26560000.parquet` | 2026-12-14T17:36:03Z | 724352 | `34fb5a342ce46c1155de4347283e1d54d1dac80cc5118107492d25e3b89b8619` | HTTP 200, 30706819 B, 14열 |
| `regression/mev_relay_proposer_payload_delivered-2025-10-10.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/mev_relay_proposer_payload_delivered/2025/10/10.parquet` | 2026-12-14T17:36:04Z | 103409 | `6deb86a734fdaa31deaf98a69f9f526606d6d7937c0d99242cdff654808fe672` | HTTP 200, 1873061 B, 37열 |

## G3 정규 실행 블록 대조와 선행 사례

경로는 `data/raw/xatu/` 기준이다. [수집기](../src/g3_inputs.py)는 실행 블록의 번호와 해시 대조용 원본 및 회귀 검증용 추가 원본을 수집했다. 모든 행 수는 필터 전 Parquet 파일 전체 기준이다. 수집 시각은 수신 완료 시각이다. 선행 사례의 전달 원본은 [G2](#g2-q3-확정-후-수집)에서 받았다.

| 파일 | 요청 | 수집 시각 (UTC) | 행 수 | SHA-256 | 상태·크기·검사 |
|---|---|---|---:|---|---|
| `canonical_beacon_block/2025-10-10.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_beacon_block/2025/10/10.parquet` | 2026-12-15T01:08:39Z | 7148 | `52a8550cf74f0ad5417700f27b61d4a71ada567dc264a6b42c5f44bfd60f2402` | HTTP 200, 1896698 B, 50열 |
| `canonical_execution_transaction/23549000.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_transaction/1000/23549000.parquet` | 2026-12-15T01:08:41Z | 224884 | `fb0e4e3656b8cd373d08ff3ffa3941d3980e4d7f94187ccea742cbd408e5f8be` | HTTP 200, 40106453 B, 21열 |
| `canonical_execution_traces/23549000.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_traces/1000/23549000.parquet` | 2026-12-15T01:08:44Z | 1847010 | `70b3388ce8a37b1d46c9889fd4f7a20b2ee8e74c8689e4b608316cb0b9a870e8` | HTTP 200, 90240581 B, 23열 |
| `canonical_execution_logs/23549000.parquet.part` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_logs/1000/23549000.parquet` | 2026-12-15T01:08:45Z | 0 | `0bba6cf9afa6541d0e87b636bdc306dbcd6e06a4af959ac5376cf2d613cc9031` | HTTP 200, 405 B, 14열, 빈 Parquet · 분석 제외 |
| `canonical_execution_block/23549000.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_block/1000/23549000.parquet` | 2026-12-15T01:09:01Z | 1000 | `d4303afe58a4036d1fa5564853108e77f64164fabc1ecee47b466faab6819328` | HTTP 200, 58797 B, 11열 |
| `canonical_execution_block/26358000.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_block/1000/26358000.parquet` | 2026-12-15T01:09:02Z | 1000 | `469d7bb17abaa588cb3bb7e018d75fd27d2235d2e85719945c26fc4e5811c542` | HTTP 200, 135336 B, 16열 |
| `canonical_execution_block/26359000.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_block/1000/26359000.parquet` | 2026-12-15T01:09:02Z | 1000 | `f148a31f076ce8fefbccf2d87a98b4919989da644a4f16125a6666cc3f5ebba9` | HTTP 200, 134884 B, 16열 |
| `canonical_execution_block/26408000.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_block/1000/26408000.parquet` | 2026-12-15T01:09:03Z | 1000 | `46bd94178b49fcf856ae8a5b73cf85051e3e973c7edba8578d18beb788682823` | HTTP 200, 135089 B, 16열 |
| `canonical_execution_block/26409000.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_block/1000/26409000.parquet` | 2026-12-15T01:09:03Z | 1000 | `6e85d8a512db0463e0f0ebb538fdcf2b2b57d36b71958dd6e2ccec4eaa2e3007` | HTTP 200, 134611 B, 16열 |
| `canonical_execution_block/26459000.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_block/1000/26459000.parquet` | 2026-12-15T01:09:04Z | 1000 | `e6bfe7e31bd9476d1b6f14f5ed2e32eec13119dc362f18e4c43d9c7754721cb6` | HTTP 200, 135282 B, 16열 |
| `canonical_execution_block/26509000.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_block/1000/26509000.parquet` | 2026-12-15T01:09:04Z | 1000 | `e068fdb42475598a82914a226e010293df2a5202ee8c8dcc2d32061a728582d9` | HTTP 200, 134903 B, 16열 |
| `canonical_execution_block/26559000.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_block/1000/26559000.parquet` | 2026-12-15T01:09:05Z | 1000 | `55ea878dfd8bd6161cb0fab4d32c661b3bea351a52e97618bc8dc9d348726992` | HTTP 200, 135264 B, 16열 |
| `canonical_execution_block/26560000.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/canonical_execution_block/1000/26560000.parquet` | 2026-12-15T01:09:05Z | 1000 | `9eb8f92a681ee47a048ba53a5d933a30dbd7d1efbb66566ca6fe44c8f84bb426` | HTTP 200, 135489 B, 16열 |
| `mev_relay_bid_trace/2025-10-10.parquet` | `GET https://data.ethpandaops.io/xatu/mainnet/databases/default/mev_relay_bid_trace/2025/10/10.parquet` | 2026-12-15T01:10:08Z | 205552275 | `f27834b8dbbde21c2aa8da02ffa32d77b7689ca90bad4106c85fcee1269a0609` | HTTP 200, 1930519938 B, 43열 |
| `regression/receipts-23549963.json` | `POST https://ethereum-rpc.publicnode.com {"jsonrpc":"2.0","id":1,"method":"eth_getBlockReceipts","params":["0x167580b"]}` | 2026-12-15T01:10:20Z | 0 | `1b9f3e593e73354720f2329c7bc53c56abf4ef1c4ce38ecc7d6aa26c211b9685` | HTTP 200, 38 B, 영수증 |
| `regression/drpc-receipts-23549963.json` | `POST https://eth.drpc.org {"jsonrpc":"2.0","id":1,"method":"eth_getBlockReceipts","params":["0x167580b"]}` | 2026-12-15T01:10:41Z | 33 | `615192b96e04239e8070a33b751264aef9ee444fab004ead2795a6de85bad870` | HTTP 200, 538284 B, 영수증 |
| `regression/drpc-receipts-23549975.json` | `POST https://eth.drpc.org {"jsonrpc":"2.0","id":1,"method":"eth_getBlockReceipts","params":["0x1675817"]}` | 2026-12-15T01:10:41Z | 72 | `826f69b8fbd55b43a38bdee8f3e5624de389715ca135b5293ad13f868417343b` | HTTP 200, 737792 B, 영수증 |
| `regression/blockscout-0xf5aa002ace2553e4f457b3fecbb31cb46b1aa639622939b1b9b137e4fcfa4eb0.json` | `POST https://eth.blockscout.com/api/eth-rpc {"jsonrpc":"2.0","id":1,"method":"eth_getTransactionReceipt","params":["0xf5aa002ace2553e4f457b3fecbb31cb46b1aa639622939b1b9b137e4fcfa4eb0"]}` | 2026-12-15T01:11:22Z | 1 | `d58d20b2c366b382abb0ac2785178eb2bfc2d1661316f632433de7ac1f5a6c3a` | HTTP 200, 14363 B, 영수증 |
| `regression/blockscout-0x69f54a696a81566bbae16e1b8a81f66ab7a4b7fc3a01a2b91abe79105c300b51.json` | `POST https://eth.blockscout.com/api/eth-rpc {"jsonrpc":"2.0","id":1,"method":"eth_getTransactionReceipt","params":["0x69f54a696a81566bbae16e1b8a81f66ab7a4b7fc3a01a2b91abe79105c300b51"]}` | 2026-12-15T01:11:24Z | 1 | `71f68a1ffc56b74b880edbe3738c9773fbe947513d0fbfb18f12c9fc7c09bb17` | HTTP 200, 12124 B, 영수증 |

회귀 블록의 Xatu 로그 원본은 메타데이터상 0행이고 PublicNode의 첫 응답은 `result: null`이다. 두 응답은 사용하지 않았다. dRPC는 블록 단위 영수증 행을, Blockscout은 각 블록 거래 인덱스 0의 영수증 행을 센다. G3의 `--collect`는 분석 및 검증에 쓰는 입력만 요청한다.

## G3 확장 Dune API

SQL은 아래 요청에 연결한 파일의 전체 본문이다. 직접 SQL 실행에는 저장 쿼리 ID가 없다. 실행 ID로 상태와 CSV를 연결한다.
수집 시각은 UTC이며 해시와 크기는 응답 본문 원본 기준이다. 계정과 상태 응답은 메모리에서만 읽었다. 인증 정보는 기록하지 않는다.

| 항목 | API | UTC 수집 | 행 | SHA-256 | 상태 · 바이트 | 공개 요청 본문 또는 실행 정보 |
|---|---|---|---:|---|---|---|
| usage (memory) | `POST https://api.dune.com/api/v1/usage` | 2026-12-16T17:39:16Z | 1 | `724a059faffc6a1b6f7abca89c4ee2ec061e1a55b63267ae171c958bb9d59517` | 200 · 296 | `{}` |
| A | `POST https://api.dune.com/api/v1/sql/execute` | 2026-12-16T17:40:38Z | 0 | `7d996a93257e0f3fa7a494747abad8dbbf7b97b94d4f77466686fa734a626137` | 400 · 143 | {"sql": [전문 A](../src/dune/A_small.sql), "performance": "small"} · SQL SHA-256 `8dce3edc88873348dba890cc06198dace7d94ab9a48491539c30fc31bfe3ea59` |
| A | `POST https://api.dune.com/api/v1/sql/execute` | 2026-12-16T17:40:47Z | 0 | `7d996a93257e0f3fa7a494747abad8dbbf7b97b94d4f77466686fa734a626137` | 400 · 143 | {"sql": [전문 A](../src/dune/A_small.sql), "performance": "small"} · SQL SHA-256 `8dce3edc88873348dba890cc06198dace7d94ab9a48491539c30fc31bfe3ea59` |
| A | `POST https://api.dune.com/api/v1/sql/execute` | 2026-12-16T17:40:58Z | 1 | `385572fc797ddccd8a5e3ff8ca2e8c9d391d65867c463113c3045bc213d47a04` | 200 · 75 | {"sql": [전문 A](../src/dune/A.sql), "performance": "medium"} · SQL SHA-256 `dbf4e8c1594e3c3d5f5fc87982ebdf800f597ade3c943e7af18191eafd75ceb9` · 01M9ZZ2VN22KNF7AZ3KYFZ5FPC · QUERY_STATE_PENDING |
| A status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZ2VN22KNF7AZ3KYFZ5FPC/status` | 2026-12-16T17:41:01Z | 1 | `31c0a83b756c86bbcad0649b0340ced07d484f416723abc42422f2352cf4651c` | 200 · 258 | — · 01M9ZZ2VN22KNF7AZ3KYFZ5FPC · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:40:58.658827Z · execution_started_at=2026-12-16T17:40:59.176535337Z · execution_cost_credits=0.265494947 |
| A status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZ2VN22KNF7AZ3KYFZ5FPC/status` | 2026-12-16T17:41:07Z | 1 | `bfc38d41e7987aa93203e2a0ad9a1fb1ca0e820e231cad47dcec2bf338140bc8` | 200 · 1162 | — · 01M9ZZ2VN22KNF7AZ3KYFZ5FPC · QUERY_STATE_COMPLETED · submitted_at=2026-12-16T17:40:58.658827Z · execution_started_at=2026-12-16T17:40:59.176535337Z · execution_ended_at=2026-12-16T17:41:02.206522715Z · execution_cost_credits=0.178264706 |
| [A.csv](derived/dune/A.csv) | `GET https://api.dune.com/api/v1/execution/01M9ZZ2VN22KNF7AZ3KYFZ5FPC/results/csv` | 2026-12-16T17:41:10Z | 2559 | `70a41a6c7b3406a371ddaad7da30b6244146bca754bee17d058e6964278d1830` | 200 · 1166808 | SQL A · 01M9ZZ2VN22KNF7AZ3KYFZ5FPC |
| usage (memory) | `POST https://api.dune.com/api/v1/usage` | 2026-12-16T17:41:18Z | 1 | `a05ab1f7fe9498c7963b765f71abe2d14ea374ecce01a8418d52bfd933b7932b` | 200 · 296 | `{}` |
| B | `POST https://api.dune.com/api/v1/sql/execute` | 2026-12-16T17:41:20Z | 1 | `c21977b0b333ee9d7d449b963d1d58c0b6ef3dde759b84d54476412cf746ea70` | 200 · 75 | {"sql": [전문 B](../src/dune/B.sql), "performance": "medium"} · SQL SHA-256 `33903c2de6d2f2a6224622d3751482ae8d13df9c6a684a1e56566a51debfa306` · 01M9ZZ3GP12EN023F0ZJSDT9GH · QUERY_STATE_PENDING |
| B status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZ3GP12EN023F0ZJSDT9GH/status` | 2026-12-16T17:41:23Z | 1 | `6ce6d541951dca0715c47c10950c9640b41477479928d6b12226853d1fd80263` | 200 · 1155 | — · 01M9ZZ3GP12EN023F0ZJSDT9GH · QUERY_STATE_COMPLETED · submitted_at=2026-12-16T17:41:20.193822Z · execution_started_at=2026-12-16T17:41:21.160090326Z · execution_ended_at=2026-12-16T17:41:22.902197864Z · execution_cost_credits=0.099676471 |
| [B.csv](derived/dune/B.csv) | `GET https://api.dune.com/api/v1/execution/01M9ZZ3GP12EN023F0ZJSDT9GH/results/csv` | 2026-12-16T17:41:25Z | 238 | `1b0a7d10eb003003912d9b2d93adc7807e3cfa5f5c63ae0e195ab503c049bc69` | 200 · 79723 | SQL B · 01M9ZZ3GP12EN023F0ZJSDT9GH |
| C | `POST https://api.dune.com/api/v1/sql/execute` | 2026-12-16T17:41:59Z | 1 | `9e7189e799102379a22ec2146bc652e30d3cea5daac4afb619d1e43ad2867a70` | 200 · 75 | {"sql": [전문 C](../src/dune/C.sql), "performance": "medium"} · SQL SHA-256 `ae71119ef0a63c9f9923751bbbfd02c040e4fdadb849743842107d6f629528ab` · 01M9ZZ4Q2QV369JW3JMG30J5RQ · QUERY_STATE_PENDING |
| C status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZ4Q2QV369JW3JMG30J5RQ/status` | 2026-12-16T17:42:02Z | 1 | `4a2093395ed9e772ec728052664e87af8d5833f157681097e2e966db36c27e8d` | 200 · 813 | — · 01M9ZZ4Q2QV369JW3JMG30J5RQ · QUERY_STATE_COMPLETED · submitted_at=2026-12-16T17:41:59.511458Z · execution_started_at=2026-12-16T17:42:00.581956359Z · execution_ended_at=2026-12-16T17:42:01.980841986Z · execution_cost_credits=0.04914706 |
| [C.csv](derived/dune/C.csv) | `GET https://api.dune.com/api/v1/execution/01M9ZZ4Q2QV369JW3JMG30J5RQ/results/csv` | 2026-12-16T17:42:04Z | 62 | `737943f25a2000082cbabe362f5f6b5d38f0734471181aad3c17f5d52f648140` | 200 · 28752 | SQL C · 01M9ZZ4Q2QV369JW3JMG30J5RQ |
| usage (memory) | `POST https://api.dune.com/api/v1/usage` | 2026-12-16T17:42:11Z | 1 | `a3c315df457fa81a06d6ce61668b72a6212744a313006bab393db69fd8d7947e` | 200 · 296 | `{}` |
| D | `POST https://api.dune.com/api/v1/sql/execute` | 2026-12-16T17:42:54Z | 1 | `2fcbd7a6ca3b4e853fbdc207b17782ae521fe463990809272056c421c9eb7e77` | 200 · 75 | {"sql": [전문 D](../src/dune/D.sql), "performance": "medium"} · SQL SHA-256 `d68e575c496fdcf1c589f197bd25224353eef0e6f87463d3b9608acc36e8d496` · 01M9ZZ6CMES009M1V1NRS2R0D5 · QUERY_STATE_PENDING |
| D status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZ6CMES009M1V1NRS2R0D5/status` | 2026-12-16T17:42:57Z | 1 | `3cd41acb82eeeb2195d63e9dcf29d5be8acfb5ae3a5ef39adfdd38697b06e748` | 200 · 257 | — · 01M9ZZ6CMES009M1V1NRS2R0D5 · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:42:54.35124Z · execution_started_at=2026-12-16T17:42:55.289843179Z · execution_cost_credits=0.225273094 |
| D status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZ6CMES009M1V1NRS2R0D5/status` | 2026-12-16T17:43:02Z | 1 | `33315e9dccfdf2d61c189bc6f6296a1e2d00e46bfe0807dc04fd5d4207b60fdf` | 200 · 257 | — · 01M9ZZ6CMES009M1V1NRS2R0D5 · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:42:54.35124Z · execution_started_at=2026-12-16T17:42:55.289843179Z · execution_cost_credits=0.745013861 |
| D status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZ6CMES009M1V1NRS2R0D5/status` | 2026-12-16T17:43:09Z | 1 | `ef5aedb04175015218e34bcc89fa330feb0f3bfe7a51b8a939f735e4f72d2191` | 200 · 257 | — · 01M9ZZ6CMES009M1V1NRS2R0D5 · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:42:54.35124Z · execution_started_at=2026-12-16T17:42:55.289843179Z · execution_cost_credits=1.555441177 |
| D status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZ6CMES009M1V1NRS2R0D5/status` | 2026-12-16T17:43:19Z | 1 | `147703bf02463087adfb426c9b74d682c32674611b958c97551cbe303852f6af` | 200 · 256 | — · 01M9ZZ6CMES009M1V1NRS2R0D5 · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:42:54.35124Z · execution_started_at=2026-12-16T17:42:55.289843179Z · execution_cost_credits=2.02132353 |
| D status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZ6CMES009M1V1NRS2R0D5/status` | 2026-12-16T17:43:30Z | 1 | `80e52b6b869fac1ca64110d7dc94c7d1b2536fa3e89ca0b50a4f67a69c02a7f5` | 200 · 1061 | — · 01M9ZZ6CMES009M1V1NRS2R0D5 · QUERY_STATE_COMPLETED · submitted_at=2026-12-16T17:42:54.35124Z · execution_started_at=2026-12-16T17:42:55.289843179Z · execution_ended_at=2026-12-16T17:43:28.972817963Z · execution_cost_credits=2.183676471 |
| [D.csv](derived/dune/D.csv) | `GET https://api.dune.com/api/v1/execution/01M9ZZ6CMES009M1V1NRS2R0D5/results/csv` | 2026-12-16T17:43:31Z | 64 | `702e7b302d2880e62b1ecf3613c62874486415c9cc94538ac6314f172e93c989` | 200 · 13904 | SQL D · 01M9ZZ6CMES009M1V1NRS2R0D5 |
| E | `POST https://api.dune.com/api/v1/sql/execute` | 2026-12-16T17:43:46Z | 1 | `f015aba939910f5dd589510077923cb248be5b473c804c74db4f1470a1920373` | 200 · 75 | {"sql": [전문 E](../src/dune/E.sql), "performance": "medium"} · SQL SHA-256 `abf97c570a6561964661fe8531dc0772c3ab8e9c83f4f053e6eab4fffc5510ca` · 01M9ZZ7ZFF2TWVWGPPAK2AXFQN · QUERY_STATE_PENDING |
| E status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZ7ZFF2TWVWGPPAK2AXFQN/status` | 2026-12-16T17:43:49Z | 1 | `cc250f8d73d8ca825ac5c4b6e28601f166326cc3e303563684ca6ca357e90d24` | 200 · 818 | — · 01M9ZZ7ZFF2TWVWGPPAK2AXFQN · QUERY_STATE_COMPLETED · submitted_at=2026-12-16T17:43:46.41615Z · execution_started_at=2026-12-16T17:43:47.181018069Z · execution_ended_at=2026-12-16T17:43:48.784656316Z · execution_cost_credits=0.024382353 |
| [E.csv](derived/dune/E.csv) | `GET https://api.dune.com/api/v1/execution/01M9ZZ7ZFF2TWVWGPPAK2AXFQN/results/csv` | 2026-12-16T17:43:51Z | 528 | `feef424526c017e9a1dddfaa5140be8125ca4afd5c6a5bfb723cda4955be7e72` | 200 · 112101 | SQL E · 01M9ZZ7ZFF2TWVWGPPAK2AXFQN |
| F | `POST https://api.dune.com/api/v1/sql/execute` | 2026-12-16T17:44:05Z | 1 | `88cc8cbc1564f1441487cb5719c737d3b0874d0db51fed9db4ab30fa71044f4c` | 200 · 75 | {"sql": [전문 F](../src/dune/F.sql), "performance": "medium"} · SQL SHA-256 `32f95e29ca525c65a1ab2a7d185deda625fb3e070167bf6bbb113f2ce6698fbd` · 01M9ZZ8JFMCE0J7WQBT8BZS5MM · QUERY_STATE_PENDING |
| F status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZ8JFMCE0J7WQBT8BZS5MM/status` | 2026-12-16T17:44:09Z | 1 | `a72e03dd1c2a0c478f1c9ad67cd4b945293ad3f66050aca0a75ae341a20af11d` | 200 · 257 | — · 01M9ZZ8JFMCE0J7WQBT8BZS5MM · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:44:05.876976Z · execution_started_at=2026-12-16T17:44:07.340992783Z · execution_cost_credits=0.17378075 |
| F status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZ8JFMCE0J7WQBT8BZS5MM/status` | 2026-12-16T17:44:14Z | 1 | `501be45d65ea3b74c210a0ceb0d9532366eec1d61fde9b6514efbc12b221ed8f` | 200 · 857 | — · 01M9ZZ8JFMCE0J7WQBT8BZS5MM · QUERY_STATE_COMPLETED · submitted_at=2026-12-16T17:44:05.876976Z · execution_started_at=2026-12-16T17:44:07.340992783Z · execution_ended_at=2026-12-16T17:44:10.041607132Z · execution_cost_credits=0.345911765 |
| [F.csv](derived/dune/F.csv) | `GET https://api.dune.com/api/v1/execution/01M9ZZ8JFMCE0J7WQBT8BZS5MM/results/csv` | 2026-12-16T17:44:15Z | 100 | `2443f4fe3fda75958e2905d44449f67dcdfd70482c6533856b5ea30cc0f69b8c` | 200 · 21690 | SQL F · 01M9ZZ8JFMCE0J7WQBT8BZS5MM |
| usage (memory) | `POST https://api.dune.com/api/v1/usage` | 2026-12-16T17:44:17Z | 1 | `16633064afc2f330dc08243e095319fb9aa592c3e6fe226494575104acfac064` | 200 · 296 | `{}` |
| G1 | `POST https://api.dune.com/api/v1/sql/execute` | 2026-12-16T17:45:48Z | 1 | `81d1151b7e86dc08beedf8ffce05c0bb1dfbca8173c55b3930ea618f254c9c6d` | 200 · 75 | {"sql": [전문 G1](../src/dune/G1.sql), "performance": "medium"} · SQL SHA-256 `2edd3dced1efc2bd62a5027f58aeb19b0942b0b7507b8e69cbacd84a862f2714` · 01M9ZZBPTVGGMTG9Z0P9NA28D3 · QUERY_STATE_PENDING |
| G1 status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZBPTVGGMTG9Z0P9NA28D3/status` | 2026-12-16T17:45:51Z | 1 | `e3c2a1792aeb6bba489da48be8059c2736588054b5616014f350eb2ead15d07d` | 200 · 460 | — · 01M9ZZBPTVGGMTG9Z0P9NA28D3 · QUERY_STATE_FAILED · submitted_at=2026-12-16T17:45:48.635857Z · execution_cost_credits=0 |
| G1a | `POST https://api.dune.com/api/v1/sql/execute` | 2026-12-16T17:46:03Z | 1 | `96241ff8293de96e1c6f1df69e956c2ec37c0f6fe7e2082b2eac531b13d2275c` | 200 · 75 | {"sql": [전문 G1a](../src/dune/G1a.sql), "performance": "medium"} · SQL SHA-256 `29134a54131ece97eef1b45197ab89c1dbf883edda56c02b74a6375db41e0d8b` · 01M9ZZC5RMKE4YMGD59VZ1FSDS · QUERY_STATE_PENDING |
| G1a status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZC5RMKE4YMGD59VZ1FSDS/status` | 2026-12-16T17:46:07Z | 1 | `81766a2459279dc88c171f99ff0e23633de7732acbff0f0c3a38e413d4e01640` | 200 · 257 | — · 01M9ZZC5RMKE4YMGD59VZ1FSDS · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:46:03.925711Z · execution_started_at=2026-12-16T17:46:05.33448385Z · execution_cost_credits=0.194040134 |
| G1a status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZC5RMKE4YMGD59VZ1FSDS/status` | 2026-12-16T17:46:12Z | 1 | `ea847cbe461d19878b5c0e578de387d37b8ad6a43136d92bdab3551ee3f77a32` | 200 · 882 | — · 01M9ZZC5RMKE4YMGD59VZ1FSDS · QUERY_STATE_COMPLETED · submitted_at=2026-12-16T17:46:03.925711Z · execution_started_at=2026-12-16T17:46:05.33448385Z · execution_ended_at=2026-12-16T17:46:07.598575929Z · execution_cost_credits=0.459676471 |
| [G1a.csv](derived/dune/G1a.csv) | `GET https://api.dune.com/api/v1/execution/01M9ZZC5RMKE4YMGD59VZ1FSDS/results/csv` | 2026-12-16T17:46:14Z | 302 | `16dd48fbb616115427b168cd762a72b1d0d82877c2ffa5c4e36f9f7256ac8207` | 200 · 45616 | SQL G1a · 01M9ZZC5RMKE4YMGD59VZ1FSDS |
| G2 | `POST https://api.dune.com/api/v1/sql/execute` | 2026-12-16T17:46:37Z | 1 | `9253a652932c950c273bf7a8f63eaefb4db1f1180602c2f6d9be7e7494b26963` | 200 · 75 | {"sql": [전문 G2](../src/dune/G2.sql), "performance": "medium"} · SQL SHA-256 `7ea91f3ac22e66a27094ed72676c45632fd15e964af0118054bd5ed759381511` · 01M9ZZD6DR7NQPT7GYKHFK5RF1 · QUERY_STATE_PENDING |
| G2 status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZD6DR7NQPT7GYKHFK5RF1/status` | 2026-12-16T17:46:40Z | 1 | `db7222829587f335b0cc0a999f1f378031150844c05927c5c9c63ee0f41af2ab` | 200 · 257 | — · 01M9ZZD6DR7NQPT7GYKHFK5RF1 · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:46:37.368566Z · execution_started_at=2026-12-16T17:46:38.46384362Z · execution_cost_credits=0.211000179 |
| G2 status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZD6DR7NQPT7GYKHFK5RF1/status` | 2026-12-16T17:46:45Z | 1 | `dc8ceda29a31956cc6e48f892693ec406661f6e73f10c53bb61ff865da9d388b` | 200 · 257 | — · 01M9ZZD6DR7NQPT7GYKHFK5RF1 · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:46:37.368566Z · execution_started_at=2026-12-16T17:46:38.46384362Z · execution_cost_credits=0.732458966 |
| G2 status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZD6DR7NQPT7GYKHFK5RF1/status` | 2026-12-16T17:46:53Z | 1 | `f5de171b81b7ef1889613dc36f31b4a40b761d6b0458d6c36c3e6c3b8c363267` | 200 · 257 | — · 01M9ZZD6DR7NQPT7GYKHFK5RF1 · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:46:37.368566Z · execution_started_at=2026-12-16T17:46:38.46384362Z · execution_cost_credits=1.350735295 |
| G2 status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZD6DR7NQPT7GYKHFK5RF1/status` | 2026-12-16T17:47:02Z | 1 | `7425884d014892fa8e3097ad21f1ca7a60d793f2c001399f2d4f6d93adf37633` | 200 · 889 | — · 01M9ZZD6DR7NQPT7GYKHFK5RF1 · QUERY_STATE_COMPLETED · submitted_at=2026-12-16T17:46:37.368566Z · execution_started_at=2026-12-16T17:46:38.46384362Z · execution_ended_at=2026-12-16T17:47:00.553152893Z · execution_cost_credits=5.811911765 |
| [G2.csv](derived/dune/G2.csv) | `GET https://api.dune.com/api/v1/execution/01M9ZZD6DR7NQPT7GYKHFK5RF1/results/csv` | 2026-12-16T17:47:04Z | 2027 | `ce718380b1b05b7c9ec35a4f6c698f11f248aae3e3b131e69ea6c77954b98744` | 200 · 299246 | SQL G2 · 01M9ZZD6DR7NQPT7GYKHFK5RF1 |
| usage (memory) | `POST https://api.dune.com/api/v1/usage` | 2026-12-16T17:47:22Z | 1 | `297f8f317c77a7b0de762574793035db8f2bedbc05b1513ae577a1c6a7aa7f17` | 200 · 296 | `{}` |
| H1 | `POST https://api.dune.com/api/v1/sql/execute` | 2026-12-16T17:47:23Z | 1 | `f73fd5dbafedb2c484daa401387dca2120e548d06921394cb59b43e8db94e74f` | 200 · 75 | {"sql": [전문 H1](../src/dune/H1.sql), "performance": "medium"} · SQL SHA-256 `27e68c87ab9a06c97f723e25ad82911577bcf34dd18c24583e22b40c0d72c8be` · 01M9ZZEKRXK2DCMN515DWX48MB · QUERY_STATE_PENDING |
| H1 status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZEKRXK2DCMN515DWX48MB/status` | 2026-12-16T17:47:27Z | 1 | `a0e139487c1ca0fa42fe5c5cbf7db54d9f591623d7b3275d688162ef745db27c` | 200 · 824 | — · 01M9ZZEKRXK2DCMN515DWX48MB · QUERY_STATE_COMPLETED · submitted_at=2026-12-16T17:47:23.805981Z · execution_started_at=2026-12-16T17:47:24.365528669Z · execution_ended_at=2026-12-16T17:47:26.431786546Z · execution_cost_credits=0.05932353 |
| [H1.csv](derived/dune/H1.csv) | `GET https://api.dune.com/api/v1/execution/01M9ZZEKRXK2DCMN515DWX48MB/results/csv` | 2026-12-16T17:47:28Z | 5 | `8e6127b70d0b0e1ebe3abd8f2da88c1751a4fa14f0c9e39d2ddc394aae03eab9` | 200 · 607 | SQL H1 · 01M9ZZEKRXK2DCMN515DWX48MB |
| H2 | `POST https://api.dune.com/api/v1/sql/execute` | 2026-12-16T17:47:29Z | 1 | `87d380e4bfd1af7a45e7f51626cac55d3e1b31c6dee5a4884f27c635f00c5d21` | 200 · 75 | {"sql": [전문 H2](../src/dune/H2.sql), "performance": "medium"} · SQL SHA-256 `e6c49dc60838e95ce7b7d76bcc5ee783cfb44cc099754cc7be1bc7448859fcc1` · 01M9ZZESM00C3XSZXH5VANS7ZX · QUERY_STATE_PENDING |
| H2 status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZESM00C3XSZXH5VANS7ZX/status` | 2026-12-16T17:47:33Z | 1 | `947e73aa740d00846ce267449f8dbff4562934c9909e46dad2c113f1cb999f5e` | 200 · 258 | — · 01M9ZZESM00C3XSZXH5VANS7ZX · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:47:29.792825Z · execution_started_at=2026-12-16T17:47:30.392887083Z · execution_cost_credits=0.264721234 |
| H2 status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZESM00C3XSZXH5VANS7ZX/status` | 2026-12-16T17:47:38Z | 1 | `fb9ec97611e0cf61fb16c3d547f77e46d58c25ee0d22785361455dc6e471f12e` | 200 · 258 | — · 01M9ZZESM00C3XSZXH5VANS7ZX · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:47:29.792825Z · execution_started_at=2026-12-16T17:47:30.392887083Z · execution_cost_credits=0.787488811 |
| H2 status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZESM00C3XSZXH5VANS7ZX/status` | 2026-12-16T17:47:45Z | 1 | `5b81b52e9667b92918829051547f889563fd52244cab52675c626c992f9224fb` | 200 · 853 | — · 01M9ZZESM00C3XSZXH5VANS7ZX · QUERY_STATE_COMPLETED · submitted_at=2026-12-16T17:47:29.792825Z · execution_started_at=2026-12-16T17:47:30.392887083Z · execution_ended_at=2026-12-16T17:47:44.929375433Z · execution_cost_credits=5.734264706 |
| [H2.csv](derived/dune/H2.csv) | `GET https://api.dune.com/api/v1/execution/01M9ZZESM00C3XSZXH5VANS7ZX/results/csv` | 2026-12-16T17:47:46Z | 62 | `707ad1f8f6ed199289a93a635ebf8228cc161659dd5f863c9f3b1a72db450ede` | 200 · 6781 | SQL H2 · 01M9ZZESM00C3XSZXH5VANS7ZX |
| usage (memory) | `POST https://api.dune.com/api/v1/usage` | 2026-12-16T17:47:48Z | 1 | `8fa7da3d08b0dacfe4346d23c9b00ff8dcd49abc9982766e0480c6e3c709d028` | 200 · 296 | `{}` |
| Gcheck | `POST https://api.dune.com/api/v1/sql/execute` | 2026-12-16T17:47:59Z | 1 | `822d6aee7f3365e14b4bcc68b25eb9b254a986fa3caad506a7000121749ac90f` | 200 · 75 | {"sql": [전문 Gcheck](../src/dune/Gcheck.sql), "performance": "medium"} · SQL SHA-256 `bc8975f518c197840a082538ed8c2423c1dab1a69df1485dee5eee9a358badf1` · 01M9ZZFP5JHPS1BV6Z3M6GEE68 · QUERY_STATE_PENDING |
| Gcheck status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZFP5JHPS1BV6Z3M6GEE68/status` | 2026-12-16T17:48:02Z | 1 | `4093cdf8fd9219b9f67d150d6bd88b75ecf93fb3b633a41e39abaafef986fc2f` | 200 · 725 | — · 01M9ZZFP5JHPS1BV6Z3M6GEE68 · QUERY_STATE_COMPLETED · submitted_at=2026-12-16T17:47:59.027077Z · execution_started_at=2026-12-16T17:47:59.699738603Z · execution_ended_at=2026-12-16T17:48:01.464160547Z · execution_cost_credits=1.230735295 |
| [Gcheck.csv](derived/dune/Gcheck.csv) | `GET https://api.dune.com/api/v1/execution/01M9ZZFP5JHPS1BV6Z3M6GEE68/results/csv` | 2026-12-16T17:48:03Z | 20 | `8c97e838250ddddb08527a4d782ae66fafbf1fa32c6635a2e48f8434c86f1db5` | 200 · 2599 | SQL Gcheck · 01M9ZZFP5JHPS1BV6Z3M6GEE68 |
| Gpairs | `POST https://api.dune.com/api/v1/sql/execute` | 2026-12-16T17:48:39Z | 1 | `963c2aef40b6cd586b13eea9974db08314b910d6c7502d01c9755e5597bf780b` | 200 · 75 | {"sql": [전문 Gpairs](../src/dune/Gpairs.sql), "performance": "medium"} · SQL SHA-256 `8d3fbd6a6209810b1aa095e483de743dc5eb3527c136d83d45898bcfbdd1a997` · 01M9ZZGXG05EPKBZAE1541PA35 · QUERY_STATE_PENDING |
| Gpairs status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZGXG05EPKBZAE1541PA35/status` | 2026-12-16T17:48:42Z | 1 | `cbfd4ecbe8aa8baee07ce89cfe6cb9b2a9bf1ce26d9128fc0a7235e9e8ab3fa3` | 200 · 257 | — · 01M9ZZGXG05EPKBZAE1541PA35 · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:48:39.296793Z · execution_started_at=2026-12-16T17:48:40.23830608Z · execution_cost_credits=0.240861115 |
| Gpairs status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZGXG05EPKBZAE1541PA35/status` | 2026-12-16T17:48:47Z | 1 | `dd5fed2ba49121ec89a1f68b79bbda978cf1196aa296dd292c603ba07a395416` | 200 · 257 | — · 01M9ZZGXG05EPKBZAE1541PA35 · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:48:39.296793Z · execution_started_at=2026-12-16T17:48:40.23830608Z · execution_cost_credits=0.765666771 |
| Gpairs status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZGXG05EPKBZAE1541PA35/status` | 2026-12-16T17:48:55Z | 1 | `ad646a658c2efe48b01e8c9497f5e7fcb60891e800c9b782e6971a947ee9f517` | 200 · 257 | — · 01M9ZZGXG05EPKBZAE1541PA35 · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:48:39.296793Z · execution_started_at=2026-12-16T17:48:40.23830608Z · execution_cost_credits=0.764852942 |
| Gpairs status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZGXG05EPKBZAE1541PA35/status` | 2026-12-16T17:49:04Z | 1 | `870426f421fa217fa252953a77524133499688272931f732b62626783fc4ab4f` | 200 · 257 | — · 01M9ZZGXG05EPKBZAE1541PA35 · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:48:39.296793Z · execution_started_at=2026-12-16T17:48:40.23830608Z · execution_cost_credits=2.098970589 |
| Gpairs status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZGXG05EPKBZAE1541PA35/status` | 2026-12-16T17:49:15Z | 1 | `b4a78d72731a54a1278c0e60a2bc0964bd40f6219783e36e80b4d5111d04637f` | 200 · 257 | — · 01M9ZZGXG05EPKBZAE1541PA35 · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:48:39.296793Z · execution_started_at=2026-12-16T17:48:40.23830608Z · execution_cost_credits=2.628382353 |
| Gpairs status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZGXG05EPKBZAE1541PA35/status` | 2026-12-16T17:49:28Z | 1 | `54ec17bcce84867d07a291fca7cc987d11c9db084d63b22ab9d7c688df9fcd9f` | 200 · 257 | — · 01M9ZZGXG05EPKBZAE1541PA35 · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:48:39.296793Z · execution_started_at=2026-12-16T17:48:40.23830608Z · execution_cost_credits=2.946029412 |
| Gpairs status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZGXG05EPKBZAE1541PA35/status` | 2026-12-16T17:49:44Z | 1 | `cb4fb532cce60b44fca6465b00bb7b7c250c0f854b8a4d5b15ed5400d17cc0be` | 200 · 257 | — · 01M9ZZGXG05EPKBZAE1541PA35 · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:48:39.296793Z · execution_started_at=2026-12-16T17:48:40.23830608Z · execution_cost_credits=3.080147059 |
| Gpairs status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZGXG05EPKBZAE1541PA35/status` | 2026-12-16T17:50:00Z | 1 | `73e82df495e4e059cf55169431b92ba436e8ae09c7b3d87ab927718a2c606556` | 200 · 257 | — · 01M9ZZGXG05EPKBZAE1541PA35 · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:48:39.296793Z · execution_started_at=2026-12-16T17:48:40.23830608Z · execution_cost_credits=3.228382353 |
| Gpairs status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZGXG05EPKBZAE1541PA35/status` | 2026-12-16T17:50:16Z | 1 | `8d27a508432ab7b999a83c0402c1d471e06ebd2e2f038b630df65f614cbcf61c` | 200 · 257 | — · 01M9ZZGXG05EPKBZAE1541PA35 · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:48:39.296793Z · execution_started_at=2026-12-16T17:48:40.23830608Z · execution_cost_credits=3.270735295 |
| Gpairs status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZGXG05EPKBZAE1541PA35/status` | 2026-12-16T17:50:33Z | 1 | `cd8e868b4c1906dd621c1d25893ebbe9011088c15e1580b5f301cee1b775146f` | 200 · 257 | — · 01M9ZZGXG05EPKBZAE1541PA35 · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:48:39.296793Z · execution_started_at=2026-12-16T17:48:40.23830608Z · execution_cost_credits=3.348382353 |
| Gpairs status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZGXG05EPKBZAE1541PA35/status` | 2026-12-16T17:50:49Z | 1 | `414957debceb7bfd4559e226d5051623f206c42946aa8e16780aba0c3de3b596` | 200 · 257 | — · 01M9ZZGXG05EPKBZAE1541PA35 · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:48:39.296793Z · execution_started_at=2026-12-16T17:48:40.23830608Z · execution_cost_credits=3.426029412 |
| Gpairs status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZGXG05EPKBZAE1541PA35/status` | 2026-12-16T17:51:05Z | 1 | `1bf3f43e843f2ecbb92911cdba1c9de0b33a3c590838b5531bd13b0f0061115e` | 200 · 256 | — · 01M9ZZGXG05EPKBZAE1541PA35 · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:48:39.296793Z · execution_started_at=2026-12-16T17:48:40.23830608Z · execution_cost_credits=3.58132353 |
| Gpairs status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZGXG05EPKBZAE1541PA35/status` | 2026-12-16T17:51:21Z | 1 | `14e8e3f2448ed36ec00b330bad24d0b7b982e141be38cce17c4bac31f7a7978c` | 200 · 257 | — · 01M9ZZGXG05EPKBZAE1541PA35 · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:48:39.296793Z · execution_started_at=2026-12-16T17:48:40.23830608Z · execution_cost_credits=3.708382353 |
| Gpairs status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZGXG05EPKBZAE1541PA35/status` | 2026-12-16T17:51:37Z | 1 | `116beecf57c97116ffbfdc556b8eda109a5060b9de7ca3e86dba54fa29e92cae` | 200 · 257 | — · 01M9ZZGXG05EPKBZAE1541PA35 · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:48:39.296793Z · execution_started_at=2026-12-16T17:48:40.23830608Z · execution_cost_credits=3.870735295 |
| Gpairs status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZGXG05EPKBZAE1541PA35/status` | 2026-12-16T17:51:54Z | 1 | `8856cfee3fe2dcd85f7c37f74a7079bd64256672e10af7615fb822ab86afa473` | 200 · 257 | — · 01M9ZZGXG05EPKBZAE1541PA35 · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:48:39.296793Z · execution_started_at=2026-12-16T17:48:40.23830608Z · execution_cost_credits=3.976617648 |
| Gpairs status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZGXG05EPKBZAE1541PA35/status` | 2026-12-16T17:52:10Z | 1 | `562c13545987b9ae83d155159abb832d6006b2ffb99b60c42cacaf5bcbd2c8e8` | 200 · 257 | — · 01M9ZZGXG05EPKBZAE1541PA35 · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:48:39.296793Z · execution_started_at=2026-12-16T17:48:40.23830608Z · execution_cost_credits=4.357794118 |
| Gpairs status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZGXG05EPKBZAE1541PA35/status` | 2026-12-16T17:52:26Z | 1 | `c1c8fc6df0a0b01d4ef81b3236e9ce1056b58af7b72a8cc2f3f896b8635f0312` | 200 · 257 | — · 01M9ZZGXG05EPKBZAE1541PA35 · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:48:39.296793Z · execution_started_at=2026-12-16T17:48:40.23830608Z · execution_cost_credits=4.604852942 |
| Gpairs status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZGXG05EPKBZAE1541PA35/status` | 2026-12-16T17:52:42Z | 1 | `9d1624038fa5bbddc5c47313750def5455e3c3529e5c9ce2c8df21f55fed535e` | 200 · 257 | — · 01M9ZZGXG05EPKBZAE1541PA35 · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:48:39.296793Z · execution_started_at=2026-12-16T17:48:40.23830608Z · execution_cost_credits=5.063676471 |
| Gpairs status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZGXG05EPKBZAE1541PA35/status` | 2026-12-16T17:52:59Z | 1 | `201a4c93096e0b0a39a01b9315be26a3c2463148f805077d21a454dcf500536f` | 200 · 257 | — · 01M9ZZGXG05EPKBZAE1541PA35 · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:48:39.296793Z · execution_started_at=2026-12-16T17:48:40.23830608Z · execution_cost_credits=5.218970589 |
| Gpairs status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZGXG05EPKBZAE1541PA35/status` | 2026-12-16T17:53:15Z | 1 | `747750df7e98d5eca382f552c1bf61af632cec3bd011d3c05b046937f923d861` | 200 · 256 | — · 01M9ZZGXG05EPKBZAE1541PA35 · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:48:39.296793Z · execution_started_at=2026-12-16T17:48:40.23830608Z · execution_cost_credits=5.62132353 |
| Gpairs status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZGXG05EPKBZAE1541PA35/status` | 2026-12-16T17:53:31Z | 1 | `ead8a6bf9f64584772be8c2f33c6fed842da43a76b8f43a2a4ac1a5ede1668c2` | 200 · 257 | — · 01M9ZZGXG05EPKBZAE1541PA35 · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:48:39.296793Z · execution_started_at=2026-12-16T17:48:40.23830608Z · execution_cost_credits=5.875441177 |
| Gpairs status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZGXG05EPKBZAE1541PA35/status` | 2026-12-16T17:53:47Z | 1 | `b11eff55e37ab36cc56f92ad4c6c524712b992fb2d5fccc51b97373c23f94480` | 200 · 257 | — · 01M9ZZGXG05EPKBZAE1541PA35 · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:48:39.296793Z · execution_started_at=2026-12-16T17:48:40.23830608Z · execution_cost_credits=6.186029412 |
| Gpairs status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZGXG05EPKBZAE1541PA35/status` | 2026-12-16T17:54:04Z | 1 | `1a1c393622b6b33f3ae50a304d34c1c895e0d0885a214fe3df6902bf30c29950` | 200 · 257 | — · 01M9ZZGXG05EPKBZAE1541PA35 · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:48:39.296793Z · execution_started_at=2026-12-16T17:48:40.23830608Z · execution_cost_credits=7.696617648 |
| Gpairs status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZGXG05EPKBZAE1541PA35/status` | 2026-12-16T17:54:20Z | 1 | `7c09bde045431693a7bb77ab7f744dbc2bbbd53dc6e0f69a436b32ad812cacf3` | 200 · 257 | — · 01M9ZZGXG05EPKBZAE1541PA35 · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:48:39.296793Z · execution_started_at=2026-12-16T17:48:40.23830608Z · execution_cost_credits=7.809558824 |
| Gpairs status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZGXG05EPKBZAE1541PA35/status` | 2026-12-16T17:54:36Z | 1 | `f305dfcc3d7b348747f03bc54c7c96c910a7ebf926c4b4849aefbfddb691bc81` | 200 · 257 | — · 01M9ZZGXG05EPKBZAE1541PA35 · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:48:39.296793Z · execution_started_at=2026-12-16T17:48:40.23830608Z · execution_cost_credits=7.837794118 |
| Gpairs status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZGXG05EPKBZAE1541PA35/status` | 2026-12-16T17:54:52Z | 1 | `e2c43d1d823750ce1bd36a1822055614ea39895ac5801a82fb914cd90df695d7` | 200 · 257 | — · 01M9ZZGXG05EPKBZAE1541PA35 · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:48:39.296793Z · execution_started_at=2026-12-16T17:48:40.23830608Z · execution_cost_credits=7.908382353 |
| Gpairs status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZGXG05EPKBZAE1541PA35/status` | 2026-12-16T17:55:08Z | 1 | `e3bb5af3cba54b2f8015c102ea219a9ca3b4d3ce87ff50342641cb30c52ce99f` | 200 · 257 | — · 01M9ZZGXG05EPKBZAE1541PA35 · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:48:39.296793Z · execution_started_at=2026-12-16T17:48:40.23830608Z · execution_cost_credits=7.936617648 |
| Gpairs status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZGXG05EPKBZAE1541PA35/status` | 2026-12-16T17:55:25Z | 1 | `7d58c830d67829ff502bf13f5d60b9f9b99b2461572c1b02b79ecbbe630c1fc8` | 200 · 257 | — · 01M9ZZGXG05EPKBZAE1541PA35 · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:48:39.296793Z · execution_started_at=2026-12-16T17:48:40.23830608Z · execution_cost_credits=7.964852942 |
| Gpairs status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZGXG05EPKBZAE1541PA35/status` | 2026-12-16T17:55:41Z | 1 | `ada5b35c8faeaed7b80e9d6f7e2c352d2cd717ea4c57ab172fb337a0453ccd4f` | 200 · 257 | — · 01M9ZZGXG05EPKBZAE1541PA35 · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:48:39.296793Z · execution_started_at=2026-12-16T17:48:40.23830608Z · execution_cost_credits=7.978970589 |
| Gpairs status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZGXG05EPKBZAE1541PA35/status` | 2026-12-16T17:55:57Z | 1 | `94b0b8cbb59ed1cc7d24e880b5ce2a0aa4dacabc3da90845fa9faf9570af90f7` | 200 · 257 | — · 01M9ZZGXG05EPKBZAE1541PA35 · QUERY_STATE_EXECUTING · submitted_at=2026-12-16T17:48:39.296793Z · execution_started_at=2026-12-16T17:48:40.23830608Z · execution_cost_credits=8.106029412 |
| Gpairs status (memory) | `GET https://api.dune.com/api/v1/execution/01M9ZZGXG05EPKBZAE1541PA35/status` | 2026-12-16T17:56:13Z | 1 | `438baf736e56deeb452e795d4e00134467742e217f2277e333b708ec5a144938` | 200 · 739 | — · 01M9ZZGXG05EPKBZAE1541PA35 · QUERY_STATE_COMPLETED · submitted_at=2026-12-16T17:48:39.296793Z · execution_started_at=2026-12-16T17:48:40.23830608Z · execution_ended_at=2026-12-16T17:56:10.822656463Z · execution_cost_credits=8.14132353 |
| [Gpairs.csv](derived/dune/Gpairs.csv) | `GET https://api.dune.com/api/v1/execution/01M9ZZGXG05EPKBZAE1541PA35/results/csv` | 2026-12-16T17:56:17Z | 13358 | `f3328685c6bd05a0e8ae046ec538157e22d084fed2f8cf5b620b18d5b1fbb137` | 200 · 1779489 | SQL Gpairs · 01M9ZZGXG05EPKBZAE1541PA35 |
| usage (memory) | `POST https://api.dune.com/api/v1/usage` | 2026-12-16T17:56:24Z | 1 | `be58b5de77fa6d11a010190b006817e85b70236e893b9118df474ce05edb9ba5` | 200 · 296 | `{}` |

### G3 확장 Dune SQL 전문

실행 요청의 sql 필드에 넣은 원문이다. 실행 등급은 위 요청별 원장에 기록했다.
실행 ID가 없는 A_small은 등급 제한으로 거절됐고 G1은 문법 오류로 실패했다. G1a와 G2는 각각 기준선의 첫날과 나머지 기간을 가리킨다.

<details>
<summary>A.sql</summary>

```sql
-- A. Missing prior blocks. Successful transaction roots and every frame of Safe candidates.
WITH blocks AS (
    SELECT number AS block_number, hash AS block_hash, miner AS fee_recipient, gas_used
    FROM ethereum.blocks
    WHERE ("date" = DATE '2025-10-10' AND number BETWEEN 23550000 AND 23550018)
), tx AS (
    SELECT block_number, block_hash, hash AS tx_hash, "index" AS tx_index,
           "from" AS sender, "to" AS root_to, value AS root_wei, success AS tx_ok, gas_used
    FROM ethereum.transactions
    WHERE (block_date = DATE '2025-10-10' AND block_number BETWEEN 23550000 AND 23550018)
), frames AS (
    SELECT block_number, block_hash, tx_hash, trace_address, sub_traces, type AS trace_kind,
           call_type, success AS trace_ok, tx_success, error AS trace_error, value AS amount_wei,
           IF(type = 'suicide', coalesce(address, "from"), "from") AS src,
           CASE WHEN type = 'suicide' THEN coalesce(refund_address, "to")
                WHEN type = 'create' THEN address ELSE "to" END AS dst
    FROM ethereum.traces
    WHERE tx_hash IS NOT NULL AND ((block_date = DATE '2025-10-10' AND block_number BETWEEN 23550000 AND 23550018))
), marked AS (
    SELECT *, bool_or(dst = 0x149b41b1e4c00b5f9aa34b14fd9f84cfd2f014e5 AND amount_wei > 0)
                  OVER (PARTITION BY block_hash, tx_hash) AS candidate
    FROM frames
), coverage AS (
    SELECT block_number, block_hash, count(*) AS trace_count,
           count_if(cardinality(trace_address) = 0) AS root_count,
           sum(sub_traces) AS children
    FROM frames GROUP BY 1,2
), counts AS (
    SELECT block_number, block_hash, count(*) AS transactions, count_if(tx_ok) AS successful,
           sum(gas_used) AS tx_gas
    FROM tx GROUP BY 1,2
), details AS (
    SELECT t.block_number, t.block_hash, t.tx_hash, t.tx_index, t.sender, t.root_to,
           CAST(t.root_wei AS varchar) AS root_wei, t.tx_ok,
           IF(cardinality(m.trace_address)=0, 'root', array_join(m.trace_address,'_')) AS trace_path,
           m.trace_kind, m.call_type, m.trace_ok, m.tx_success, m.trace_error, m.src, m.dst,
           CAST(m.amount_wei AS varchar) AS amount_wei, m.candidate
    FROM tx t JOIN marked m ON m.block_number=t.block_number AND m.block_hash=t.block_hash AND m.tx_hash=t.tx_hash
    WHERE m.candidate OR (t.tx_ok AND cardinality(m.trace_address) = 0)
)
SELECT b.block_number, b.block_hash, b.fee_recipient, b.gas_used, c.tx_gas,
       c.transactions, c.successful, f.trace_count, f.root_count, f.children,
       d.tx_hash, d.tx_index, d.sender, d.root_to, d.root_wei, d.tx_ok,
       d.trace_path, d.trace_kind, d.call_type, d.trace_ok, d.tx_success,
       d.trace_error, d.src, d.dst, d.amount_wei, d.candidate
FROM blocks b
LEFT JOIN counts c ON c.block_number=b.block_number AND c.block_hash=b.block_hash
LEFT JOIN coverage f ON f.block_number=b.block_number AND f.block_hash=b.block_hash
LEFT JOIN details d ON d.block_number=b.block_number AND d.block_hash=b.block_hash
ORDER BY b.block_number, d.tx_index, d.trace_path
```

</details>

<details>
<summary>A_small.sql</summary>

```sql
-- A. Missing prior blocks. Successful transaction roots and every frame of Safe candidates.
WITH blocks AS (
    SELECT number AS block_number, hash AS block_hash, miner AS fee_recipient, gas_used
    FROM ethereum.blocks
    WHERE ("date" = DATE '2025-10-10' AND number BETWEEN 23550000 AND 23550018)
), tx AS (
    SELECT block_number, block_hash, hash AS tx_hash, "index" AS tx_index,
           "from" AS sender, "to" AS root_to, value AS root_wei, success AS tx_ok, gas_used
    FROM ethereum.transactions
    WHERE (block_date = DATE '2025-10-10' AND block_number BETWEEN 23550000 AND 23550018)
), frames AS (
    SELECT block_number, block_hash, tx_hash, trace_address, sub_traces, type AS trace_kind,
           call_type, success AS trace_ok, tx_success, error AS trace_error, value AS amount_wei,
           IF(type = 'suicide', coalesce(address, "from"), "from") AS src,
           CASE WHEN type = 'suicide' THEN coalesce(refund_address, "to")
                WHEN type = 'create' THEN address ELSE "to" END AS dst
    FROM ethereum.traces
    WHERE tx_hash IS NOT NULL AND ((block_date = DATE '2025-10-10' AND block_number BETWEEN 23550000 AND 23550018))
), marked AS (
    SELECT *, bool_or(dst = 0x149b41b1e4c00b5f9aa34b14fd9f84cfd2f014e5 AND amount_wei > 0)
                  OVER (PARTITION BY block_hash, tx_hash) AS candidate
    FROM frames
), coverage AS (
    SELECT block_number, block_hash, count(*) AS trace_count,
           count_if(cardinality(trace_address) = 0) AS root_count,
           sum(sub_traces) AS children
    FROM frames GROUP BY 1,2
), counts AS (
    SELECT block_number, block_hash, count(*) AS transactions, count_if(tx_ok) AS successful,
           sum(gas_used) AS tx_gas
    FROM tx GROUP BY 1,2
), details AS (
    SELECT t.block_number, t.block_hash, t.tx_hash, t.tx_index, t.sender, t.root_to,
           CAST(t.root_wei AS varchar) AS root_wei, t.tx_ok,
           IF(cardinality(m.trace_address)=0, 'root', array_join(m.trace_address,'_')) AS trace_path,
           m.trace_kind, m.call_type, m.trace_ok, m.tx_success, m.trace_error, m.src, m.dst,
           CAST(m.amount_wei AS varchar) AS amount_wei, m.candidate
    FROM tx t JOIN marked m USING (block_number, block_hash, tx_hash)
    WHERE m.candidate OR (t.tx_ok AND cardinality(m.trace_address) = 0)
)
SELECT b.block_number, b.block_hash, b.fee_recipient, b.gas_used, c.tx_gas,
       c.transactions, c.successful, f.trace_count, f.root_count, f.children,
       d.tx_hash, d.tx_index, d.sender, d.root_to, d.root_wei, d.tx_ok,
       d.trace_path, d.trace_kind, d.call_type, d.trace_ok, d.tx_success,
       d.trace_error, d.src, d.dst, d.amount_wei, d.candidate
FROM blocks b
LEFT JOIN counts c USING (block_number, block_hash)
LEFT JOIN coverage f USING (block_number, block_hash)
LEFT JOIN details d USING (block_number, block_hash)
ORDER BY b.block_number, d.tx_index, d.trace_path
```

</details>

<details>
<summary>B.sql</summary>

```sql
-- B. Archived prior and event blocks. Only Safe candidate trees and block coverage.
WITH blocks AS (
    SELECT number AS block_number, hash AS block_hash, miner AS fee_recipient, gas_used
    FROM ethereum.blocks
    WHERE ("date" = DATE '2025-10-10' AND number BETWEEN 23549919 AND 23549999)
        OR ("date" = DATE '2026-12-04' AND number BETWEEN 26559835 AND 26559934)
), tx AS (
    SELECT block_number, block_hash, hash AS tx_hash, "index" AS tx_index,
           "from" AS sender, "to" AS root_to, value AS root_wei, success AS tx_ok, gas_used
    FROM ethereum.transactions
    WHERE (block_date = DATE '2025-10-10' AND block_number BETWEEN 23549919 AND 23549999)
        OR (block_date = DATE '2026-12-04' AND block_number BETWEEN 26559835 AND 26559934)
), frames AS (
    SELECT block_number, block_hash, tx_hash, trace_address, sub_traces, type AS trace_kind,
           call_type, success AS trace_ok, tx_success, error AS trace_error, value AS amount_wei,
           IF(type = 'suicide', coalesce(address, "from"), "from") AS src,
           CASE WHEN type = 'suicide' THEN coalesce(refund_address, "to")
                WHEN type = 'create' THEN address ELSE "to" END AS dst
    FROM ethereum.traces
    WHERE tx_hash IS NOT NULL AND ((block_date = DATE '2025-10-10' AND block_number BETWEEN 23549919 AND 23549999)
        OR (block_date = DATE '2026-12-04' AND block_number BETWEEN 26559835 AND 26559934))
), marked AS (
    SELECT *, bool_or(dst = 0x149b41b1e4c00b5f9aa34b14fd9f84cfd2f014e5 AND amount_wei > 0)
                  OVER (PARTITION BY block_hash, tx_hash) AS candidate
    FROM frames
), coverage AS (
    SELECT block_number, block_hash, count(*) AS trace_count,
           count_if(cardinality(trace_address) = 0) AS root_count,
           sum(sub_traces) AS children
    FROM frames GROUP BY 1,2
), counts AS (
    SELECT block_number, block_hash, count(*) AS transactions, count_if(tx_ok) AS successful,
           sum(gas_used) AS tx_gas
    FROM tx GROUP BY 1,2
), details AS (
    SELECT t.block_number, t.block_hash, t.tx_hash, t.tx_index, t.sender, t.root_to,
           CAST(t.root_wei AS varchar) AS root_wei, t.tx_ok,
           IF(cardinality(m.trace_address)=0, 'root', array_join(m.trace_address,'_')) AS trace_path,
           m.trace_kind, m.call_type, m.trace_ok, m.tx_success, m.trace_error, m.src, m.dst,
           CAST(m.amount_wei AS varchar) AS amount_wei, m.candidate
    FROM tx t JOIN marked m ON m.block_number=t.block_number AND m.block_hash=t.block_hash AND m.tx_hash=t.tx_hash
    WHERE m.candidate
)
SELECT b.block_number, b.block_hash, b.fee_recipient, b.gas_used, c.tx_gas,
       c.transactions, c.successful, f.trace_count, f.root_count, f.children,
       d.tx_hash, d.tx_index, d.sender, d.root_to, d.root_wei, d.tx_ok,
       d.trace_path, d.trace_kind, d.call_type, d.trace_ok, d.tx_success,
       d.trace_error, d.src, d.dst, d.amount_wei, d.candidate
FROM blocks b
LEFT JOIN counts c ON c.block_number=b.block_number AND c.block_hash=b.block_hash
LEFT JOIN coverage f ON f.block_number=b.block_number AND f.block_hash=b.block_hash
LEFT JOIN details d ON d.block_number=b.block_number AND d.block_hash=b.block_hash
ORDER BY b.block_number, d.tx_index, d.trace_path
```

</details>

<details>
<summary>C.sql</summary>

```sql
-- C. Top-level execution destination. All allowlisted L1 topic candidates.
-- Pair each log address with topic0 against the frozen allowlist in src.ext_dune_check.
WITH blocks AS (
    SELECT number AS block_number, hash AS block_hash, miner AS fee_recipient
    FROM ethereum.blocks
    WHERE "date"=DATE '2026-12-04' AND number BETWEEN 26559835 AND 26559934
), tx AS (
    SELECT t.block_number,t.block_hash,t.hash AS tx_hash,t."index" AS tx_index,
           t."from" AS tx_from, t."to" AS entry_contract, b.fee_recipient
    FROM ethereum.transactions t
    JOIN blocks b ON t.block_hash=b.block_hash AND t.block_number=b.block_number
    WHERE t.block_date=DATE '2026-12-04' AND t.block_number BETWEEN 26559835 AND 26559934
      AND t.success AND t."to"=0x22330d953ae5b6e67cb0251cb55fdaa0f6b00005
), frames AS (
    SELECT f.block_hash, f.tx_hash, f.trace_address, f."from" AS caller, f.type, f.call_type,
           f.value, f.success, f.tx_success, f.error,
           CASE WHEN f.type='suicide' THEN coalesce(f.refund_address,f."to")
                WHEN f.type='create' THEN f.address ELSE f."to" END AS dst,
           IF(f.type='suicide',coalesce(f.address,f."from"),f."from") AS src,
           t.fee_recipient,
           array_agg(IF(f.success AND f.error IS NULL,NULL,f.trace_address))
             OVER (PARTITION BY f.block_hash,f.tx_hash) AS failures
    FROM ethereum.traces f JOIN tx t ON f.block_hash=t.block_hash AND f.tx_hash=t.tx_hash
    WHERE f.block_date=DATE '2026-12-04' AND f.block_number BETWEEN 26559835 AND 26559934
), deposits AS (
    SELECT block_hash,tx_hash,CAST(sum(CAST(value AS decimal(38,0))) AS varchar) AS deposit_wei,
           array_join(array_sort(array_distinct(array_agg(lower(to_hex(src))))),'|') AS payers
    FROM frames
    WHERE tx_success AND success AND error IS NULL AND value>0 AND dst=fee_recipient AND src<>fee_recipient
      AND ((type='call' AND call_type='call') OR type IN ('create','suicide'))
      AND NOT any_match(failures, p -> p IS NOT NULL AND slice(trace_address,1,cardinality(p))=p)
    GROUP BY 1,2
), events AS (
    SELECT l.block_hash,l.tx_hash,
           array_join(array_agg(lower(to_hex(l.contract_address)) || ':' || lower(to_hex(l.topic0))
                               ORDER BY l."index"),'|') AS event_keys
    FROM ethereum.logs l JOIN tx t ON l.tx_hash=t.tx_hash AND l.block_hash=t.block_hash
    WHERE l.block_date=DATE '2026-12-04' AND l.block_number BETWEEN 26559835 AND 26559934
      AND l.topic0 IN (
          0x1547a878dc89ad3c367b6338b4be6a65a5dd74fb77ae044da1e8747ef1f4f62f,
          0x2a1f12d996f530f89d8038aa293f9fde81cac44b6dfd6225e3358d09b78a4a37,
          0x8246cc71ab01533b5bebc672a636df812f10637ad720797319d5741d5ebb3962,
          0x85258d09e1e4ef299ff3fc11e74af99563f022d21f3f940db982229dc2a3358c,
          0xa4946ede45d0c6f06a0f5ce92c9ad3b4751452d2fe0e25010783bcab57a67e41,
          0xb137b989b9fd54b984273db8f16364f52f383aaca56076a320c1896e9fc2dad9,
          0xd5b01f148b35d6069b626af105bf8881bc2e30ee1ce3de4630903abab0ba8580,
          0xe413a321e8681d831f4dbccbca790d2952b56f977908e45be37335533e005286
      )
    GROUP BY 1,2
)
SELECT t.*,coalesce(d.deposit_wei,'0') AS deposit_wei, d.payers, e.event_keys
FROM tx t
LEFT JOIN deposits d ON d.block_hash=t.block_hash AND d.tx_hash=t.tx_hash
LEFT JOIN events e ON e.block_hash=t.block_hash AND e.tx_hash=t.tx_hash
ORDER BY t.block_number,t.tx_index
```

</details>

<details>
<summary>D.sql</summary>

```sql
-- D. Only parties to B and C observations. Never merge identities from this lookup.
WITH wanted(address) AS (VALUES
    (0x149b41b1e4c00b5f9aa34b14fd9f84cfd2f014e5),
    (0x22330d953ae5b6e67cb0251cb55fdaa0f6b00005),
    (0x22cb221cae98d6097082c80158b1472c45fed729),
    (0x3038400cb371731a6dc4882920c5a274cc9ba923),
    (0x41675c099f32341bf84bfc5382af534df5c7461a),
    (0x4838b106fce9647bdf1e7877bf73ce8b0bad5f97),
    (0x68e856ba729ba60d71c615257d002d97678aa3c9),
    (0x6cdc112445e144c6e928d6eeecfd4fe00019e737),
    (0x6f113bd9dc35f85cc413b4fd8827629323d9bf44),
    (0x7e8f8451dab2c0170d93f95f544f00ed9f733523),
    (0x820732f80aa3c373c03d33e2db793d8576df9081),
    (0x889134f39133933c5545b758222004ea68876e70),
    (0x8d64d775efe48c75d5dff5b3e7f58c6f384a1e05),
    (0x8e9344c213307b50962b5e932c532f7362bb9ab2),
    (0x8eb0a0edd2414e10799fa34098304b41d56412b1),
    (0x900011855fd531eb109eb510ef57e75dfdd10c7e),
    (0x94002041773fa71b61f6b9fa35c3d5933ae7ccf8),
    (0x94b1f9f2666638da7440698d74f9d54e2683c5cf),
    (0x979159f671779a9be573c8a1217ddbe9990e24f9),
    (0xa2727530e267fee8b788ec897161fe45f2625c20),
    (0xabd200536588e5498236852bcdd06866f99ca990),
    (0xbef7b36845ca31045e86d0b46dbcac4e6752a9ce),
    (0xcea67d35f2d5361a73d2a02aa8c7a4eafb93dcb5),
    (0xcfc44b5908323e84f4fe234ebb96a283c44f1ee6),
    (0xd51ba7fd5f55d38990af073f0b3da74cbd9ab6ff),
    (0xdadb0d80178819f2319190d340ce9a924f783711),
    (0xe476367785bc9dcec25d415201e191d22f75f286),
    (0xf915f736054571a74c33c30688f361703d1be17b),
    (0xfeeeeee0e9c10f0484111144ba82788e0b550d91),
    (0xfeeeeee44046c3f61a8cc081e0918ef0de0a7ffc),
    (0xfeeeeeeaea9b3ce71ce8a252aaa11d2dc439cc69)
), creates AS (
    SELECT c.address,c.block_time,c.block_number,c.tx_hash,c."from" AS deployer
    FROM ethereum.creation_traces c JOIN wanted w ON c.address=w.address
    WHERE c.block_number<=26559934
), labels AS (
    SELECT address,name,category,source,model_name,created_at,updated_at
    FROM labels.addresses WHERE blockchain='ethereum' AND address IN (SELECT address FROM wanted)
), owners AS (
    SELECT a.address,a.owner_key,d.name AS entity,a.source AS owner_source,a.source_website,
           a.created_at AS owner_created,a.updated_at AS owner_updated
    FROM labels.owner_addresses a LEFT JOIN labels.owner_details d ON a.owner_key=d.owner_key
    WHERE a.blockchain='ethereum' AND a.address IN (SELECT address FROM wanted)
)
SELECT w.address,c.block_time,c.block_number,c.tx_hash,c.deployer,
       l.name,l.category,l.source,l.model_name,l.created_at,l.updated_at,
       o.owner_key,o.entity,o.owner_source,o.source_website,o.owner_created,o.owner_updated
FROM wanted w LEFT JOIN creates c ON c.address=w.address
LEFT JOIN labels l ON l.address=w.address LEFT JOIN owners o ON o.address=w.address
ORDER BY w.address,c.block_number,l.name,l.source,o.owner_key
```

</details>

<details>
<summary>E.sql</summary>

```sql
-- E. Only the 98 prior blocks without the two archived receipt regressions.
WITH blocks AS (
    SELECT number AS block_number, hash AS block_hash, miner AS fee_recipient
    FROM ethereum.blocks
    WHERE "date"=DATE '2025-10-10' AND number BETWEEN 23549919 AND 23550018 AND number NOT IN (23549963,23549975)
), logs AS (
    SELECT block_number,block_hash,tx_hash,tx_index,contract_address,topic0,topic1,topic2
    FROM ethereum.logs
    WHERE block_date=DATE '2025-10-10' AND block_number BETWEEN 23549919 AND 23550018
      AND block_number NOT IN (23549963,23549975)
      AND ((contract_address=0x87870bca3f3fd6335c3f4ce8392d69350b4fa4e2
            AND topic0=0xe413a321e8681d831f4dbccbca790d2952b56f977908e45be37335533e005286)
        OR (contract_address IN (0xc3d688b66703497daa19211eedff47f25384cdc3,0x3afdc9bca9213a35503b077a6072f3d0d5ab0840)
            AND topic0 IN (0x1547a878dc89ad3c367b6338b4be6a65a5dd74fb77ae044da1e8747ef1f4f62f,
                           0xf891b2a411b0e66a5f0a6ff1368670fefa287a13f541eb633a386a1a9cc7046b)))
), tx AS (
    SELECT l.block_number,l.block_hash,l.tx_hash,l.tx_index,b.fee_recipient,
           count_if(l.contract_address=0x87870bca3f3fd6335c3f4ce8392d69350b4fa4e2) AS aave_events,
           count_if(l.topic0=0x1547a878dc89ad3c367b6338b4be6a65a5dd74fb77ae044da1e8747ef1f4f62f) AS absorb_events,
           count_if(l.topic0=0xf891b2a411b0e66a5f0a6ff1368670fefa287a13f541eb633a386a1a9cc7046b) AS buy_events,
           count_if((l.contract_address=0x87870bca3f3fd6335c3f4ce8392d69350b4fa4e2 AND substr(l.topic1,13)=0x514910771af9ca656af840dff83e8264ecf986ca)
             OR (l.topic0=0xf891b2a411b0e66a5f0a6ff1368670fefa287a13f541eb633a386a1a9cc7046b AND substr(l.topic2,13)=0x514910771af9ca656af840dff83e8264ecf986ca)) AS link_events
    FROM logs l JOIN blocks b ON l.block_hash=b.block_hash AND l.block_number=b.block_number
    GROUP BY 1,2,3,4,5
), frames AS (
    SELECT f.block_hash, f.tx_hash, f.trace_address, f."from" AS caller, f.type, f.call_type,
           f.value, f.success, f.tx_success, f.error,
           CASE WHEN f.type='suicide' THEN coalesce(f.refund_address,f."to")
                WHEN f.type='create' THEN f.address ELSE f."to" END AS dst,
           IF(f.type='suicide',coalesce(f.address,f."from"),f."from") AS src,
           t.fee_recipient,
           array_agg(IF(f.success AND f.error IS NULL,NULL,f.trace_address))
             OVER (PARTITION BY f.block_hash,f.tx_hash) AS failures
    FROM ethereum.traces f JOIN tx t ON f.block_hash=t.block_hash AND f.tx_hash=t.tx_hash
    WHERE f.block_date=DATE '2025-10-10' AND f.block_number BETWEEN 23549919 AND 23550018
      AND f.block_number NOT IN (23549963,23549975)
), deposits AS (
    SELECT block_hash,tx_hash,CAST(sum(CAST(value AS decimal(38,0))) AS varchar) AS deposit_wei,
           array_join(array_sort(array_distinct(array_agg(lower(to_hex(src))))),'|') AS payers
    FROM frames
    WHERE tx_success AND success AND error IS NULL AND value>0 AND dst=fee_recipient AND src<>fee_recipient
      AND ((type='call' AND call_type='call') OR type IN ('create','suicide'))
      AND NOT any_match(failures, p -> p IS NOT NULL AND slice(trace_address,1,cardinality(p))=p)
    GROUP BY 1,2
)
SELECT b.block_number,b.block_hash,b.fee_recipient,t.tx_hash,t.tx_index,
       t.aave_events,t.absorb_events,t.buy_events,t.link_events,coalesce(d.deposit_wei,'0') AS deposit_wei
FROM blocks b LEFT JOIN tx t ON t.block_hash=b.block_hash
LEFT JOIN deposits d ON d.tx_hash=t.tx_hash AND d.block_hash=t.block_hash
ORDER BY b.block_number,t.tx_index
```

</details>

<details>
<summary>F.sql</summary>

```sql
-- F. All canonical event blocks. Aggregate successful external and internal ETH once by tx.
WITH blocks AS (
    SELECT number AS block_number,hash AS block_hash,miner AS fee_recipient,gas_used,base_fee_per_gas
    FROM ethereum.blocks
    WHERE "date"=DATE '2026-12-04' AND number BETWEEN 26559835 AND 26559934
), tx AS (
    SELECT t.block_hash,t.hash AS tx_hash,b.fee_recipient,t.gas_used,
           CAST(t.gas_used AS decimal(38,0))*(t.gas_price-b.base_fee_per_gas) AS priority_wei
    FROM ethereum.transactions t JOIN blocks b ON t.block_hash=b.block_hash
    WHERE t.block_date=DATE '2026-12-04' AND t.block_number BETWEEN 26559835 AND 26559934
), frames AS (
    SELECT f.block_hash, f.tx_hash, f.trace_address, f."from" AS caller, f.type, f.call_type,
           f.value, f.success, f.tx_success, f.error,
           CASE WHEN f.type='suicide' THEN coalesce(f.refund_address,f."to")
                WHEN f.type='create' THEN f.address ELSE f."to" END AS dst,
           IF(f.type='suicide',coalesce(f.address,f."from"),f."from") AS src,
           t.fee_recipient,
           array_agg(IF(f.success AND f.error IS NULL,NULL,f.trace_address))
             OVER (PARTITION BY f.block_hash,f.tx_hash) AS failures
    FROM ethereum.traces f JOIN tx t ON f.block_hash=t.block_hash AND f.tx_hash=t.tx_hash
    WHERE f.block_date=DATE '2026-12-04' AND f.block_number BETWEEN 26559835 AND 26559934
), deposits AS (
    SELECT block_hash,tx_hash,CAST(sum(CAST(value AS decimal(38,0))) AS varchar) AS deposit_wei,
           array_join(array_sort(array_distinct(array_agg(lower(to_hex(src))))),'|') AS payers
    FROM frames
    WHERE tx_success AND success AND error IS NULL AND value>0 AND dst=fee_recipient AND src<>fee_recipient
      AND ((type='call' AND call_type='call') OR type IN ('create','suicide'))
      AND NOT any_match(failures, p -> p IS NOT NULL AND slice(trace_address,1,cardinality(p))=p)
    GROUP BY 1,2
), totals AS (
    SELECT t.block_hash,count(*) AS transactions,sum(t.gas_used) AS tx_gas,
           sum(t.priority_wei) AS p_wei,count_if(t.priority_wei<0 OR t.priority_wei IS NULL) AS bad_price,
           count(d.tx_hash) AS dep_tx_count,coalesce(sum(CAST(d.deposit_wei AS decimal(38,0))),0) AS dep_wei
    FROM tx t LEFT JOIN deposits d ON d.block_hash=t.block_hash AND d.tx_hash=t.tx_hash
    GROUP BY 1
)
SELECT b.block_number,b.block_hash,b.fee_recipient,b.base_fee_per_gas,b.gas_used,s.tx_gas,s.transactions,
       s.bad_price,s.dep_tx_count,CAST(s.dep_wei AS varchar) AS dep_wei,CAST(s.p_wei AS varchar) AS p_wei,
       CAST(s.dep_wei+s.p_wei AS varchar) AS v_wei
FROM blocks b LEFT JOIN totals s ON b.block_hash=s.block_hash ORDER BY b.block_number
```

</details>

<details>
<summary>G1.sql</summary>

```sql
-- Canonical block values and positive direct ETH receipts. No transaction-level exports.
-- entry = event L1 execution address, remainder = every other destination including creates.
-- Counts for the ECDF are in ascending event block-number order, including ties.
WITH b AS (
    SELECT number AS n,hash AS bh,miner AS fr,gas_used,base_fee_per_gas AS base
    FROM ethereum.blocks
    WHERE "date" BETWEEN DATE '2026-11-06' AND DATE '2026-11-07' AND time >= TIMESTAMP '2026-11-06 22:38:49' AND time < TIMESTAMP '2026-11-07 22:38:49'
), tr AS (
    SELECT f.block_hash,f.tx_hash,f.trace_address,f.success,f.error,f.value,
           IF(f.type='suicide',coalesce(f.address,f."from"),f."from") AS src,b.fr
    FROM ethereum.traces f JOIN b ON f.block_hash=b.bh
    WHERE f.block_date BETWEEN DATE '2026-11-06' AND DATE '2026-11-07' AND f.block_time >= TIMESTAMP '2026-11-06 22:38:49' AND f.block_time < TIMESTAMP '2026-11-07 22:38:49'
      AND f.tx_success AND (f.success IS NOT TRUE OR f.error IS NOT NULL OR
            (f.value>0 AND ((f.type='call' AND f.call_type='call') OR f.type IN ('create','suicide'))
             AND (CASE WHEN f.type='suicide' THEN coalesce(f.refund_address,f."to")
                       WHEN f.type='create' THEN f.address ELSE f."to" END)=b.fr))
), paths AS (
    SELECT *,array_agg(IF(success AND error IS NULL,NULL,trace_address))
             OVER (PARTITION BY block_hash,tx_hash) AS failures
    FROM tr
), dep AS (
    SELECT block_hash,tx_hash,sum(CAST(value AS decimal(38,0))) AS wei
    FROM paths
    WHERE success AND error IS NULL AND src<>fr
      AND NOT any_match(failures,p -> p IS NOT NULL AND slice(trace_address,1,cardinality(p))=p)
    GROUP BY 1,2
), payments AS (
    SELECT b.n,b.fr,b.gas_used AS block_gas,t.gas_used AS tx_gas,
           CAST(t.gas_used AS decimal(38,0))*(t.gas_price-b.base) AS priority,
           d.wei,IF(d.wei>0 AND t."to" IN (
        0x0000000000d3c71f9d0a31e2f2139da1ca37b599,
        0x00000f91109c4d0007e90000d9facad5298a0cac,
        0x00acd5005200e7009beb000000e35e1e002b5565,
        0x05208eb95846a6c32f4e9e89a137ee5317f3e52c,
        0x09b4df50c3e2aa81c8e73fd5814d7ae3bbd635ff,
        0x0ab2e0b0aef4bb6291abbd0e24760cba12b8aec3,
        0x0b381f169319464115843861194e60f04418b56e,
        0x0c7e456d79daf167bf6019929fe42f9f7f9850da,
        0x0c9a3dd6b8f28529d72d7f9ce918d493519ee383,
        0x0cab9af0ecfc663e55bb850089ebf6af1bbf46de,
        0x1a0bdb81e2b869709a785125955344239f75ddc4,
        0x22330d953ae5b6e67cb0251cb55fdaa0f6b00005,
        0x255f5640c45edd611db6145a7638ad15e845be6b,
        0x2a3a270877f8ce747fd220659b2d8f8997d1f788,
        0x2ae6a0609bd5eee96806e80cd13daec3ade7aa3c,
        0x2b3bb92246b3a516286523f5d740179928fc45e3,
        0x2f58c31578c6d8cd481d2e49a8e511d42ee54992,
        0x36331e299247e5d0d3261e1d9852f6e0cffee95c,
        0x36d2572e326432d80b79ce3f1d404c7154d2237c,
        0x3a3afa84e98dc97fdc1e4894475a66bd7f3cea79,
        0x3bf88fcc6ef008df2b2d2bafee3a529652bf5e68,
        0x41e8e31ee3f52c3b9f5a971c0c7be27950b9732e,
        0x42180d6de102232fa65f8b62d16d7e5c2154d759,
        0x43d7e877dfa4bc9c65964dd32e30529af1502a9a,
        0x4425362d49f5649f48a1ab5d998b26618420b338,
        0x4767de2b71b8a8935384237ebf9506cca950aa40,
        0x4a00d2e63732932d00f3005c006141fe85000000,
        0x5200817264406833f00d19f5c99f4b88c795cd8d,
        0x523bc938404c4c3aceb6911be1725fdf33cdc8e0,
        0x5289fe26e15200d168d079879c13b1630d68e3fd,
        0x54579aec48060bfb66646fa5182b0c69bc83f38d,
        0x559cedf006cd7753bdc6fcc674611c458c92ce4a,
        0x5ec72d014d76bed6da4900b0f5b94703c8952811,
        0x6338afee3ff32599bff2ce3d8b7604bd6d6a41a7,
        0x69127398f02d2abdefcffa4580cd9584a637493c,
        0x6b007e69ef0375be6347f7d1a2607e0fa271643e,
        0x6d14fddf20c92f76ebfc62b41c1fc129cebb030c,
        0x75984cc09f1afcdd8afcc83911b6b132d7a66976,
        0x789e3f3cad898948759402b347d1d1e007f93f79,
        0x7cc79ab7b0b7f45ecf8b52a22a8b50e53d5b3311,
        0x812a3bef79ac1c31f589db9fd19feee436b8eaf3,
        0x81463b0f960f247f704377661ec81c1fd65b5128,
        0x871b243dd3a0f1e1c48921c0c619d9e01594919f,
        0x910b47bec380a9b85121afd374863a45eb889194,
        0x911b4d96779511ff47e2c1c2aa1c77085683e2e6,
        0x9295dceaffe31db39db3ea0d51ab939bbb94928f,
        0x93c5b86d3fa24176c5b8a9570bc13b4160642af5,
        0x95e85198e8f28cba099f201adc34237cb329c9e3,
        0x97306d632c7f78fd9b09995492f8c6b7b7ea3671,
        0x98a21b062201625bfece632f86eb524e08fc22ef,
        0x9a86788d69f0096557a70bc14be9cfcfd475b376,
        0x9de5fdfad142236177af28c18f03c13b4d88827f,
        0x9fe22930913648a066d83b6d5c3b0057069fabeb,
        0xa0000470c3e42e9ecc0ddf083cdce04c6c344457,
        0xa1d7b03f40c33593abb4e7312b77f7ccc9986200,
        0xa313d5536bd06237ab0493b80f836aff5510dcc6,
        0xa7d9aa8a4fcdb39427d567ed4692276b4bf08649,
        0xa8fcef0f8959befccd10060df57e51fad3fb44cc,
        0xaa700e1ea7dadb5d426fab0b70f88013c2cd13bc,
        0xae6366f96f90ccec1cd604266955869308d0f17c,
        0xb3bf69e6abc6fe12dbd6e5013c933a6baf828aa1,
        0xb75916e964a77faedeec582de84c09b554781080,
        0xb82aac6aecc9a8edf12345a3b1ec874575da97d4,
        0xbc034f2327b1d2fc51fe9e197dbc35c17f592672,
        0xbd32122bad41a09f2405bb374a83877d8245079c,
        0xbee7497e934d5f956fac391990085eecb4ac352d,
        0xcb19b762b37e09803e32d4c7b95b4f8cefc70ce0,
        0xd12810b19b596347a3afac206d3ca65d08594b3f,
        0xd1c6aca7ea7ed44e1873dafa054c28ceb690c7eb,
        0xd5032f5ea88cf8b74266ce9419abc841cc4c9660,
        0xd5fd6d3eeb669dcdd3d8bf78c2745fc920de39ba,
        0xdaac883cb7b45ef3a44899a5f335575211ef5fa4,
        0xe2536231fc1512babc8c856ad7499830a936bdd9,
        0xe31c6ab57f79de7b94277fcd577786ea3c2fdb00,
        0xe51c5ac675a17948f3caa6b90507725c6adb9721,
        0xe54598cd08eaf3f5fbbf3378aa3d011d448fccd2,
        0xe7b0855437d36a29d8ff806d29be78338a35645b,
        0xf000042d2b48921c234f15d167e7874f594f303e,
        0xf187dc07da836cf81d303e0f59c1609ec5f82b46,
        0xf2926bb3c5bccd7364920ffadad1dcfa6347ba4c,
        0xf87c2f3c4126f64df992c91c7fb508bf19f23dc2,
        0xf9e1e13eab80074cdb4d6dde0f1c6b7826e7e00a,
        0xfa653acca123c3d4af1f5f24daf8cf57de963beb,
        0xfe6e8f41f37e5ae914e830637260d4f222cb91b4
    ),t."to") AS unit
    FROM b LEFT JOIN ethereum.transactions t
      ON b.bh=t.block_hash AND t.block_date BETWEEN DATE '2026-11-06' AND DATE '2026-11-07'
      AND t.block_time >= TIMESTAMP '2026-11-06 22:38:49' AND t.block_time < TIMESTAMP '2026-11-07 22:38:49'
    LEFT JOIN dep d ON d.block_hash=t.block_hash AND d.tx_hash=t.hash
), block_units AS (
    SELECT n,fr,unit,grouping(unit) AS whole,
           count(wei) AS paid_tx,coalesce(sum(wei),0) AS direct,
           coalesce(sum(wei),0)+coalesce(sum(IF(grouping_flag=1,priority,0)),0) AS with_tip,
           coalesce(sum(wei),0)+coalesce(sum(priority),0) AS amount,
           coalesce(sum(tx_gas),0)<>max(block_gas) OR count_if(priority IS NULL OR priority<0)>0 AS bad
    FROM (SELECT *,IF(wei>0,1,0) AS grouping_flag FROM payments)
    GROUP BY GROUPING SETS ((n,fr),(n,fr,unit))
), summary AS (
    SELECT grouping(fr) AS all_fr,fr,whole,unit,min(n) AS first_block,max(n) AS last_block,
           count(*) AS blocks,sum(paid_tx) AS deposit_tx,sum(direct) AS dep_wei,sum(with_tip) AS dep_plus_tip_wei,
           sum(amount) AS v_sum_wei,count_if(bad) AS bad_blocks,
           min(amount) AS v_min_wei,max(amount) AS v_max_wei,
           IF(grouping(fr)=1 AND whole=1,array_join(ARRAY[
        count_if(amount <= DECIMAL '25846965996868981'),
        count_if(amount <= DECIMAL '6246660743279825'),
        count_if(amount <= DECIMAL '82260595202771724'),
        count_if(amount <= DECIMAL '4913833265884763298'),
        count_if(amount <= DECIMAL '39074505079022478'),
        count_if(amount <= DECIMAL '28709605929785842'),
        count_if(amount <= DECIMAL '479462975805203711'),
        count_if(amount <= DECIMAL '7320581440158136042'),
        count_if(amount <= DECIMAL '33479887566742674'),
        count_if(amount <= DECIMAL '4387809941568551081'),
        count_if(amount <= DECIMAL '271508626016388572481'),
        count_if(amount <= DECIMAL '59214416638649851659'),
        count_if(amount <= DECIMAL '16535052894592907377'),
        count_if(amount <= DECIMAL '17764776520929855206'),
        count_if(amount <= DECIMAL '1365930931047905026'),
        count_if(amount <= DECIMAL '336148389012064933'),
        count_if(amount <= DECIMAL '727481453604384742'),
        count_if(amount <= DECIMAL '390244671968850181'),
        count_if(amount <= DECIMAL '454163585289367518'),
        count_if(amount <= DECIMAL '175104025563446677'),
        count_if(amount <= DECIMAL '182495860657116324'),
        count_if(amount <= DECIMAL '51829978132817387'),
        count_if(amount <= DECIMAL '42254786171009381'),
        count_if(amount <= DECIMAL '124503586735865131'),
        count_if(amount <= DECIMAL '108283821665096341'),
        count_if(amount <= DECIMAL '64922271831289769'),
        count_if(amount <= DECIMAL '61103406604796681'),
        count_if(amount <= DECIMAL '41936314830911311'),
        count_if(amount <= DECIMAL '659655119794496512'),
        count_if(amount <= DECIMAL '311839313567673250'),
        count_if(amount <= DECIMAL '316379334536773560141'),
        count_if(amount <= DECIMAL '2497251699100757974'),
        count_if(amount <= DECIMAL '190194209349391960'),
        count_if(amount <= DECIMAL '2554823592457117903'),
        count_if(amount <= DECIMAL '1563370859780941449'),
        count_if(amount <= DECIMAL '158156268570765226207'),
        count_if(amount <= DECIMAL '95072474837692989390'),
        count_if(amount <= DECIMAL '44229485622187727903'),
        count_if(amount <= DECIMAL '11889409901932364431'),
        count_if(amount <= DECIMAL '3542165438042977553'),
        count_if(amount <= DECIMAL '348023047338506319227'),
        count_if(amount <= DECIMAL '73136189127734237636'),
        count_if(amount <= DECIMAL '45558930027575195107'),
        count_if(amount <= DECIMAL '687367117191616772'),
        count_if(amount <= DECIMAL '91687335434088123168'),
        count_if(amount <= DECIMAL '85833974298372621053'),
        count_if(amount <= DECIMAL '151582504055469353410'),
        count_if(amount <= DECIMAL '35414109966802056179'),
        count_if(amount <= DECIMAL '55553338569599294424'),
        count_if(amount <= DECIMAL '38719202988523513181'),
        count_if(amount <= DECIMAL '29640967781628245963'),
        count_if(amount <= DECIMAL '75280649567263022574'),
        count_if(amount <= DECIMAL '783009740637929772'),
        count_if(amount <= DECIMAL '72116528408027146142'),
        count_if(amount <= DECIMAL '97461441447057552827'),
        count_if(amount <= DECIMAL '86856361870244735182'),
        count_if(amount <= DECIMAL '275029805593850458483'),
        count_if(amount <= DECIMAL '72302125027916393041'),
        count_if(amount <= DECIMAL '42654784356083505221'),
        count_if(amount <= DECIMAL '51551565546777792223'),
        count_if(amount <= DECIMAL '22126618488277621305'),
        count_if(amount <= DECIMAL '42870598236977568790'),
        count_if(amount <= DECIMAL '26105651934611690545'),
        count_if(amount <= DECIMAL '23032370500159409696'),
        count_if(amount <= DECIMAL '46832838467548040428'),
        count_if(amount <= DECIMAL '9161853945473615768'),
        count_if(amount <= DECIMAL '89862131480620558565'),
        count_if(amount <= DECIMAL '83462202585119278141'),
        count_if(amount <= DECIMAL '24471554946352027157'),
        count_if(amount <= DECIMAL '8592947840597304436'),
        count_if(amount <= DECIMAL '2478819352844131877'),
        count_if(amount <= DECIMAL '779396067852749519'),
        count_if(amount <= DECIMAL '1616954219766188030'),
        count_if(amount <= DECIMAL '1774657681857159591'),
        count_if(amount <= DECIMAL '5173492479501393994'),
        count_if(amount <= DECIMAL '52384273519811189913'),
        count_if(amount <= DECIMAL '951005581755206659'),
        count_if(amount <= DECIMAL '1046598093939110408'),
        count_if(amount <= DECIMAL '836591774892278708'),
        count_if(amount <= DECIMAL '20484736282712670'),
        count_if(amount <= DECIMAL '2181322159971276659'),
        count_if(amount <= DECIMAL '1838895483743386377'),
        count_if(amount <= DECIMAL '156508512456505191129'),
        count_if(amount <= DECIMAL '1643997837812042778'),
        count_if(amount <= DECIMAL '3203937689523352026'),
        count_if(amount <= DECIMAL '7656012751066729218'),
        count_if(amount <= DECIMAL '21982942218961193156'),
        count_if(amount <= DECIMAL '19775940674389142967'),
        count_if(amount <= DECIMAL '3218225241425425342'),
        count_if(amount <= DECIMAL '7051961664993524738'),
        count_if(amount <= DECIMAL '11889679809724106481'),
        count_if(amount <= DECIMAL '14330877632338754621'),
        count_if(amount <= DECIMAL '19244023211397287403'),
        count_if(amount <= DECIMAL '6796358553745988999'),
        count_if(amount <= DECIMAL '29234165276807731159'),
        count_if(amount <= DECIMAL '36055882052321962681'),
        count_if(amount <= DECIMAL '10321529546094890727'),
        count_if(amount <= DECIMAL '16642801906143657396'),
        count_if(amount <= DECIMAL '2257980749037720782'),
        count_if(amount <= DECIMAL '2143954088505119887')
           ],'|')) AS ecdf_counts
    FROM block_units
    WHERE whole=1 OR paid_tx>0
    GROUP BY GROUPING SETS ((fr,whole,unit),(whole,unit))
)
SELECT CASE WHEN all_fr=1 THEN 'all' WHEN whole=1 THEN 'fr'
            WHEN unit IS NULL THEN 'remainder' ELSE 'entry' END AS scope,
       fr,unit,first_block,last_block,blocks,deposit_tx,
       CAST(dep_wei AS varchar) AS dep_wei,CAST(dep_plus_tip_wei AS varchar) AS dep_plus_tip_wei,
       IF(whole=1,CAST(v_sum_wei AS varchar)) AS v_sum_wei,IF(whole=1,bad_blocks) AS bad_blocks,
       IF(whole=1,CAST(v_min_wei AS varchar)) AS v_min_wei,IF(whole=1,CAST(v_max_wei AS varchar)) AS v_max_wei,
       ecdf_counts
FROM summary WHERE all_fr=0 OR whole=1 ORDER BY 1,2,3
```

</details>

<details>
<summary>G1a.sql</summary>

```sql
-- Canonical block values and positive direct ETH receipts. No transaction-level exports.
-- entry = event L1 execution address, remainder = every other destination including creates.
-- Counts for the ECDF are in ascending event block-number order, including ties.
WITH b AS (
    SELECT number AS n,hash AS bh,miner AS fr,gas_used,base_fee_per_gas AS base
    FROM ethereum.blocks
    WHERE "date" BETWEEN DATE '2026-11-06' AND DATE '2026-11-07' AND time >= TIMESTAMP '2026-11-06 22:38:49' AND time < TIMESTAMP '2026-11-07 22:38:49'
), tr AS (
    SELECT f.block_hash,f.tx_hash,f.trace_address,f.success,f.error,f.value,
           IF(f.type='suicide',coalesce(f.address,f."from"),f."from") AS src,b.fr
    FROM ethereum.traces f JOIN b ON f.block_hash=b.bh
    WHERE f.block_date BETWEEN DATE '2026-11-06' AND DATE '2026-11-07' AND f.block_time >= TIMESTAMP '2026-11-06 22:38:49' AND f.block_time < TIMESTAMP '2026-11-07 22:38:49'
      AND f.tx_success AND (NOT coalesce(f.success,false) OR f.error IS NOT NULL OR
            (f.value>0 AND ((f.type='call' AND f.call_type='call') OR f.type IN ('create','suicide'))
             AND (CASE WHEN f.type='suicide' THEN coalesce(f.refund_address,f."to")
                       WHEN f.type='create' THEN f.address ELSE f."to" END)=b.fr))
), paths AS (
    SELECT *,array_agg(IF(success AND error IS NULL,NULL,trace_address))
             OVER (PARTITION BY block_hash,tx_hash) AS failures
    FROM tr
), dep AS (
    SELECT block_hash,tx_hash,sum(CAST(value AS decimal(38,0))) AS wei
    FROM paths
    WHERE success AND error IS NULL AND src<>fr
      AND NOT any_match(failures,p -> p IS NOT NULL AND slice(trace_address,1,cardinality(p))=p)
    GROUP BY 1,2
), payments AS (
    SELECT b.n,b.fr,b.gas_used AS block_gas,t.gas_used AS tx_gas,
           CAST(t.gas_used AS decimal(38,0))*(t.gas_price-b.base) AS priority,
           d.wei,IF(d.wei>0 AND t."to" IN (
        0x0000000000d3c71f9d0a31e2f2139da1ca37b599,
        0x00000f91109c4d0007e90000d9facad5298a0cac,
        0x00acd5005200e7009beb000000e35e1e002b5565,
        0x05208eb95846a6c32f4e9e89a137ee5317f3e52c,
        0x09b4df50c3e2aa81c8e73fd5814d7ae3bbd635ff,
        0x0ab2e0b0aef4bb6291abbd0e24760cba12b8aec3,
        0x0b381f169319464115843861194e60f04418b56e,
        0x0c7e456d79daf167bf6019929fe42f9f7f9850da,
        0x0c9a3dd6b8f28529d72d7f9ce918d493519ee383,
        0x0cab9af0ecfc663e55bb850089ebf6af1bbf46de,
        0x1a0bdb81e2b869709a785125955344239f75ddc4,
        0x22330d953ae5b6e67cb0251cb55fdaa0f6b00005,
        0x255f5640c45edd611db6145a7638ad15e845be6b,
        0x2a3a270877f8ce747fd220659b2d8f8997d1f788,
        0x2ae6a0609bd5eee96806e80cd13daec3ade7aa3c,
        0x2b3bb92246b3a516286523f5d740179928fc45e3,
        0x2f58c31578c6d8cd481d2e49a8e511d42ee54992,
        0x36331e299247e5d0d3261e1d9852f6e0cffee95c,
        0x36d2572e326432d80b79ce3f1d404c7154d2237c,
        0x3a3afa84e98dc97fdc1e4894475a66bd7f3cea79,
        0x3bf88fcc6ef008df2b2d2bafee3a529652bf5e68,
        0x41e8e31ee3f52c3b9f5a971c0c7be27950b9732e,
        0x42180d6de102232fa65f8b62d16d7e5c2154d759,
        0x43d7e877dfa4bc9c65964dd32e30529af1502a9a,
        0x4425362d49f5649f48a1ab5d998b26618420b338,
        0x4767de2b71b8a8935384237ebf9506cca950aa40,
        0x4a00d2e63732932d00f3005c006141fe85000000,
        0x5200817264406833f00d19f5c99f4b88c795cd8d,
        0x523bc938404c4c3aceb6911be1725fdf33cdc8e0,
        0x5289fe26e15200d168d079879c13b1630d68e3fd,
        0x54579aec48060bfb66646fa5182b0c69bc83f38d,
        0x559cedf006cd7753bdc6fcc674611c458c92ce4a,
        0x5ec72d014d76bed6da4900b0f5b94703c8952811,
        0x6338afee3ff32599bff2ce3d8b7604bd6d6a41a7,
        0x69127398f02d2abdefcffa4580cd9584a637493c,
        0x6b007e69ef0375be6347f7d1a2607e0fa271643e,
        0x6d14fddf20c92f76ebfc62b41c1fc129cebb030c,
        0x75984cc09f1afcdd8afcc83911b6b132d7a66976,
        0x789e3f3cad898948759402b347d1d1e007f93f79,
        0x7cc79ab7b0b7f45ecf8b52a22a8b50e53d5b3311,
        0x812a3bef79ac1c31f589db9fd19feee436b8eaf3,
        0x81463b0f960f247f704377661ec81c1fd65b5128,
        0x871b243dd3a0f1e1c48921c0c619d9e01594919f,
        0x910b47bec380a9b85121afd374863a45eb889194,
        0x911b4d96779511ff47e2c1c2aa1c77085683e2e6,
        0x9295dceaffe31db39db3ea0d51ab939bbb94928f,
        0x93c5b86d3fa24176c5b8a9570bc13b4160642af5,
        0x95e85198e8f28cba099f201adc34237cb329c9e3,
        0x97306d632c7f78fd9b09995492f8c6b7b7ea3671,
        0x98a21b062201625bfece632f86eb524e08fc22ef,
        0x9a86788d69f0096557a70bc14be9cfcfd475b376,
        0x9de5fdfad142236177af28c18f03c13b4d88827f,
        0x9fe22930913648a066d83b6d5c3b0057069fabeb,
        0xa0000470c3e42e9ecc0ddf083cdce04c6c344457,
        0xa1d7b03f40c33593abb4e7312b77f7ccc9986200,
        0xa313d5536bd06237ab0493b80f836aff5510dcc6,
        0xa7d9aa8a4fcdb39427d567ed4692276b4bf08649,
        0xa8fcef0f8959befccd10060df57e51fad3fb44cc,
        0xaa700e1ea7dadb5d426fab0b70f88013c2cd13bc,
        0xae6366f96f90ccec1cd604266955869308d0f17c,
        0xb3bf69e6abc6fe12dbd6e5013c933a6baf828aa1,
        0xb75916e964a77faedeec582de84c09b554781080,
        0xb82aac6aecc9a8edf12345a3b1ec874575da97d4,
        0xbc034f2327b1d2fc51fe9e197dbc35c17f592672,
        0xbd32122bad41a09f2405bb374a83877d8245079c,
        0xbee7497e934d5f956fac391990085eecb4ac352d,
        0xcb19b762b37e09803e32d4c7b95b4f8cefc70ce0,
        0xd12810b19b596347a3afac206d3ca65d08594b3f,
        0xd1c6aca7ea7ed44e1873dafa054c28ceb690c7eb,
        0xd5032f5ea88cf8b74266ce9419abc841cc4c9660,
        0xd5fd6d3eeb669dcdd3d8bf78c2745fc920de39ba,
        0xdaac883cb7b45ef3a44899a5f335575211ef5fa4,
        0xe2536231fc1512babc8c856ad7499830a936bdd9,
        0xe31c6ab57f79de7b94277fcd577786ea3c2fdb00,
        0xe51c5ac675a17948f3caa6b90507725c6adb9721,
        0xe54598cd08eaf3f5fbbf3378aa3d011d448fccd2,
        0xe7b0855437d36a29d8ff806d29be78338a35645b,
        0xf000042d2b48921c234f15d167e7874f594f303e,
        0xf187dc07da836cf81d303e0f59c1609ec5f82b46,
        0xf2926bb3c5bccd7364920ffadad1dcfa6347ba4c,
        0xf87c2f3c4126f64df992c91c7fb508bf19f23dc2,
        0xf9e1e13eab80074cdb4d6dde0f1c6b7826e7e00a,
        0xfa653acca123c3d4af1f5f24daf8cf57de963beb,
        0xfe6e8f41f37e5ae914e830637260d4f222cb91b4
    ),t."to") AS unit
    FROM b LEFT JOIN ethereum.transactions t
      ON b.bh=t.block_hash AND t.block_date BETWEEN DATE '2026-11-06' AND DATE '2026-11-07'
      AND t.block_time >= TIMESTAMP '2026-11-06 22:38:49' AND t.block_time < TIMESTAMP '2026-11-07 22:38:49'
    LEFT JOIN dep d ON d.block_hash=t.block_hash AND d.tx_hash=t.hash
), block_units AS (
    SELECT n,fr,unit,grouping(unit) AS whole,
           count(wei) AS paid_tx,coalesce(sum(wei),0) AS direct,
           coalesce(sum(wei),0)+coalesce(sum(IF(grouping_flag=1,priority,0)),0) AS with_tip,
           coalesce(sum(wei),0)+coalesce(sum(priority),0) AS amount,
           coalesce(sum(tx_gas),0)<>max(block_gas) OR count_if(priority IS NULL OR priority<0)>0 AS bad
    FROM (SELECT *,IF(wei>0,1,0) AS grouping_flag FROM payments)
    GROUP BY GROUPING SETS ((n,fr),(n,fr,unit))
), summary AS (
    SELECT grouping(fr) AS all_fr,fr,whole,unit,min(n) AS first_block,max(n) AS last_block,
           count(*) AS blocks,sum(paid_tx) AS deposit_tx,sum(direct) AS dep_wei,sum(with_tip) AS dep_plus_tip_wei,
           sum(amount) AS v_sum_wei,count_if(bad) AS bad_blocks,
           min(amount) AS v_min_wei,max(amount) AS v_max_wei,
           IF(grouping(fr)=1 AND whole=1,array_join(ARRAY[
        count_if(amount <= DECIMAL '25846965996868981'),
        count_if(amount <= DECIMAL '6246660743279825'),
        count_if(amount <= DECIMAL '82260595202771724'),
        count_if(amount <= DECIMAL '4913833265884763298'),
        count_if(amount <= DECIMAL '39074505079022478'),
        count_if(amount <= DECIMAL '28709605929785842'),
        count_if(amount <= DECIMAL '479462975805203711'),
        count_if(amount <= DECIMAL '7320581440158136042'),
        count_if(amount <= DECIMAL '33479887566742674'),
        count_if(amount <= DECIMAL '4387809941568551081'),
        count_if(amount <= DECIMAL '271508626016388572481'),
        count_if(amount <= DECIMAL '59214416638649851659'),
        count_if(amount <= DECIMAL '16535052894592907377'),
        count_if(amount <= DECIMAL '17764776520929855206'),
        count_if(amount <= DECIMAL '1365930931047905026'),
        count_if(amount <= DECIMAL '336148389012064933'),
        count_if(amount <= DECIMAL '727481453604384742'),
        count_if(amount <= DECIMAL '390244671968850181'),
        count_if(amount <= DECIMAL '454163585289367518'),
        count_if(amount <= DECIMAL '175104025563446677'),
        count_if(amount <= DECIMAL '182495860657116324'),
        count_if(amount <= DECIMAL '51829978132817387'),
        count_if(amount <= DECIMAL '42254786171009381'),
        count_if(amount <= DECIMAL '124503586735865131'),
        count_if(amount <= DECIMAL '108283821665096341'),
        count_if(amount <= DECIMAL '64922271831289769'),
        count_if(amount <= DECIMAL '61103406604796681'),
        count_if(amount <= DECIMAL '41936314830911311'),
        count_if(amount <= DECIMAL '659655119794496512'),
        count_if(amount <= DECIMAL '311839313567673250'),
        count_if(amount <= DECIMAL '316379334536773560141'),
        count_if(amount <= DECIMAL '2497251699100757974'),
        count_if(amount <= DECIMAL '190194209349391960'),
        count_if(amount <= DECIMAL '2554823592457117903'),
        count_if(amount <= DECIMAL '1563370859780941449'),
        count_if(amount <= DECIMAL '158156268570765226207'),
        count_if(amount <= DECIMAL '95072474837692989390'),
        count_if(amount <= DECIMAL '44229485622187727903'),
        count_if(amount <= DECIMAL '11889409901932364431'),
        count_if(amount <= DECIMAL '3542165438042977553'),
        count_if(amount <= DECIMAL '348023047338506319227'),
        count_if(amount <= DECIMAL '73136189127734237636'),
        count_if(amount <= DECIMAL '45558930027575195107'),
        count_if(amount <= DECIMAL '687367117191616772'),
        count_if(amount <= DECIMAL '91687335434088123168'),
        count_if(amount <= DECIMAL '85833974298372621053'),
        count_if(amount <= DECIMAL '151582504055469353410'),
        count_if(amount <= DECIMAL '35414109966802056179'),
        count_if(amount <= DECIMAL '55553338569599294424'),
        count_if(amount <= DECIMAL '38719202988523513181'),
        count_if(amount <= DECIMAL '29640967781628245963'),
        count_if(amount <= DECIMAL '75280649567263022574'),
        count_if(amount <= DECIMAL '783009740637929772'),
        count_if(amount <= DECIMAL '72116528408027146142'),
        count_if(amount <= DECIMAL '97461441447057552827'),
        count_if(amount <= DECIMAL '86856361870244735182'),
        count_if(amount <= DECIMAL '275029805593850458483'),
        count_if(amount <= DECIMAL '72302125027916393041'),
        count_if(amount <= DECIMAL '42654784356083505221'),
        count_if(amount <= DECIMAL '51551565546777792223'),
        count_if(amount <= DECIMAL '22126618488277621305'),
        count_if(amount <= DECIMAL '42870598236977568790'),
        count_if(amount <= DECIMAL '26105651934611690545'),
        count_if(amount <= DECIMAL '23032370500159409696'),
        count_if(amount <= DECIMAL '46832838467548040428'),
        count_if(amount <= DECIMAL '9161853945473615768'),
        count_if(amount <= DECIMAL '89862131480620558565'),
        count_if(amount <= DECIMAL '83462202585119278141'),
        count_if(amount <= DECIMAL '24471554946352027157'),
        count_if(amount <= DECIMAL '8592947840597304436'),
        count_if(amount <= DECIMAL '2478819352844131877'),
        count_if(amount <= DECIMAL '779396067852749519'),
        count_if(amount <= DECIMAL '1616954219766188030'),
        count_if(amount <= DECIMAL '1774657681857159591'),
        count_if(amount <= DECIMAL '5173492479501393994'),
        count_if(amount <= DECIMAL '52384273519811189913'),
        count_if(amount <= DECIMAL '951005581755206659'),
        count_if(amount <= DECIMAL '1046598093939110408'),
        count_if(amount <= DECIMAL '836591774892278708'),
        count_if(amount <= DECIMAL '20484736282712670'),
        count_if(amount <= DECIMAL '2181322159971276659'),
        count_if(amount <= DECIMAL '1838895483743386377'),
        count_if(amount <= DECIMAL '156508512456505191129'),
        count_if(amount <= DECIMAL '1643997837812042778'),
        count_if(amount <= DECIMAL '3203937689523352026'),
        count_if(amount <= DECIMAL '7656012751066729218'),
        count_if(amount <= DECIMAL '21982942218961193156'),
        count_if(amount <= DECIMAL '19775940674389142967'),
        count_if(amount <= DECIMAL '3218225241425425342'),
        count_if(amount <= DECIMAL '7051961664993524738'),
        count_if(amount <= DECIMAL '11889679809724106481'),
        count_if(amount <= DECIMAL '14330877632338754621'),
        count_if(amount <= DECIMAL '19244023211397287403'),
        count_if(amount <= DECIMAL '6796358553745988999'),
        count_if(amount <= DECIMAL '29234165276807731159'),
        count_if(amount <= DECIMAL '36055882052321962681'),
        count_if(amount <= DECIMAL '10321529546094890727'),
        count_if(amount <= DECIMAL '16642801906143657396'),
        count_if(amount <= DECIMAL '2257980749037720782'),
        count_if(amount <= DECIMAL '2143954088505119887')
           ],'|')) AS ecdf_counts
    FROM block_units
    WHERE whole=1 OR paid_tx>0
    GROUP BY GROUPING SETS ((fr,whole,unit),(whole,unit))
)
SELECT CASE WHEN all_fr=1 THEN 'all' WHEN whole=1 THEN 'fr'
            WHEN unit IS NULL THEN 'remainder' ELSE 'entry' END AS scope,
       fr,unit,first_block,last_block,blocks,deposit_tx,
       CAST(dep_wei AS varchar) AS dep_wei,CAST(dep_plus_tip_wei AS varchar) AS dep_plus_tip_wei,
       IF(whole=1,CAST(v_sum_wei AS varchar)) AS v_sum_wei,IF(whole=1,bad_blocks) AS bad_blocks,
       IF(whole=1,CAST(v_min_wei AS varchar)) AS v_min_wei,IF(whole=1,CAST(v_max_wei AS varchar)) AS v_max_wei,
       ecdf_counts
FROM summary WHERE all_fr=0 OR whole=1 ORDER BY 1,2,3
```

</details>

<details>
<summary>G2.sql</summary>

```sql
-- Canonical block values and positive direct ETH receipts. No transaction-level exports.
-- entry = event L1 execution address, remainder = every other destination including creates.
-- Counts for the ECDF are in ascending event block-number order, including ties.
WITH b AS (
    SELECT number AS n,hash AS bh,miner AS fr,gas_used,base_fee_per_gas AS base
    FROM ethereum.blocks
    WHERE "date" BETWEEN DATE '2026-11-07' AND DATE '2026-12-04' AND time >= TIMESTAMP '2026-11-07 22:38:49' AND time < TIMESTAMP '2026-12-04 22:38:49'
), tr AS (
    SELECT f.block_hash,f.tx_hash,f.trace_address,f.success,f.error,f.value,
           IF(f.type='suicide',coalesce(f.address,f."from"),f."from") AS src,b.fr
    FROM ethereum.traces f JOIN b ON f.block_hash=b.bh
    WHERE f.block_date BETWEEN DATE '2026-11-07' AND DATE '2026-12-04' AND f.block_time >= TIMESTAMP '2026-11-07 22:38:49' AND f.block_time < TIMESTAMP '2026-12-04 22:38:49'
      AND f.tx_success AND (NOT coalesce(f.success,false) OR f.error IS NOT NULL OR
            (f.value>0 AND ((f.type='call' AND f.call_type='call') OR f.type IN ('create','suicide'))
             AND (CASE WHEN f.type='suicide' THEN coalesce(f.refund_address,f."to")
                       WHEN f.type='create' THEN f.address ELSE f."to" END)=b.fr))
), paths AS (
    SELECT *,array_agg(IF(success AND error IS NULL,NULL,trace_address))
             OVER (PARTITION BY block_hash,tx_hash) AS failures
    FROM tr
), dep AS (
    SELECT block_hash,tx_hash,sum(CAST(value AS decimal(38,0))) AS wei
    FROM paths
    WHERE success AND error IS NULL AND src<>fr
      AND NOT any_match(failures,p -> p IS NOT NULL AND slice(trace_address,1,cardinality(p))=p)
    GROUP BY 1,2
), payments AS (
    SELECT b.n,b.fr,b.gas_used AS block_gas,t.gas_used AS tx_gas,
           CAST(t.gas_used AS decimal(38,0))*(t.gas_price-b.base) AS priority,
           d.wei,IF(d.wei>0 AND t."to" IN (
        0x0000000000d3c71f9d0a31e2f2139da1ca37b599,
        0x00000f91109c4d0007e90000d9facad5298a0cac,
        0x00acd5005200e7009beb000000e35e1e002b5565,
        0x05208eb95846a6c32f4e9e89a137ee5317f3e52c,
        0x09b4df50c3e2aa81c8e73fd5814d7ae3bbd635ff,
        0x0ab2e0b0aef4bb6291abbd0e24760cba12b8aec3,
        0x0b381f169319464115843861194e60f04418b56e,
        0x0c7e456d79daf167bf6019929fe42f9f7f9850da,
        0x0c9a3dd6b8f28529d72d7f9ce918d493519ee383,
        0x0cab9af0ecfc663e55bb850089ebf6af1bbf46de,
        0x1a0bdb81e2b869709a785125955344239f75ddc4,
        0x22330d953ae5b6e67cb0251cb55fdaa0f6b00005,
        0x255f5640c45edd611db6145a7638ad15e845be6b,
        0x2a3a270877f8ce747fd220659b2d8f8997d1f788,
        0x2ae6a0609bd5eee96806e80cd13daec3ade7aa3c,
        0x2b3bb92246b3a516286523f5d740179928fc45e3,
        0x2f58c31578c6d8cd481d2e49a8e511d42ee54992,
        0x36331e299247e5d0d3261e1d9852f6e0cffee95c,
        0x36d2572e326432d80b79ce3f1d404c7154d2237c,
        0x3a3afa84e98dc97fdc1e4894475a66bd7f3cea79,
        0x3bf88fcc6ef008df2b2d2bafee3a529652bf5e68,
        0x41e8e31ee3f52c3b9f5a971c0c7be27950b9732e,
        0x42180d6de102232fa65f8b62d16d7e5c2154d759,
        0x43d7e877dfa4bc9c65964dd32e30529af1502a9a,
        0x4425362d49f5649f48a1ab5d998b26618420b338,
        0x4767de2b71b8a8935384237ebf9506cca950aa40,
        0x4a00d2e63732932d00f3005c006141fe85000000,
        0x5200817264406833f00d19f5c99f4b88c795cd8d,
        0x523bc938404c4c3aceb6911be1725fdf33cdc8e0,
        0x5289fe26e15200d168d079879c13b1630d68e3fd,
        0x54579aec48060bfb66646fa5182b0c69bc83f38d,
        0x559cedf006cd7753bdc6fcc674611c458c92ce4a,
        0x5ec72d014d76bed6da4900b0f5b94703c8952811,
        0x6338afee3ff32599bff2ce3d8b7604bd6d6a41a7,
        0x69127398f02d2abdefcffa4580cd9584a637493c,
        0x6b007e69ef0375be6347f7d1a2607e0fa271643e,
        0x6d14fddf20c92f76ebfc62b41c1fc129cebb030c,
        0x75984cc09f1afcdd8afcc83911b6b132d7a66976,
        0x789e3f3cad898948759402b347d1d1e007f93f79,
        0x7cc79ab7b0b7f45ecf8b52a22a8b50e53d5b3311,
        0x812a3bef79ac1c31f589db9fd19feee436b8eaf3,
        0x81463b0f960f247f704377661ec81c1fd65b5128,
        0x871b243dd3a0f1e1c48921c0c619d9e01594919f,
        0x910b47bec380a9b85121afd374863a45eb889194,
        0x911b4d96779511ff47e2c1c2aa1c77085683e2e6,
        0x9295dceaffe31db39db3ea0d51ab939bbb94928f,
        0x93c5b86d3fa24176c5b8a9570bc13b4160642af5,
        0x95e85198e8f28cba099f201adc34237cb329c9e3,
        0x97306d632c7f78fd9b09995492f8c6b7b7ea3671,
        0x98a21b062201625bfece632f86eb524e08fc22ef,
        0x9a86788d69f0096557a70bc14be9cfcfd475b376,
        0x9de5fdfad142236177af28c18f03c13b4d88827f,
        0x9fe22930913648a066d83b6d5c3b0057069fabeb,
        0xa0000470c3e42e9ecc0ddf083cdce04c6c344457,
        0xa1d7b03f40c33593abb4e7312b77f7ccc9986200,
        0xa313d5536bd06237ab0493b80f836aff5510dcc6,
        0xa7d9aa8a4fcdb39427d567ed4692276b4bf08649,
        0xa8fcef0f8959befccd10060df57e51fad3fb44cc,
        0xaa700e1ea7dadb5d426fab0b70f88013c2cd13bc,
        0xae6366f96f90ccec1cd604266955869308d0f17c,
        0xb3bf69e6abc6fe12dbd6e5013c933a6baf828aa1,
        0xb75916e964a77faedeec582de84c09b554781080,
        0xb82aac6aecc9a8edf12345a3b1ec874575da97d4,
        0xbc034f2327b1d2fc51fe9e197dbc35c17f592672,
        0xbd32122bad41a09f2405bb374a83877d8245079c,
        0xbee7497e934d5f956fac391990085eecb4ac352d,
        0xcb19b762b37e09803e32d4c7b95b4f8cefc70ce0,
        0xd12810b19b596347a3afac206d3ca65d08594b3f,
        0xd1c6aca7ea7ed44e1873dafa054c28ceb690c7eb,
        0xd5032f5ea88cf8b74266ce9419abc841cc4c9660,
        0xd5fd6d3eeb669dcdd3d8bf78c2745fc920de39ba,
        0xdaac883cb7b45ef3a44899a5f335575211ef5fa4,
        0xe2536231fc1512babc8c856ad7499830a936bdd9,
        0xe31c6ab57f79de7b94277fcd577786ea3c2fdb00,
        0xe51c5ac675a17948f3caa6b90507725c6adb9721,
        0xe54598cd08eaf3f5fbbf3378aa3d011d448fccd2,
        0xe7b0855437d36a29d8ff806d29be78338a35645b,
        0xf000042d2b48921c234f15d167e7874f594f303e,
        0xf187dc07da836cf81d303e0f59c1609ec5f82b46,
        0xf2926bb3c5bccd7364920ffadad1dcfa6347ba4c,
        0xf87c2f3c4126f64df992c91c7fb508bf19f23dc2,
        0xf9e1e13eab80074cdb4d6dde0f1c6b7826e7e00a,
        0xfa653acca123c3d4af1f5f24daf8cf57de963beb,
        0xfe6e8f41f37e5ae914e830637260d4f222cb91b4
    ),t."to") AS unit
    FROM b LEFT JOIN ethereum.transactions t
      ON b.bh=t.block_hash AND t.block_date BETWEEN DATE '2026-11-07' AND DATE '2026-12-04'
      AND t.block_time >= TIMESTAMP '2026-11-07 22:38:49' AND t.block_time < TIMESTAMP '2026-12-04 22:38:49'
    LEFT JOIN dep d ON d.block_hash=t.block_hash AND d.tx_hash=t.hash
), block_units AS (
    SELECT n,fr,unit,grouping(unit) AS whole,
           count(wei) AS paid_tx,coalesce(sum(wei),0) AS direct,
           coalesce(sum(wei),0)+coalesce(sum(IF(grouping_flag=1,priority,0)),0) AS with_tip,
           coalesce(sum(wei),0)+coalesce(sum(priority),0) AS amount,
           coalesce(sum(tx_gas),0)<>max(block_gas) OR count_if(priority IS NULL OR priority<0)>0 AS bad
    FROM (SELECT *,IF(wei>0,1,0) AS grouping_flag FROM payments)
    GROUP BY GROUPING SETS ((n,fr),(n,fr,unit))
), summary AS (
    SELECT grouping(fr) AS all_fr,fr,whole,unit,min(n) AS first_block,max(n) AS last_block,
           count(*) AS blocks,sum(paid_tx) AS deposit_tx,sum(direct) AS dep_wei,sum(with_tip) AS dep_plus_tip_wei,
           sum(amount) AS v_sum_wei,count_if(bad) AS bad_blocks,
           min(amount) AS v_min_wei,max(amount) AS v_max_wei,
           IF(grouping(fr)=1 AND whole=1,array_join(ARRAY[
        count_if(amount <= DECIMAL '25846965996868981'),
        count_if(amount <= DECIMAL '6246660743279825'),
        count_if(amount <= DECIMAL '82260595202771724'),
        count_if(amount <= DECIMAL '4913833265884763298'),
        count_if(amount <= DECIMAL '39074505079022478'),
        count_if(amount <= DECIMAL '28709605929785842'),
        count_if(amount <= DECIMAL '479462975805203711'),
        count_if(amount <= DECIMAL '7320581440158136042'),
        count_if(amount <= DECIMAL '33479887566742674'),
        count_if(amount <= DECIMAL '4387809941568551081'),
        count_if(amount <= DECIMAL '271508626016388572481'),
        count_if(amount <= DECIMAL '59214416638649851659'),
        count_if(amount <= DECIMAL '16535052894592907377'),
        count_if(amount <= DECIMAL '17764776520929855206'),
        count_if(amount <= DECIMAL '1365930931047905026'),
        count_if(amount <= DECIMAL '336148389012064933'),
        count_if(amount <= DECIMAL '727481453604384742'),
        count_if(amount <= DECIMAL '390244671968850181'),
        count_if(amount <= DECIMAL '454163585289367518'),
        count_if(amount <= DECIMAL '175104025563446677'),
        count_if(amount <= DECIMAL '182495860657116324'),
        count_if(amount <= DECIMAL '51829978132817387'),
        count_if(amount <= DECIMAL '42254786171009381'),
        count_if(amount <= DECIMAL '124503586735865131'),
        count_if(amount <= DECIMAL '108283821665096341'),
        count_if(amount <= DECIMAL '64922271831289769'),
        count_if(amount <= DECIMAL '61103406604796681'),
        count_if(amount <= DECIMAL '41936314830911311'),
        count_if(amount <= DECIMAL '659655119794496512'),
        count_if(amount <= DECIMAL '311839313567673250'),
        count_if(amount <= DECIMAL '316379334536773560141'),
        count_if(amount <= DECIMAL '2497251699100757974'),
        count_if(amount <= DECIMAL '190194209349391960'),
        count_if(amount <= DECIMAL '2554823592457117903'),
        count_if(amount <= DECIMAL '1563370859780941449'),
        count_if(amount <= DECIMAL '158156268570765226207'),
        count_if(amount <= DECIMAL '95072474837692989390'),
        count_if(amount <= DECIMAL '44229485622187727903'),
        count_if(amount <= DECIMAL '11889409901932364431'),
        count_if(amount <= DECIMAL '3542165438042977553'),
        count_if(amount <= DECIMAL '348023047338506319227'),
        count_if(amount <= DECIMAL '73136189127734237636'),
        count_if(amount <= DECIMAL '45558930027575195107'),
        count_if(amount <= DECIMAL '687367117191616772'),
        count_if(amount <= DECIMAL '91687335434088123168'),
        count_if(amount <= DECIMAL '85833974298372621053'),
        count_if(amount <= DECIMAL '151582504055469353410'),
        count_if(amount <= DECIMAL '35414109966802056179'),
        count_if(amount <= DECIMAL '55553338569599294424'),
        count_if(amount <= DECIMAL '38719202988523513181'),
        count_if(amount <= DECIMAL '29640967781628245963'),
        count_if(amount <= DECIMAL '75280649567263022574'),
        count_if(amount <= DECIMAL '783009740637929772'),
        count_if(amount <= DECIMAL '72116528408027146142'),
        count_if(amount <= DECIMAL '97461441447057552827'),
        count_if(amount <= DECIMAL '86856361870244735182'),
        count_if(amount <= DECIMAL '275029805593850458483'),
        count_if(amount <= DECIMAL '72302125027916393041'),
        count_if(amount <= DECIMAL '42654784356083505221'),
        count_if(amount <= DECIMAL '51551565546777792223'),
        count_if(amount <= DECIMAL '22126618488277621305'),
        count_if(amount <= DECIMAL '42870598236977568790'),
        count_if(amount <= DECIMAL '26105651934611690545'),
        count_if(amount <= DECIMAL '23032370500159409696'),
        count_if(amount <= DECIMAL '46832838467548040428'),
        count_if(amount <= DECIMAL '9161853945473615768'),
        count_if(amount <= DECIMAL '89862131480620558565'),
        count_if(amount <= DECIMAL '83462202585119278141'),
        count_if(amount <= DECIMAL '24471554946352027157'),
        count_if(amount <= DECIMAL '8592947840597304436'),
        count_if(amount <= DECIMAL '2478819352844131877'),
        count_if(amount <= DECIMAL '779396067852749519'),
        count_if(amount <= DECIMAL '1616954219766188030'),
        count_if(amount <= DECIMAL '1774657681857159591'),
        count_if(amount <= DECIMAL '5173492479501393994'),
        count_if(amount <= DECIMAL '52384273519811189913'),
        count_if(amount <= DECIMAL '951005581755206659'),
        count_if(amount <= DECIMAL '1046598093939110408'),
        count_if(amount <= DECIMAL '836591774892278708'),
        count_if(amount <= DECIMAL '20484736282712670'),
        count_if(amount <= DECIMAL '2181322159971276659'),
        count_if(amount <= DECIMAL '1838895483743386377'),
        count_if(amount <= DECIMAL '156508512456505191129'),
        count_if(amount <= DECIMAL '1643997837812042778'),
        count_if(amount <= DECIMAL '3203937689523352026'),
        count_if(amount <= DECIMAL '7656012751066729218'),
        count_if(amount <= DECIMAL '21982942218961193156'),
        count_if(amount <= DECIMAL '19775940674389142967'),
        count_if(amount <= DECIMAL '3218225241425425342'),
        count_if(amount <= DECIMAL '7051961664993524738'),
        count_if(amount <= DECIMAL '11889679809724106481'),
        count_if(amount <= DECIMAL '14330877632338754621'),
        count_if(amount <= DECIMAL '19244023211397287403'),
        count_if(amount <= DECIMAL '6796358553745988999'),
        count_if(amount <= DECIMAL '29234165276807731159'),
        count_if(amount <= DECIMAL '36055882052321962681'),
        count_if(amount <= DECIMAL '10321529546094890727'),
        count_if(amount <= DECIMAL '16642801906143657396'),
        count_if(amount <= DECIMAL '2257980749037720782'),
        count_if(amount <= DECIMAL '2143954088505119887')
           ],'|')) AS ecdf_counts
    FROM block_units
    WHERE whole=1 OR paid_tx>0
    GROUP BY GROUPING SETS ((fr,whole,unit),(whole,unit))
)
SELECT CASE WHEN all_fr=1 THEN 'all' WHEN whole=1 THEN 'fr'
            WHEN unit IS NULL THEN 'remainder' ELSE 'entry' END AS scope,
       fr,unit,first_block,last_block,blocks,deposit_tx,
       CAST(dep_wei AS varchar) AS dep_wei,CAST(dep_plus_tip_wei AS varchar) AS dep_plus_tip_wei,
       IF(whole=1,CAST(v_sum_wei AS varchar)) AS v_sum_wei,IF(whole=1,bad_blocks) AS bad_blocks,
       IF(whole=1,CAST(v_min_wei AS varchar)) AS v_min_wei,IF(whole=1,CAST(v_max_wei AS varchar)) AS v_max_wei,
       ecdf_counts
FROM summary WHERE all_fr=0 OR whole=1 ORDER BY 1,2,3
```

</details>

<details>
<summary>Gcheck.sql</summary>

```sql
-- Inspect every G guard flag: a left join also flags genuinely empty canonical blocks.
WITH b AS (
    SELECT number AS n,hash,miner AS fr,gas_used,base_fee_per_gas AS base
    FROM ethereum.blocks
    WHERE "date" BETWEEN DATE '2026-11-06' AND DATE '2026-12-04'
      AND time>=TIMESTAMP '2026-11-06 22:38:49' AND time<TIMESTAMP '2026-12-04 22:38:49'
)
SELECT b.n AS block_number,b.hash AS block_hash,b.fr,b.gas_used,count(t.hash) AS tx_count,
       coalesce(sum(t.gas_used),0) AS tx_gas,
       count_if(t.hash IS NOT NULL AND (t.gas_price IS NULL OR t.gas_price<b.base OR t.gas_used IS NULL)) AS bad_tx
FROM b LEFT JOIN ethereum.transactions t ON t.block_hash=b.hash
  AND t.block_date BETWEEN DATE '2026-11-06' AND DATE '2026-12-04'
  AND t.block_time>=TIMESTAMP '2026-11-06 22:38:49' AND t.block_time<TIMESTAMP '2026-12-04 22:38:49'
GROUP BY 1,2,3,4
HAVING count(t.hash)=0 OR coalesce(sum(t.gas_used),0)<>b.gas_used
   OR count_if(t.hash IS NOT NULL AND (t.gas_price IS NULL OR t.gas_price<b.base OR t.gas_used IS NULL))>0
ORDER BY 1
```

</details>

<details>
<summary>Gpairs.sql</summary>

```sql
-- Remaining positive payment pairs outside the 84 destinations in G1a/G2.
-- Include only successful ETH legs to FR, plus the creation address of a top-level create.
WITH b AS (
    SELECT number AS n,hash AS bh,miner AS fr,gas_used,base_fee_per_gas AS base
    FROM ethereum.blocks
    WHERE "date" BETWEEN DATE '2026-11-06' AND DATE '2026-12-04' AND time >= TIMESTAMP '2026-11-06 22:38:49' AND time < TIMESTAMP '2026-12-04 22:38:49'
), tr AS (
    SELECT f.block_hash,f.tx_hash,f.trace_address,f.success,f.error,f.value,f.type,f.address,
           IF(f.type='suicide',coalesce(f.address,f."from"),f."from") AS src,b.fr
    FROM ethereum.traces f JOIN b ON f.block_hash=b.bh
    WHERE f.block_date BETWEEN DATE '2026-11-06' AND DATE '2026-12-04' AND f.block_time >= TIMESTAMP '2026-11-06 22:38:49' AND f.block_time < TIMESTAMP '2026-12-04 22:38:49'
      AND f.tx_success AND ((f.type='create' AND cardinality(f.trace_address)=0) OR NOT coalesce(f.success,false) OR f.error IS NOT NULL OR
            (f.value>0 AND ((f.type='call' AND f.call_type='call') OR f.type IN ('create','suicide'))
             AND (CASE WHEN f.type='suicide' THEN coalesce(f.refund_address,f."to")
                       WHEN f.type='create' THEN f.address ELSE f."to" END)=b.fr))
), paths AS (
    SELECT *,array_agg(IF(success AND error IS NULL,NULL,trace_address))
             OVER (PARTITION BY block_hash,tx_hash) AS failures
    FROM tr
), dep AS (
    SELECT block_hash,tx_hash,
           max(IF(type='create' AND cardinality(trace_address)=0,address)) AS created,
           sum(IF(type='create' AND cardinality(trace_address)=0 AND address<>fr,
                  DECIMAL '0',CAST(value AS decimal(38,0)))) AS wei
    FROM paths
    WHERE success AND error IS NULL AND src<>fr
      AND NOT any_match(failures,p -> p IS NOT NULL AND slice(trace_address,1,cardinality(p))=p)
    GROUP BY 1,2
), relevant AS (
    SELECT b.fr,b.n,t."from" AS sender,t."to" AS entry,d.created,d.wei,
           CAST(t.gas_used AS decimal(38,0))*(t.gas_price-b.base) AS priority,
           t."to" IN (
        0x00011d9a1eb3d7278b8df2391e2e32f6f9bcf293,
        0x0008871e95e0b9004e797879a827c733a0b40f15,
        0x000997971b3c0d4d87a3db59aa350f298a4e1730,
        0x006aa3eb5e666d8e006aa647d4afab212555ddea,
        0x006e2989b00f2bfe070502b1fe0f5ae8a007e3a2,
        0x0087d6b548a98d8adf93c9e1f9c0650c034b2c7f,
        0x0120c2748545a4d9c875cddfb439f786d6f1b460,
        0x012aa7f060231f7eb595c1001361b65e88fbd1b3,
        0x016d8f9634b4afffeea86b3ad95d54fd94fd04ed,
        0x01864ae3c7d5f507cc4c24ca67b4cabbdda37ecd,
        0x01d1a1cd5955b2fefb167e8bc200a00bfada8977,
        0x0227b54adbfaeec5f1ed1dfa11f54dcff9076e2c,
        0x02f335b09b8886a7efee6573fdf6dea28cf5a4d3,
        0x038dd0eb275b7de3b07884f1fa106ed6423c45f2,
        0x0391d9029713b1e9ee1e241cb53d6bc89baf299d,
        0x03eed1586a9fdcc328b4fc4fbd222fbdd6506a64,
        0x046b1a5718da6a226d912cfd306ba19980772908,
        0x04713ce12c7ae90e426e3aae2db48ceb26ff89cb,
        0x056575e43a440d49b14e94022be9fad85679d138,
        0x056f3a2e41d2778d3a0c0714439c53af2987718e,
        0x05755d78cad24417c42960b93d3bf821a92e4d82,
        0x0593aafdc6e0faa4d423c276cd3549c3953f6270,
        0x05e09415398659b19c5aef202289270b37f1fb31,
        0x0685191dfd11e09fd23c01c54d32b84c4d18ed77,
        0x069ec5931d5556777fbc81102b26e536ec7959bf,
        0x07e32ff47b1056ce33b5bdb633dc925fe52eb5e8,
        0x07f9a54dc5135b9878d6745e267625bf0e206840,
        0x081a5971a66308634b1748df39f75b561b895621,
        0x0885d67c40b173f600c4b18bc3ba3c06f37e0246,
        0x09136dac538b54994170a6905507a74562a80ed3,
        0x0934554feefa7e264c349cde626933b908166635,
        0x09c47745db8c6e84e2b2be476219d5d9effae3ca,
        0x09fce883cc16894274802c01e3b9cd90eae4e43d,
        0x0a032468c5a6904b0464a6a09e45307845638e53,
        0x0aa836a55c7c3513d15795e7ec23378ef511bb9f,
        0x0aa97c284e98396202b6a04024f5e2c65026f3c0,
        0x0ae624ffe4103d555e6ac8d4d686abbac8d1ce29,
        0x0c01f00e419977cf452e78aae35ffb95c47d9534,
        0x0cf9c2470949d01fd8301f89ad8b34b2b04f82f2,
        0x0d1b386187be8e96680bbddbf7bc05fc737f81b8,
        0x0dbadddf25ed581d0b8acce9567be0d160fd05f9,
        0x0dc79891d996731837971517c54dc3fe1fe7e6cc,
        0x0de3821015518a6179a51d27bc7ed4a0a3c45b52,
        0x0e09ce5c48b48bf72bb667715cbe6977489042cb,
        0x0e10056d88084d76a7df6cc612330af1b60b0130,
        0x0e88544bf60bbc748fa542b79e9ae3cf18db7f75,
        0x0ee3807a399bfc5f58ed88faef1a4a40f0ea0601,
        0x0f080bf8ba818001ecfb2f461708d8484323d0ce,
        0x0f1476917b09532159fd55befe22df04d440a92e,
        0x0f3cc0af08538a9ec551af53e4f0a19fd7273ed9,
        0x0f4e2af3042fdecc3a10707252e8d617db3b35c3,
        0x0f6f88f8a4b918584e3539182793a0c276097f44,
        0x0f737c7a634f03871ab97bfce2c830b930e956af,
        0x0f81e34a5ad7929eb863f97f4217a182923fcefb,
        0x0f864362440dcb89232d5afdba0ab6ef284b5414,
        0x0f93f35c0664a6a8231ccae7e22f652c9c075b32,
        0x0fa7b7edae873f51a18898f285ebd1fe7199fe5b,
        0x0fc9cdb39317354a98a1afa6497a969ff3a6ba9c,
        0x1095bfe95d4beee8752d3003d0049bf508885bc8,
        0x1098b3e48b93c08f9800ae8d23dc65141af84af2,
        0x10e0b2b42874adf8c29d5f900c0d18b61f048ffb,
        0x115af1c2db26cd8eca3f29055e4e424af4edf616,
        0x117576b8854a03ab7c3df1cf1cd8e04767bfa866,
        0x11777b78b73a547b4c022b00d6883807ffa84b2a,
        0x11b0f28028e3659c1ae18e153625c4f1c95698c8,
        0x11e3b9ff241638a8eee962ac8225c66f9808e069,
        0x122e9ea082d8c060bb1a3476aa18b9e739fbbaaf,
        0x12d25dddd45b3bcdd6080ec8fdf19fa84d1391d3,
        0x1334d0e5ca5855a803998fcc78548142bef36e3b,
        0x133e96d7822ffaa343ff45dfa353b6982a6c2138,
        0x135954d155898d42c90d2a57824c690e0c7bef1b,
        0x13a2322907cea4ce62525476f9dac191f0b590db,
        0x13eb34c993e5f06c637a99700caf6efedbc03ece,
        0x14059dd212f4957f7ac6f9b02024f18459dcc24d,
        0x140aae127acacb5a54e4249c0ba879c39e33541c,
        0x1486cb7d4fb9753f2719abfaf47eb443a888b6d9,
        0x14d777665ea3bb224f222e69c85bca890557d078,
        0x14e314d5d53fd7ad21d7d40046dfd98f183d22f1,
        0x154ed44b252c58e5768f022c5143929329b28ed9,
        0x155b427a5e0746fb46b9de1e337e54dda03f0e51,
        0x155d4a34938dcb27486f5bbf6a19d19d0ef0dd8a,
        0x15a60a5300c1d9179d4c0e2b49bac6146794ae1f,
        0x15bdfb8701b40e2ac3c7e432801329159a54ebc8,
        0x166d8b62e1748d04edf39d0078f1fe4aa01d475e,
        0x16d84f98765ed86501a052d47e76bfefb2d36206,
        0x178e457b5e614d269d7211d9eaf64030377038fc,
        0x17c581c90e2305a55c1e61e8676d6dc8092dda47,
        0x17cc1825a9dd7e17cfb59031432aebf3854d916e,
        0x17d4fb15a85ec7042c23490a9d69f3d1e69dd2a1,
        0x17ec0701f4683239a4a388d6b3e322d1f874abdc,
        0x182b1b9a286f528e077f293f17eb0de8b274db92,
        0x18337806b02b02099209b05589e6db85acd4345c,
        0x184a2ec7807aef26ae68c0cddd65e26096e41776,
        0x1865ff3d2e3a55c4cf821ce54721743edda25642,
        0x186795df93fb5087f0b76a104f1617952a40b09c,
        0x18979f3807237f3a4254f00dffd6c047fb967912,
        0x18f1d2d918053ecf3df0f6a581817a091d1e771e,
        0x1924d7fab80d0623f0836cbf5258a7fa734ee9d9,
        0x1926862f899410bfc19fefb8a3c69c7aed22463a,
        0x1926f5bb9ed68ba83255fb219828a90bd9f40771,
        0x194867afacb68e965d4e3eada7d582fdcb763cad,
        0x19756be2473a9c3351a426568ff9630c9d67f300,
        0x1987c2dcf5674cf90becebad502714c357ce126a,
        0x1990ac8244f7249ea2af06d86c4a3317c299b62d,
        0x1a1b6e836a81ad98c15180ebc565187b66c3bf4b,
        0x1a33c2d526de5b9c8a996c853bed593f9dae4e95,
        0x1a5dd6d0a3b4f47d157f69365068d2e1df868825,
        0x1ab9e92cfde84f38868753d30ffc43f812b803c5,
        0x1ac73015626cb8941f83f83f1039102d87fb7838,
        0x1b7712be0ab4ed3f0afb830d26b10c50a252b82f,
        0x1ba05862e512306ce34bad9847a2c212b443f33e,
        0x1ca03621265d9092dc0587e1b50ab529f744aacb,
        0x1cd028b971ebc0bf8a2c4fbf440112caaf8cb6d5,
        0x1cd3a5b59e7cb19a354e19983d86b0c23bdef1f0,
        0x1d09693608c440205fd53d7062862cbf5a6ca69a,
        0x1e053f8dc25adda8116473fa64958cda5d937ce9,
        0x1e0b68a83ef062cde687351c472cfd0e9300a06d,
        0x1e548cfce5fcf17247e024ef06d32a01841ff404,
        0x1efc7fe5dfe86066bcf3231e4ab619fdeb354a05,
        0x1f193db3d813af14927577817ae4fc3a42f25694,
        0x1f39edcef393b0a8883772cda202eedeec99d9c4,
        0x1f46186af85a967416b17380800c69860b7c516f,
        0x1f7583ab8ef7899b7260c0152a6507bfa4920f24,
        0x1fb6669a22e6a1198769a5df8ddf7f97592e1e77,
        0x20622fcd4476fbc9d5ef36ebd371307a56d9028c,
        0x209c28798cd14dda47f384df102a24da0e76e0d4,
        0x20fb69b62e60bd3761f737a008051f2d104b625b,
        0x211711f277f146fc947d7053b41bb71bb5b5fc2c,
        0x2131185a294508d724594a68ef03a75c4e0d80bd,
        0x213ec0afca0463b5885694f53fc19cc8735380a3,
        0x22167c244bd8151db07c38b0812cdda7a9bdd235,
        0x22cc732cbca457f6811295bce75b01822544ba52,
        0x22eed7c25a35d40255cd80d3b67a2f8742f94443,
        0x22ef8ebe37485e6cd93feeb81f9645962be64f6b,
        0x2306e17c7198282985a95b1ce0f63820846d0290,
        0x2343b4bcb96ec35d8653fb154461fc673cb20a7e,
        0x2384f34b2afe978baa71c6bdcd0c5cf04008db2f,
        0x23b9b62c278b5d4c20d8af403148089ed85a2af8,
        0x246576a0fe2e3fecd462315b9f9f2e10a88b6263,
        0x252119647bd4985705c226b78c7512db9eff6f6d,
        0x254041e2334f9be351ad968daac4c7d8bdf1023b,
        0x255cef39c3a845998df5a7cee8f7a0eabbe35f35,
        0x25b1b281f403e40233cd122ca19cecfd2a2e4b21,
        0x25c538cc5c5b4cddf9a9a656f90d2d8129e841b2,
        0x25fe36dda249c819b78d16de0ca39c4c4ec339cd,
        0x26a9df308a91fe5d9fc72c662af88fd5a3f2f4e8,
        0x27052ea5e307b6e8566d9ee560231c6742a6c03c,
        0x27ca5e525ea473ed52ea9423cd08ccc081d96a98,
        0x28420e3d8c6c4266c9d72ab75db78705832f9ea2,
        0x28c6f8d44179ac93a5ebae24189d887eeef38cea,
        0x28dc636ae2f48065af67a7c92fab195d6cace8cb,
        0x28e2e28777bb45dd07db7b81e8f2ac4cfb2c7f53,
        0x28ed36e103d13fb123e8390447ea2be8ab0ba259,
        0x29118d7bfe913ad60ba296183fc97bbba84f8b84,
        0x2932e888e1d06d6fd958d3d50c3353c14f147c57,
        0x29342f530ed6120bdb219d602dafd584676293d1,
        0x2935d0b4b2c7808ff62c652dd041bec0f6743b76,
        0x297f75783451d8896662d9adf382d4ec1f226c59,
        0x29847715a8d621bbd34db7380ce8164f69be88a7,
        0x298966b32c968884f716f762f6759e8e5811ae14,
        0x29a9e5a004002ff9e960bb8bb536e076f53cbdf1,
        0x29b688a9e9dce9abb28d46ab2e3fb3c3f4eefa90,
        0x29d824d54fd5118543e81637b8f865d045191f30,
        0x2a356443fee07703266066c6bb1b11b82d8246ad,
        0x2a45d27d938d3ecb76882eae57af569df17d594a,
        0x2a68bf3ce9012be2574262df9b142f2be6b6e1c2,
        0x2aa723c3a0c5029da7a5bcccc30d8c5e277c1129,
        0x2ac4c9b49051275acb4c43ec973082388d015d48,
        0x2ac5eb886859231280c08b3bd66ef80ed618fbc7,
        0x2b2b959811221e047d93db9795e6edcf0334b530,
        0x2bb690931407dca7ece84753ea931ffd304f0f38,
        0x2bc52dff2ada4017f03dd1dd33ec93332a2c0b98,
        0x2bc7128122e3e97f42756efdc118875ff2a361df,
        0x2be1acaa1b37a769a4618bbfcd35d9ea54133065,
        0x2bfcf91c1df5cfe372501ecde02784bfb0aba16c,
        0x2c8eef55f98c1f5094874fbd2a9854df672cf43c,
        0x2cc7802afec517c21c30fe14dc69e6328cb45ebc,
        0x2cddf87973007150a7ac3af45f89dc37c7123ec6,
        0x2cfed2f8173dd5767cda79cbcddb578d176048da,
        0x2da35f6e88eaba4e705bff7154b259859c353953,
        0x2daca71cb58285212dc05d65cfd4f59a82bc4cf6,
        0x2df9753e62f46b299f59e632bd18edfe4970922e,
        0x2e37454cf13e895254ce8fd6a3d35ffd71059bf2,
        0x2e6759597a49f4decc2611d31f004e3c672190dd,
        0x2e6dff8907afda5d62a278e21b2e65c8595d746e,
        0x2f563b8ce000c933b5ef0f60a3ac5940b4cf7f2a,
        0x2f849ba554c1ea2ede9c240bbe9d247dd6ec8a6b,
        0x2f94bbe20eca1e3f9332aa93a90920a0a5be0728,
        0x2ff596321782fe034102f55af5ad707a4ce0d6a7,
        0x2ff5f1ca35f5100226ac58e1bfe5aac56919443b,
        0x3036155a3ed3e7f6fff1e96e88f1fe51b6d2f3ad,
        0x303ad748d7981e10f362ef5721890bcb449b3ec6,
        0x304bf01cd4443479cb78dc792d02a9c9bc9dcd82,
        0x30b241de617b011a1aef4fc7a474957468f0ea91,
        0x30dc3665d89175fc1c9e930915bec3f2bb035d5d,
        0x312294002ddee5d1c2d57e4ef19e0e6b276f6d0c,
        0x3131fe68c4722e726fe6b2819ed68e514395b9a4,
        0x313603fa690301b0caeef8069c065862f9162162,
        0x3152ec91ec776f918cc2090f58319a5a614536e0,
        0x315f93a074d0948e4d068e98a34092750ea8a38c,
        0x3183893120bdaa00fa4d5d812ea59c4237f32d22,
        0x31ab5c990e88b1a64b791375c82968c8e90acf15,
        0x328646cdfbad730432620d845b8f5a2f7d786c01,
        0x32ab3589abd536271528305b3fbff2f619af57a0,
        0x32eeb44e99195622290ec1bd229cd5e766da251c,
        0x33a1ff36274b603dd3da01e266db6b3fd8e5733d,
        0x33e97864e44631e6d31b81051daabcd4c31bf792,
        0x341c9e644f8fc7d0ee9349fc35c4492fd559aca5,
        0x343e9c605acfcec8c2a872e3b0b6fcad9d7ab4e6,
        0x345e6a1bb47f0be8315af15b1b6368f0712dae45,
        0x34716b7026d9e6247d21e37da1f1b157b62a16e0,
        0x34bce3856cf4b614649fb0ea022bfbd393601509,
        0x34ede59541b2a53cb15dfeb6acd5c85901568e95,
        0x3535295273603b0286d385aa2b5e6a4dfabb5cd2,
        0x3573a84bee11d49a1cbce2b291538de7a7dd81c6,
        0x35d4f830543700b7280084280ae3236f178e88e3,
        0x360e51d29fae7eaa8098d9a1a46dac53dcfb5fbf,
        0x362bee02992730fd3cf77ce380674d6251baedc9,
        0x3713f83ee6d138ce191294c131148176015bc29a,
        0x37223b40d2cbf6b87eed891ac02bc1670d03fa8b,
        0x3752eecb2558f666d704ce94b2ca35c6668199b3,
        0x38940fca26325409e275f47b3e8b7570622dbbc9,
        0x393a7a8453a647417c872296d3c8e1553531a899,
        0x396fd980c0463ccb285d3ec6830978d5d97976ec,
        0x39d110bc0cce238dc252e4327c2927c907da4035,
        0x39f29773dcb94a32529d0612c6706c49622161d1,
        0x3a425de95ef66427f58e55cfe9f74007f23e9216,
        0x3a8992754e2ef51d8f90620d2766278af5c59b90,
        0x3a8af647fe8996f939fd1a9164297bfbff67efdd,
        0x3a9ded86a6f78ae0940eb9bf1173a67b3c1c0ae6,
        0x3afdc9bca9213a35503b077a6072f3d0d5ab0840,
        0x3b028b4b6c567ef5f8ca1144da4fbaa0d973f228,
        0x3b98316eff44cd81e4fa3df2c072c84e735a862c,
        0x3bfa6657982a9ada1388cf798f3f211711daf4e5,
        0x3c089c265a86ecfb9ba6d5a3efbe27eaba29e6c4,
        0x3c75c170671acb394804dfaf63e4f9891c121625,
        0x3cf1ef8da368af00e9f0527f007684db1dec273f,
        0x3d0bb1ccab520a66e607822fc55bc921738fafe3,
        0x3d22e6f643e2f4c563fd9db22b229cbb0cd570fb,
        0x3d266e812939f9fd261c9bd8f2f275eed4202bfb,
        0x3d5da3de6403d73c8786b459974f101b5320bb64,
        0x3d7f077e477a642d4e6801d7d9d65c5d5916fd0a,
        0x3de93dec4d41ffe849f7ba75041a38f7ee843bf3,
        0x3e1b16158d20a9ae66749e9f1a39a03a0b5e0b59,
        0x3e835fa889cd54a1e92477cc4aa3e86bebe99e22,
        0x3ea60191b7d5990a3544b6ef79983fd67e85494a,
        0x3ed3ebd4b87c45288e2e34813367620e9684092a,
        0x3ed8f77ca6fd9e5c6dbbcc9696bf93f30c3a2ba5,
        0x3f29460aacde3d6ae0156ab1f8685bd21eb37074,
        0x3f714090f7648139043349f599a48904187d76d0,
        0x3f7ccaded39fd9d06eb0498abeb7eaab569e79ad,
        0x4078ba5372d1e48121fe7cd54341ab13ac0b7977,
        0x4103686760b98cc53dae52a04d317dbdf7952541,
        0x412d0e31790d77b6e7a7872a9fd6967b6e640229,
        0x41555232f33bc7a88d309ea0f1ace3d52bda2336,
        0x41722452c0348501825c494ec6c1579e9c32d277,
        0x418bf2a7b8f6536b90716bbdd26553d1aa86600c,
        0x41d2d958fe1ebd8b19078e8b52a32c427c91bbca,
        0x41d4ffeaf370c8c5f399255c658b786ea061d8f5,
        0x41d8437feea5b480d498f62970d9674c09ddc112,
        0x4212e01c7c8e1c21dea6030c74ae2084f5337bd1,
        0x42bf40b87e94a18bec727b88c183e48e1723ceff,
        0x42c23032f9fceb1c8a182e68c6e564363c41a7a3,
        0x42f619897fcc71c44bd64791e2221eba5ff34325,
        0x430eb890cff3b68a6146943c27689e81113fa1df,
        0x43356281a62dc8712c7186ca02ba3ad906b6181d,
        0x43bc56b2e10acad2b0dc021f1c9866db259ceb5b,
        0x43c5c4e62f64b5ea44871604727870ab93b5f663,
        0x441f07c871c2d40786a93e604c4d3d01b25864d9,
        0x444d89b6033883988fd1ce7ae280f23b475e0f11,
        0x44a107dff1e589f40b22bcbb3757bececead534e,
        0x44b1f5445f8c305015549b1d45b3d83b880680a0,
        0x44d302c2affca85cb6ed1967e6d433780ccba19b,
        0x4501913f02cffe344231f7d8c5d0076341c00519,
        0x4516fd827048817618897115e659b4262f3e485e,
        0x454e746d19dd1fb129055fa7cc5dfe0f301aad0f,
        0x455b770a46f88081df0cbe520730ce30d5f7b016,
        0x45c3b59d53e2e148aaa6a857521059676d5c0489,
        0x45c9eb12af80eee0979dd7ed673de5b00e0a1012,
        0x463af6add7b5806cf0ea30ec30f2030bf4f05175,
        0x46bc453666ba11b4b08b0804e49a9d797546ee7d,
        0x46dea62e4d631ce3fac68ecec2b1c4ba1500075a,
        0x471686c42792f93528b000bef54bc10e3aa2045f,
        0x4730c467960f543678f2d5041bd9f2f6ba39eaba,
        0x474e4c83c0ef760493d4dde881bde07906e48c19,
        0x477d7fee2d9dca0ba8f7cbeaa7da219b5bb2d1a7,
        0x47e2ab1392e04c1d86e696012d0544aedbda6ddb,
        0x47ea329b1331f35515948120d0ce32aa580e2bad,
        0x481d4909d7ca2eb27c4975f08dce07dbef0d3fa7,
        0x48afe17cb6363fd1aaea50a8cb652c5978972c96,
        0x4964dfb7a710b2e8d6868cfa40229e705ceb33ce,
        0x498c014de23f19700f51e85a384ab1b059f0672e,
        0x49a33a28c4c7d9576ab28898f4c9ac7e52ea457a,
        0x49aec2e6137615f0cf1cae334b5f3211953144be,
        0x49d9fd20f1d61648fa9434a8c0c33174f5614eb8,
        0x49f939219aa5640ca16251db03dac8ccaeabcb9c,
        0x49fbc0f9711a0c0ed62a222ad725f61db15ba92e,
        0x4a2cc80aebb09c64ee18d166406e7d6c13b62e8d,
        0x4a32512ff5dbe9203add4ed612b5de14bdeb5efc,
        0x4a68401e0e83964691bd06eab456877f820d55da,
        0x4a87c9cdd4effe302534b2919eb676d272baa525,
        0x4b155381472202fa2159f6221d0546128fbb8ac5,
        0x4b4b2a42478174138b63a4473cc74359f0cca073,
        0x4b9bc849580f590dc87a297c5b3380612cccae16,
        0x4bb243112bd1316fe7ed26cb4a765c9bdea51173,
        0x4bc68f0cc010a0beda0e3f63cfbecdee5ad55a18,
        0x4c1736099f4ad8f02180940cf12eeb8317edd31d,
        0x4c2401b490cec2ac30f54c9c4f3c65c2677ae07f,
        0x4caf2f4847448b7103922fb9b926e80782dcdc6d,
        0x4cb6b738f7d5a5864a6c113c70eca1e2a7a03e90,
        0x4cbcfd04ad466aa4999fe607fc1864b1b8a400e4,
        0x4d26940e5ca7f588ba22fb7c80bec580d37aa03f,
        0x4dfbae6a83567bf05bb16ce1f26a89d22129bb57,
        0x4e033931ad43597d96d6bcc25c280717730b58b1,
        0x4e1b932ce871c022afed0ecd641f958d7f6147cd,
        0x4e45e24fc4c35505904927c70e355283f861ded3,
        0x4ea52e06f21a1a5d60da88a813c6d0e597d8e7c6,
        0x4f1b0a29f6b6d3e08574fa062a7bd40ddd2ac708,
        0x4f36bebf5ddb4b804f9c72644aee82bad165bffc,
        0x4f4afcdd8e418f5aa9130ba53af23cb7bf47f467,
        0x4fab48edda433e240f1c2a2e85ee5cf38d4a6180,
        0x4fc2da909b91bd1df877b14d39e0cd177c0f1168,
        0x4fc53a57262b87abda61d6d0db2be7e9be68f6b8,
        0x5009fe8cf8c4af5dd88edd0a628519b5b31ba169,
        0x5048c5cd3102026472f8914557a1fd35c8dc6c9e,
        0x50588aea583a9df5076ee990329871296618ed58,
        0x5058cb6c41d29e468a26236844fbde29c1430b14,
        0x505fb7bf834a87ec07aa87d27319de6a0fd883aa,
        0x5096b368f81568294fd47d7bf4db0bf868b3f7ce,
        0x50b790072e76803977ef8a81f5972a0ad0a6f585,
        0x50e2d08603db772ebc751b2d84f58d670976298d,
        0x50e6bba3847357e5ee2cc55cc2f5f5e69fdabe36,
        0x5108b9a91132a3052963271cbc5c7c1484da428e,
        0x51147d1af05aeb441de62db292f46580084c8380,
        0x519ea32be221e2ebb066d4781359a1c96579840f,
        0x5232e711812aeef3ad8b5c2c6f5229af1b45c343,
        0x52ef3b261dffbd461012e1fcfcbaead180805939,
        0x52fc912692521e0906eaf088768604b64c407d00,
        0x53208e965eb66841598fb8f983a41936eee6d774,
        0x5344b18bdcee6a2dcc5f0627b5f06751db2e5a8e,
        0x537469d2219bf28eac0b1199d142969163309969,
        0x53afe3343f322c4189ab69e0d048efd154259419,
        0x53dc8ea5eac30113c44a03153d7e987759b4c320,
        0x53e657182b3357d14bdb6e495cc1731085d65d82,
        0x53fdab35fd3aa26577bac29f098084fcbabe502f,
        0x54006a037023c19f9ba3deca0d2387c167a14a36,
        0x546b57960968eead5c9a7a78e07f39d6fa9803bc,
        0x5477472c2d8e726dd39e3ee5bc771eeef0263a85,
        0x54fcb10f9506cf8d16d75346e398539f029240bd,
        0x5590f23358fe17361d7e4e4f91219145d8ccfcb3,
        0x55c855ed216f4e41d64ed591f43f7baa1dcdafa9,
        0x55f9bace2c864ac0d3392ea9fa654b605f21a3d3,
        0x561ff99a243868fdf755705b1b83e6c4e8b8b0df,
        0x5628209491f931836b9c0e5ee17acba672a5492e,
        0x5647fba0bb080d845d4cbce84948a06e1f4cdc86,
        0x5668bf89c7394d8890556d8166ab4ee67c5ae7ca,
        0x5697fa9cc88f5221398ff0879dc3ff7e5515e20a,
        0x56b829e465170c3accad33a3e0512b239b202242,
        0x5748534ffebbaf42a8a180f0e745b44f629e85df,
        0x57995a00ba1e3e17bcf08ba775bf225ca1f5f25e,
        0x579ad59bb4af72d732f45f67ef231e9f59ef9e4f,
        0x57a9cd2668e612763d5007370a37b6e0f966cf33,
        0x57ce1830d10e0f14b21263380ce81fceaedcc978,
        0x57d74318f938404b2fe1416b9e9ba5d380f505af,
        0x580478ccdb9c001b71e2f08f0ecea1c8bf62dbf6,
        0x58131e79531cab1d52301228d1f7b842f26b9649,
        0x586719300c3966130b3ce15f563b1080271193e8,
        0x58895034ce1122ac04ab59a89001983b9226cac6,
        0x58cd6ae0bd452d3219366c7ddd37ca1a12d2ff59,
        0x598513c77236bd5821ccc7bc3e3a585f3fec9fb1,
        0x59fbebfa008b718234438548c9ef8d32706b5ce5,
        0x5a0064007dddea2c8d6547a7b1e862c619500994,
        0x5a1629adf8b91744860196cb492d8575fd76ad25,
        0x5a2d1f5fe6eb8514570ca0ab3d0c6b244a511b15,
        0x5a96128c18018a2cef539f46bbed037dad3caae8,
        0x5aabedb7e3bfc99f23930e950c330ffa2ebfc1b0,
        0x5aea3c7aa933f60218dae632ea4eddb708c2ffc3,
        0x5b1e4f55b71eed2bdb283b630fcdc064fb69e8d0,
        0x5bca378719ad01bb8e490d09e2326edfee66b954,
        0x5bec958bbafdde05df24eb286787a7baf0709da0,
        0x5c1038722843499568bf852c718dd1be535d2748,
        0x5c4943d170ebf608fc637bf32b9572cab9656cef,
        0x5c6a6ce88a87565e43ec67084cffb072ab84e383,
        0x5cd9876b7f0fd134f442f4e6c8a566f290cb7580,
        0x5d0c14a46ebb659ddccd5b8f5e9707a5714857a0,
        0x5d409e56d886231adaf00c8775665ad0f9897b56,
        0x5d538150ba7a5a0d4e828f06a621715d0739c09a,
        0x5dbe00ccf019b05c820b4a7cd23965ba02833620,
        0x5e416f15571f3783702c71d8c834d637c118d0d5,
        0x5e4ba5ebd9a0ad3811e48bcc10987d2a596cbe34,
        0x5e4cfce564d741373bd0078cb256e94696354c46,
        0x5e761084c253743268cdbccc433bdd33c94c82c9,
        0x5e789e540b84f8a26ba44532a301cfe71be4e002,
        0x5eefc7eab6459398d7d8017e4834a14ee74ba5ff,
        0x5fb4b747f462d245927c60576702175e64d13fa5,
        0x6016e38424ca8651062fb75ba1ee7bf90c754872,
        0x60566a64085bc0ffcf0ec89fa01ae811fdb878a1,
        0x607558bdf4ea9951ff8ef353f998df30e9cbc6f9,
        0x607589437a3b52f536706642a9b7c70192c37940,
        0x607923c2ba80b5fb8b4d556652c35af7c6408b1a,
        0x60afe4a20afe982e522246223ac50955c88fd041,
        0x61129032f2309d0bb73e00cc3ae411e4cbd9d95f,
        0x6121591077dc6898ffd7216ea1b56cb890b3f84d,
        0x61332fe07ee0faa8a087ba00f43d581871441139,
        0x6173b0709dea144cc3662894870b57c53564cfa2,
        0x6196ff2b973983defa84e65a03ad27408e9ecf40,
        0x61aac438453d6e3513c0c8dbb69f13860e2b5028,
        0x61c007fd72a4658379cf1816ab291a393013cf86,
        0x6296156d2eacdab2a999f9a0298595c48c7f9fe4,
        0x6302e214a2c23cd0764991bd0a25b88009dc5f3e,
        0x631d8e808f2c4177a8147eaa39a4f57c47634de8,
        0x6328e3cd82b5e55e53b8458d0e58670fca277254,
        0x6331d36c27d967c4261d59a8f80d58d03089810a,
        0x63ba834bff27dd1d80533a56ca27aa058aaa1130,
        0x63f6505e0525e9b91595d997549c5f50e061ad3c,
        0x64d3af907deb5e58b3300977977b6b134d4005ec,
        0x650ef38b2526e0bfa662e4a14161ff5808b48c33,
        0x65407b940966954b23dfa3caa5c0702bb42984dc,
        0x660750b98c3a53dd1303f2e43f543ef037d3f625,
        0x664b722629b4faf39ed4e5152fb540a01bc0e006,
        0x665873e39868e305acc0597d22bbecb313f05f00,
        0x66bfa41c915f86ac9cf63d413d2e2e4f0ebbab2d,
        0x6707fe1a8a2f9b8a10441778ac6f6be2ed991ae7,
        0x67436338992df2482cc6ea60f434508ec8669e38,
        0x67575538edda849ad3dcbabbd90d180bfcf63b48,
        0x6764015f3e54be1a2535558499b377abc720d08a,
        0x67695a8e976e25d5939ad31297dfcffc8d050ea0,
        0x6774e1ecad317629e4dc757e2b6cda27bca8a0a7,
        0x67c95e802b4aed3af7d736ead7269f79255cc281,
        0x67cd0dd5e1da7a72c3a27346d0240eef45135b05,
        0x67e4e4e73947257ca62d118e0fbc56d06f11d96f,
        0x6876374e4ac054bfca389109570ae15b4d25e279,
        0x69272d6e8b196247c5263fcdf5c7ed6a70d4e626,
        0x69a2fad6ac96dda502f7d240fb4ec88f85217705,
        0x69c40a12c9f9fae910601a81c19776e8b54593b2,
        0x69ebf644533655b5d3b6455e8e47dde21b5993f1,
        0x6a0485b788bf6547248e04d3fe63352a73e59570,
        0x6a3f39bb78fe5422b945fc65f89630884e01f9c0,
        0x6aa0520354d1b84e1c6abfe64a708939529b619e,
        0x6aac067bb903e633a422de7be9355e62b3ce0378,
        0x6ae345ab8b8bcf31949ff020670036d2184d2452,
        0x6b621efae668c0360008a587fe3550ab3b6bcbb4,
        0x6b6976aa97cd2473b388fa9b9eeb8cca4f5a77a4,
        0x6b99b52f98e4e3c74dc34d613271fd008317c577,
        0x6bcc2101b1c19da53d4d7e3a8dc3bf31cd5a04a5,
        0x6bd241caf6f8f6ec00c8dc7f3c030844b33fdb2f,
        0x6be9e82b25987ce66acd89130fee494edd0473ae,
        0x6c1176b55d9282d1d7d23c42fe089fde69b143f3,
        0x6c1bed58f3b5a3ed21add776ba15d07ae6b27d0f,
        0x6c37d34a895456aa29cabe0cacb60fc56309c7ac,
        0x6cbc9f5b9e1ef0f4a8cd1f5863871d6166b0e0f8,
        0x6cff57d9c54cea4d00b0383f1cfedfa0bc6b3fbf,
        0x6d18f74aad8494b789ae34b5455816f79664d209,
        0x6d520e0c7cad1592dc10dca4fb9ef906ca83460f,
        0x6d671b9c618d5486814feb777552ba723f1a235c,
        0x6da028cc8029eb2781e1d6cf2ccdbc47e67882b3,
        0x6dafacdfbffb78d9cfb705d62e230a575f9c019f,
        0x6dfc8ae855fa8ab7babb81ab7c8a6da7794f60fb,
        0x6e0705396110fd9dbb2829a8d7c5eaa56997cc61,
        0x6e0721c6ea3fadb0b534426ea9b35498c2c2cc62,
        0x6e579c300533984f15184162c8de22a1174f9755,
        0x6e8a38e5bc082ec8b5b13797663e6bd5cd98898c,
        0x6f2598c99722428563f852f49002c6826316c751,
        0x6f40c2684343fff77a135194eabf93fb9ba0fb36,
        0x6f61cdfef82136f33bf20685caacf83330f35649,
        0x6fad75bcb6e10652a24ce8fc6c87863d82bbe421,
        0x6fc6becae0ffaa08f699ec072f31983821a4d7ce,
        0x6fe7fa90756434645f0b0428fdff78e99dda0fbc,
        0x700ab49f4c0db9b82107365ec85b6f65252dc0be,
        0x7065662e9c0410c6ddc3da66a878070c724d44d4,
        0x70b93836427bdac080441156754d544b8c1cd396,
        0x70f4d07e1fd88c05a3995b2713e2263da9bfe323,
        0x715be90ea95f54cee2f22e6429826c5a8267f688,
        0x716bf454066a84f39a2f78b5707e79a9d64f1225,
        0x71772f99e83ed7f7650be9a2b8859b12f1aec028,
        0x71eb894330e8a4b96b8d6056962e7f116f50e06f,
        0x72402dada642ffda499ccb9989e202f0aa6e8446,
        0x72a6d005374db6b7975fb5768a1802f5c0979474,
        0x72a86acb084a413714db384cb4789160db01d23a,
        0x72daab3f36d2070718a13fc2e2dc3e3181f0de10,
        0x7328a771580b6e050a9ab85150807e73a94e5800,
        0x7338d86137052f0df6e9048d6d23e09735a99585,
        0x7369b87d6ce89b13eb86757d6512a3f0829c1ac4,
        0x738bc1e2f68f5ec58ea456fb4269b4b3f51714b5,
        0x73e06d54e450a51fb6bbccafde8315dfdf86ebfc,
        0x74034eb8d5b2e480825263a975e4cf82a081c959,
        0x750a54239138da5cad920f111994b0258f705506,
        0x750d59910000e09080919cae1ab84d097bcbdbb1,
        0x752befab22be45f4c4b9c8e9f127e8774abdd350,
        0x759b703efc8932e0d8404583a2e1fed68a726071,
        0x75e2dabcfb2edb0e63445ac9f027e3048508ea2b,
        0x75e695c60af0780f8c9fa79e37946a02f4481c09,
        0x75f66ed34c274ead52cfa25de9388e98e12edb33,
        0x76b752bc5b3e6a5a6d52e52b552e3138f9fea92b,
        0x770ff3b78f47ac7d4bfaf8b38dc81b0f588193a6,
        0x771b3e45383c878bbf0b291268344f9cc0011a04,
        0x774b9655413c34809c1f1b16b654465a89ebe989,
        0x77633305032b6bdf3ebdb373b3badccb2786ce2f,
        0x7764b49c156123e87e4953707e77697af22a1008,
        0x77710edfedfb7e9186cba71b258c75ea2aed5f84,
        0x777a7a579d7cca0c909d1f55be93dcbf872aced6,
        0x77dccc1b8dd186199c37c686eeda99675758afd0,
        0x77dcf9b046abbc358cf1c536bdb25ad406476689,
        0x77e8eceba525dbb05c6f1103c095d88882ce5187,
        0x7830efd5506c00acb9e02f7fa1f915dad045ab45,
        0x783431b152c3e83b0c4dcd602e62a2c55d442f9b,
        0x78b273f6ae8cc837951136b68ab10f980750e9d9,
        0x791e5a85ac810bc94a2231a2a90a756b8825d088,
        0x7935c0dd54deac04b5ad2e18910bcad319cf11df,
        0x797dd80692c3b2dadabce8e30c07fde5307d48a9,
        0x79cb0a382e0d83edd717f2f62b6f1227fa1a00ca,
        0x7ac81b3172870397496bd30502a07cc9bfbb25ee,
        0x7afa6687b5f19fff328b67fdeb8a5a77ba5ecc93,
        0x7b03cbe6fb080761c3fbdc88fa65c7ff78eb1074,
        0x7b3cae4eace26ff56ac03ce6ad0e389f007375ea,
        0x7b7161eb9195cf775d8b3d6026c1c44af4a1b440,
        0x7c280dbdef569e96c7919251bd2b0edf0734c5a8,
        0x7c66455c8b895f375a7c308447491205eedc60e8,
        0x7c6eee35be1f1f25cef65e01d1a63c994c7b6978,
        0x7c9f63720037d76fff1ccf917ce3a0915239b908,
        0x7cd02b7c0d42b4c6e6198c6c98b046f52a0f78f2,
        0x7d2768de32b0b80b7a3454c06bdac94a69ddc7a9,
        0x7d53e127357f153d94f304c2840562b50978ac45,
        0x7e2c2561a6b6cbede449fb41adfdf4d7ccfd20fe,
        0x7e8ba73e62dc430a4fc76e7bb4ea8de62cde5fdc,
        0x7ec68b5695e803e98a21a9a05d744f28b0a7753d,
        0x7f1d29e70c644c387ded640b28e106e29e349074,
        0x7fab04ff2717d9a6b71a51c56c29697179597d40,
        0x7faee4175b4ac5ac117106ea726b7c373c67a419,
        0x7fd46a66b5ed6dc395603678cf9be8846e01fe25,
        0x7fdb59a3232f435c50b9108361e38674e25da87c,
        0x804acea60f3ec577117a7671325269572a7a5478,
        0x806eea930a2d5395829275e498c3a90ed56a4e7e,
        0x807981dccf427ccb26606da1394ea0a211c88a3e,
        0x80e50c772533acac04e11d800567ed3810bcddce,
        0x80e552c3be97d95010fbd5af5b64a0e127431956,
        0x80f545e27b6b486a481f875755ceaba59d7fab24,
        0x819662ab6fe32b52100fa32ae3e0e8b36b4c5638,
        0x81c5cdf4817dbf75c7f08b8a1cdab05c9b3f70f7,
        0x81cc37dc927ff3065ce5d484a3d57fc8a28f2b07,
        0x81daa355c5087b9a886c30719ef030c468a49e92,
        0x81f8ac1a4756bfe9d7ce138c0c3bad2cb5e8a582,
        0x81fa50cbe6c7ed61961fe601b7c5ac334c2c84bb,
        0x8207700085333e61b38e628c4102fd4bb190206d,
        0x826ae6f33f659558f10c30903b8b6f95c43048a7,
        0x82bc9b419cec3aefdbfbfefef1da625bd8086927,
        0x82c710b9b225b43c0c90f097db31f5f10a7f86fa,
        0x82d2ce1f71cbe391c05e21132811e5172d51a6ee,
        0x832dd5f17b30078a5e46fdb8130a68cbc4a74dc0,
        0x834719bea8da68c46484e001143bdde29370a6a3,
        0x834b16f76a950bfcdb517a533709f81e58c5a83e,
        0x836f56750517b1528b5078cba4ac4b94fbe4a399,
        0x838607b2520add0e22e09c968936d80f81cd5d03,
        0x83ad5a0f177d3824f2e9aa12bfce3d1cab354354,
        0x83c266bdf990574a05ee62831a266a3891817b5b,
        0x84173dde1364286772f92aba7b2332cae06b63cd,
        0x84764854cc3cfa4904f0b95dba190f4e53f271dc,
        0x847a9317e8408933ea53ac5db672f5469a2d3c4a,
        0x84d14b0b5c78cf33c4f07af464ad1f38f4cfff34,
        0x84dd36a00356681878260be6b631ec9555df1924,
        0x854b252ba15eafa4d1609d3b98e00cc10084ec55,
        0x8553be506f8693482648ac4295f7e02794c747a1,
        0x85f948273bdc705bacd29bf5a2c87067e8d9d63a,
        0x85fbf7ffec13dea58de0e611cbe2460f8c677c8c,
        0x860ce7e3b7a8e96df54ef9b733494e0804ef0ce5,
        0x863c32f64f0d6e23fb0d0e76b884c7a08638157a,
        0x8689bc2a6649b7589decce8b938e053e24709d6f,
        0x86f69590c42725d0e31e40a1dfd30d5c1a7da07d,
        0x8723b74f598de2ea49747de5896f9034cc09349e,
        0x87331e9540175b65184972b59943a9877541903e,
        0x87870bca3f3fd6335c3f4ce8392d69350b4fa4e2,
        0x879aec0aae98ac89598ae8f765eb9a9ee307d16f,
        0x87b0201aa5ed9812d0ecb2b0a79f9cf670986096,
        0x87c414825ab3d1e9bdc773e9b1fd968822c9cf51,
        0x87d99f04082f56ad480889d53eca913318a1876b,
        0x8848ba55025ad17333f953d61fcea0f7df8a207e,
        0x889b0ab73a262759e1da530ea027268fd9c2b35f,
        0x8975da5fcbfa293adf29fe2a6485971419ae7182,
        0x89963076d2abcf6b3c449a8f0f69439c47c0464d,
        0x8a520f77ad93e07d40e65120f1473c39b833bc8e,
        0x8a8d2b4633a1b3eb16fbae13ced96e79707b524e,
        0x8aeba05fc9d83553db7bf85d7a3f022ebeed7f36,
        0x8aff4fe319c30475d27ec623d7d44bd5ecfe9616,
        0x8b2d7534ffcf6c2a9226f439cdac26c6666e97a9,
        0x8b5b205ae1e241974d06695a1f09612069b46d6b,
        0x8b69725a01ea305b3240680d16bb8561373a96f3,
        0x8be237254c0832ff642ad0cb2bdfb8f79d7c7b1a,
        0x8be3fffc4fc66810e69449dc746e6ef7eae78df2,
        0x8cab7bfecfa037bbf130e07e41a6d5f9705f1459,
        0x8d1a625517ed9120a8ba66d22db66ddf7fbc6c52,
        0x8dde384022d4de1d6c67891a8865f551c444dc4c,
        0x8df2b252d4d8d0e1e05d656f054329dda0f2f1c6,
        0x8df8031519d47d09cdac9f64e12277403753101f,
        0x8e35e3aa6efbc8d11eb4f3b743f180257c80e517,
        0x8e4af2f36ed6fb03e5e02ab9f3c724b6e44c13b4,
        0x8f26f6cd81a401b88f8061ae8cef842a28a9bb1b,
        0x8fdd241cecebe8c288688288eb4bab119a3673f8,
        0x8ff7ba15eca92d22e189dae5b59af82b40eb34f2,
        0x904f246f0fbfebfb80029dbd6ded38c611e21798,
        0x908027a28ed1c8ff783e1a895a6c1d135692cf86,
        0x9083e7aed4192c8dc8ad799acb6e1fae23b46f6c,
        0x90f06ff8b290d8a8bedb629735c9141c199ea957,
        0x915104922e6a55b00b7245d56ee950cd591782c2,
        0x9167ff08c18ea05d70d5cbf0c576a33dcee6de06,
        0x91a42eedbe8ed78c4ae123584ce759ca930193a1,
        0x91fa3167591fe29071f265d076b64c22a89ae9ad,
        0x93ae03815baf1f19d7f18d9116e4b637cc32a131,
        0x93f9b0478d8030f7968617b8c305bf3413f7f2a2,
        0x93fedd4b8d0e177ec884b88a432aa2f8670e3118,
        0x940fca4be8e0d43be75acc8136342f936f2179e8,
        0x9426c7a40d5c9dd709cbc2894a7e6481f265b6bb,
        0x948d144bec04acb6b95da53dae0f89eb9626ae62,
        0x94cbd5633172dcacbd21509624a73c9f53c02c5e,
        0x94dc4b34948a8196bf4fcf55c8496b11501669d2,
        0x94e0cab7e141c5e77952ccaea593986ff5e56daa,
        0x94e7a5dcbe816e498b89ab752661904e2f56c485,
        0x94edbb8f7543593ff1b8d2871ec4730b59c97888,
        0x951ee1b93348532fcaaf6b9b240336c1f03763bb,
        0x956d8e0a89cfa3744428c4641b5a53b56167a7f9,
        0x959ae4dd74fd525b33ff0ff776b4b352abd48322,
        0x95e02c1af3796fea07d9463bfb43df540097f248,
        0x9634ff433f9cb4fa16451ca146dc7764dc89658c,
        0x9654b98a72753c543dc9a6e004690ce611b66913,
        0x971c18736dc86d005b9a1b3199c85d464c7aa167,
        0x973a023a77420ba610f06b3858ad991df6d85a08,
        0x97c72647be549c6079dc95235271a9a0fe7ecc21,
        0x97ef9d52b4f6b70d1c803877048bba6602fc628f,
        0x97f5e752ba5b2635e38c72a68ea8deb8027edc82,
        0x97f724ffe98bc6849d4a844e56de68d807ddc54a,
        0x98238ee86f2c571ad06b0913bef21793da745f57,
        0x982403637e2ac3f66b11beff6438f13d09746478,
        0x98281466abcf48eaad8c6e22dedd18a3426a93b4,
        0x982f055c0bd8ba523f9af8a5eb3bf6794d53022f,
        0x9851057442a55e349977b0ce644e19c05308f488,
        0x985b51e59001b6398f8a18967b0fb1266373be48,
        0x988efed5c293591e3334f93382568256b18d2f93,
        0x990ba045b5f5ab53bb4c52d6adbf568e4048bd86,
        0x9913790dd5d3d8389f682a15e4fa90a22891ff49,
        0x99504f8b31e393666a0eabaebaa8200956442b01,
        0x997733888e6f5606e9f0fd18c09e4b46549cc11e,
        0x998d761ec1badaceb064624cc3a1d37a46c88ba4,
        0x99b42158986476dc72d7688861bb9be21993ebbb,
        0x99ba39845c4a12341c4b8cceba1f11f4f6f84046,
        0x9adfd4f6893a6a899382b7ea723c1f7c1151e33f,
        0x9b0d0dad7d9afe05cfbb1ac7fc7e66011e480c0b,
        0x9b0f7de82459897ad2a533e7cb451f4032ed4e57,
        0x9b3310708af333f6f379fa42a5d09cbaa10ab309,
        0x9b62c8d69acb1397f585ba63eee2597c5bd0f644,
        0x9bd52f2805c6af014132874124686e7b248c2cbb,
        0x9c080b03f6497bb656d40dcc425317b2279173e4,
        0x9c6bdf412723adf2798b163638083783506b26e3,
        0x9c6dc890a15ce3540e099239a91c714c62279109,
        0x9c6e67fa86138ab49359f595bfe4fb163d0f16cc,
        0x9c76611f0cb2b45f988da600dea245cddc80ac6b,
        0x9d1c3a8a70c1f586256117399304e6a48f657838,
        0x9d289de828e7616b062818abcd3f9b0ee6df6e44,
        0x9d341dd568da14f00f10cdeda6c5cafae916262b,
        0x9d4265a05a6a0c7f3ecb179f4ba5c3197cbb8f16,
        0x9d8eee02cf1ab1834ca38e7abffb2104a6bfe972,
        0x9dacc11dcd0aa13386d295eaeebbd38130897e6f,
        0x9dfe12dbd94eb8294b047fabe3142c5d7178071b,
        0x9dfe82d2a2419b143d99a36789c405f2d8072c1e,
        0x9e714434a1c94b842b75631a70e07d13f2575368,
        0x9eb176eef73ef3df0f61024a5675b40058ff705a,
        0x9ebf0c19bf7dfe859820cc09e846114b53814e52,
        0x9ec0722a0bc021685ad3c5b895241c345a829c9a,
        0x9ee58f0618d2bf130b73f2d843c45c69548b981b,
        0x9f12d29c7cc72bb3d237e2d042a6d890421f9899,
        0x9f6981ba5c77211a34b76c6385c0f6fa10414035,
        0x9f6d1a62bf268aa05a1218cfc89c69833d2d2a70,
        0x9f7ea4686c60e69b224d8bbe685cb1313c6ed5de,
        0x9f936cd7bc9c7aa90bbb27ce1b961655434754cb,
        0xa020dee164d92c48ed064b163cc93b582197346a,
        0xa02c5247a0d09e9fc4ebbf5eeee56de17e0f45d9,
        0xa052407c4d901212c9eba773dd3d2bede050a3c1,
        0xa0dc7bb83a6c755fa1291e466a48c6a9f2418a09,
        0xa0e8c3644421e86566bd2ff987a1c93a466ce00c,
        0xa0f359789e29d8f624d8c3fdb3f45db65d70fb4e,
        0xa10bdc927d70325326d71fa7971f7b0e4afff702,
        0xa17581a9e3356d9a858b789d68b4d866e593ae94,
        0xa1dd4b8ab586fedb1464938ffaf8c34536122adc,
        0xa2038a5b7ce1c195f0c52b77134c5369ccfe0148,
        0xa264e81df3c81953eebae182441811e5ce894632,
        0xa2709c6305b1607e51adb1eb215430f21cb74f31,
        0xa28c23a459ff8773eb4dbe0e7250d93f79f1fe2b,
        0xa28ee7ec4756b4c3340c30a8c8cb8bd708e1dcdc,
        0xa2f045ec60c624c46f1075fc589df0f936f822c2,
        0xa2f92e2db62c13409e3b8aa9f5660fa2c7e909fa,
        0xa3081677c37b9b165c975fa204b4e699e7f9dd46,
        0xa37e7cdc557f3c7f745fb3f337b6439979662c46,
        0xa3dd7035a104b6c3659570b9be0ac4dfa79c7a57,
        0xa3e0943d0196f76db58d3549c9a7528ef4ac335f,
        0xa4028acfbf7d471ab59beabde16248b1d05ef225,
        0xa4507bcd0727adaf624d7de7cb6cbf23c5d74ac3,
        0xa45eac8e33168cefa0b225f500e6d93d43b8f1af,
        0xa47d68b9db0a0361284fa04ba40623fcbd1a263e,
        0xa4eddd4a14e9c6d29b899cf03f8642efcec167ed,
        0xa52ef44448273eaba27c38c47d1ed9bb28ae2ece,
        0xa586cb265563ff36dc1f912ad9b06f7124bc6185,
        0xa5c45e89bf494f62e2725b092719353f18f4bd2c,
        0xa626c933e9fc8d37cf2d8217f49309fdb0aa21c5,
        0xa630e0339adb0b965c9c51e89e2625fb74831f40,
        0xa655d6f7550b43b73948febde6cdc7bd201ba218,
        0xa66957e58b60d6b92b850c8773a9ff9b0ba96a65,
        0xa71b1c801d3be7e72d8f715377220f1bcc06b7a1,
        0xa750be39dfdbd5bdfd8d8fb039eab6b65d04f208,
        0xa7a064f56fbca60cbed47ed3e13c4b945def7ec3,
        0xa7d82f4a09168d505ba3f57e59bddb937a11ca82,
        0xa8429e019d7a9f9ce3e702fb6a9b99ab1c327cd7,
        0xa85621d35caf9cf5c146d2376ce553d7b78a6239,
        0xa8610a2faf63b7a73b6fde41012a2fcf5c80e5f5,
        0xa8c0ec7e552932920fec67ea9e98a7544e75404d,
        0xa8cc68e15d50c1c586b5b0d6e1d4d0ef620fdd10,
        0xa906bf6366f5fc3d6da5b3d9ddcd488dbb0ebda6,
        0xa931c2dfde979bcf2c9a13033854ed1e3107876b,
        0xa94f9ce821c7bd57cc12991cb46ca19f5789278f,
        0xa96b72470f4193a4e637de8bcc6a009d1dd360a2,
        0xa9902f9210059171c52b2721424e00f48821dcf3,
        0xa992d3777282c44ee980e9b0ca9bd0c0e4f737af,
        0xaa341d82e914117b4082d03f11af05cfd4c4b007,
        0xaa36627d029b3afdfa694a7d26736eb8a1884732,
        0xaabc07a47d2a63a9b06a7924a0780c2f3cae7bf9,
        0xaafae2e046c6358918b4c00aa2cb38af349c86e4,
        0xab033a05393c274e314d53e52ca62c72d8408d3a,
        0xab254591b63138247eccdf82170eb64890d36b1b,
        0xab2726daf820aa9270d14db9b18c8d187cbf2f30,
        0xabbe766f216f689818c3a1f98647ce4e41495325,
        0xabf10683ca5ee91ae67bc9d99e915f94e87431f0,
        0xac193c221a2e22990f36fd388c2974ee2eb0ff50,
        0xac19cd9e5221dc1c22444c2f0403fe468fa804a5,
        0xac73efa7696dc1c1617bbc20aec64422c8b70eda,
        0xacd489adec33cd7c46fc448cf77376f1eaf5f3ab,
        0xacdee5667866cddd287e1f49837d1b6d2ba8bd45,
        0xad1ba129544ca6cdca8926b2601c463b50675771,
        0xad31be884b0a20237077820318a74a02a449095c,
        0xad528943cdfac16e24f15a2bac72067f16dbfe40,
        0xad75ce6354f87f3135ce10621d385d8d1e2562c2,
        0xad857e37bcdb3dd0712f5f3267d33ec1085f1a1d,
        0xadc94a81934fd5382b21daf0850b835e8415104c,
        0xadcbd68afedb0bfd2023f95801ebe92329c4aa25,
        0xae05cd22df81871bc7cc2a04becfb516bfe332c8,
        0xae412543a3c78b420e0fc6b50734e7e7aeac63bf,
        0xae4d563fc348e0fc3697ed940b23a86779e095c8,
        0xaf155d7768986fa6e48adb79e6e7a4c464040f23,
        0xaf5372792a29dc6b296d6ffd4aa3386aff8f9bb2,
        0xb02b07429477ed07a9fe70e24a6e2e2408c2d432,
        0xb0465546e8d70e667d4a187f66ef959b1522cc77,
        0xb04ad3337dc567a68a6f4d571944229320ad1740,
        0xb06b3ddce496ce6a5b154034ee33d71ec4e4ce2f,
        0xb07bf05af5a13d357aa1220c661bb0fb791bedcb,
        0xb0ece6f5542a4577e2f1be491a937ccbbec8479e,
        0xb0f18f0d4882416e7c77c0121ba86d8df0e8ef98,
        0xb101113cfc272367a33a4b3b725766ac1075c548,
        0xb15afab996904170f87a64fe42db0b64a6f75d24,
        0xb1b16dd4e2a63c1565f3efda97d046165098aa38,
        0xb1cc01e6bb4a0cb9110443c0cb76b7931d4fabba,
        0xb22ab6fba71d5064a3246875c46dd521d9b00515,
        0xb2a8baba27b5d45db0a4e58275caf62debca7aa2,
        0xb2b8ae9a20c1ff0ca12bfe14644052d196548ec3,
        0xb3321419922313c45cf4adf4378a9fa346e5c33a,
        0xb33fe2e97be9fa9423d383d5927c0f4557e83396,
        0xb3b36220fa7d12f7055dab5c9fd18e860e9a6bf8,
        0xb41b0f1e5873784067db2bf3f63090b5452f0818,
        0xb4f7761c459d09f414e1190df275be3e24535750,
        0xb5347b3d0daebd2553844d80b4cfc96d5df2b378,
        0xb53b4b2590457be63e1dcdaffa6a18ecd44d96d2,
        0xb55da3d3100c4ebf9de755b6ddc24bf209f6cc06,
        0xb57320b253363bf749d5ce6e66592fdc74cce6f7,
        0xb5b3a379e56938f78b139db8b40a9aebfdb7fc9c,
        0xb5c0ec2b53b87720f2d99b75c01c6d4da0e724f8,
        0xb5fa20eb3c1a146e1090f24cf3c7d60263dafa71,
        0xb6345a630d38b66737e8dfab44734d7f0703073e,
        0xb639d1b47215d1bc6e2d33b299b3f386627c0f2b,
        0xb6761fb99062f6dbc09395f6f16df239720017db,
        0xb6c9363db7d651106da38c68f34253688fa25cda,
        0xb74e7ee9a47e3271a2241a069bde8f0e6ec7d68f,
        0xb7522c867b8afae5e89638b59fb38f31b0821795,
        0xb76e9e04d4356756c9b8e002cc4dabfa4e02bd93,
        0xb77e25555c2b3e6bce5329d83efd248534a907aa,
        0xb791d25654bd99fadbd1db707f67103778136db9,
        0xb7a59953a602dce8ccb28d0723a1ca043a6a9077,
        0xb7fc5ecf8e9f1ddbd8e039e189c7bbc575be23ea,
        0xb85313155cfaa1bf592bb157b46c3554a7652b1f,
        0xb85782fad5c5c5f88dbd1a69e2dcf8bf0c303bfb,
        0xb93d4928f39fbcd6c89a7dfbf0a867e6344561be,
        0xb974d4c9f4b8ebf604fe7d1ec62d1870b8d6dece,
        0xb9bb64efc130f14ad7b86e2419f16119a0656b6f,
        0xb9e422ef76a06f2b30361d821a5f4751073771c3,
        0xba1b3d55d249692b669a164024a838309b7508af,
        0xba98fc35c9dfd69178ad5dce9fa29c64554783b5,
        0xbafc1a885e25c6f594e06f12edaeb46858547724,
        0xbb118aa3ee6ee1941fc33eeb3889d41c639736c6,
        0xbb34cd53a209c65d6450c4f0512ae6c390925cde,
        0xbb4b56196da52adf0c343909049cf62273d69e4a,
        0xbb97b61ad6747d337e5805f2d159d275bb1f0828,
        0xbbbbbbbbbb9cc5e90e3b3af64bdaf62c37eeffcb,
        0xbbc4bc013f1c9ed674098a6d156c02c0a21a285c,
        0xbc1b97a5d44e69c86a3e7f1920acedf04ed99813,
        0xbc35161043ee2d74816d421efd6a45fda73b050a,
        0xbc4b4ac47582c3e38ce5940b80da65401f4628f1,
        0xbc99605074737d36266f45e0d192dde6cfdfd72a,
        0xbcb396cd139d1116bd89562b49b9d1d6c25378b0,
        0xbd0ba0a3f3fac4db58b11512b9c807746fdb2e6a,
        0xbd360bb80e6cbe86e533b672df6bfc054602adbd,
        0xbd43ecee34699d387809f5b76c30c1f3f353e88b,
        0xbd502e1b5235a3a6bcb97f6e4a5b9d6317d80bb7,
        0xbd858dcee56df1f0cba44e6f5a469fbfec0246cd,
        0xbd9a8701b0f56b758bcd4ace08daf097e236e0cb,
        0xbdd982600dc2bd55f6224654674ac912b64749dc,
        0xbe0a16d3d822cf320ca5723a4a21172fdb0c22ab,
        0xbe1dbdf9f679eb18200cf9a38288aa47019adadc,
        0xbe264cece20d10bf0a64d0b91c21529c7fa02aa9,
        0xbe4089616039ec3f7361b7058d92a90246ee86e0,
        0xbeb594136510d778bb4b843e60a1984a64bc40ae,
        0xbed968285cb7e32463dfc1324c329ba458dc650d,
        0xbeef74e58faf25877db0dee1ee0f953a5beb5f7b,
        0xbef0c894ab4020dcd533fd753bf427662f3f7abe,
        0xbf10bdfe177de0336afd7fccf80a904e15386219,
        0xbf34cf6f1c098231e16d7be38a2ae13efe9b92d3,
        0xbf68e38e83a083bd664d7ed647a6851d1b591038,
        0xbf790b0c6126625f4bf3452ca48996cb1fb0a745,
        0xbfa7f9c1983ae40738ea0f128e58aa704461aa3a,
        0xbfae1f099e9ebd8481c127dc1d2eadc7faf636b3,
        0xbfdc482616787b420bc6c710212fe3167e7198e9,
        0xc063bdd3181356f973c3085db60074262462a8f3,
        0xc073abfcaa318157340bda9afceaf749f9c1a43e,
        0xc0a79e972bf870e309d41c783ac27f56853c8768,
        0xc0db885b24ffc457d79ec073dc3de73c24b8be2d,
        0xc11d6b78d8c609a6cbf66e89dbfea06b011b0aef,
        0xc13e21b648a5ee794902342038ff3adab66be987,
        0xc19e5159ac8b3ac7d154d521e0b83d827a0e0c9f,
        0xc1c51c5c9efaf0c485aa1097ae9690b5e102975a,
        0xc1ff5490651b9b8d0400b0146e7fb174b90e315b,
        0xc255fd08371d754775d2c3b2865695fc10307def,
        0xc27b9587414f7d725e89b989aa63948a93f8db71,
        0xc2b12567523e3f3cbd9931492b91fe65b240bc47,
        0xc2c4abae84fbb5b7baab52301a924b1f986c66bd,
        0xc2d36f41841b420937643dcccbea8163d4f59b6c,
        0xc31e04858b43aaf7695d91e36ad7ae179951d3cd,
        0xc364fd9637fe562a2d5a1cbc7d1ab7f32be900ef,
        0xc372075bdecf92a132754b67b8f8a1430d2f9f23,
        0xc3c1498b9dd530e643e0b3718ebf0ed28429655c,
        0xc3d688b66703497daa19211eedff47f25384cdc3,
        0xc40a68b5e536632b6572283f996b830b34607d01,
        0xc41252d4f61d25658cd83cc39942c49776e1b0c5,
        0xc42d337861878baa4dc820d9e6b6c667c2b57e8a,
        0xc455d77597353264e4ba9bed7ac9daf8e05029c9,
        0xc46253edc8adbd49e9286d07deafe0186789fbca,
        0xc4984bb39465465432321519839c489f4275b164,
        0xc51e90b48fd7fbff316502b85a71e0ebb1ee5238,
        0xc532db16bc0530ed4920aa84ee6f84bcf8f83ef0,
        0xc58eac02905d34678f552c90de2d4c94bf987b12,
        0xc5bebbd642eb18865b757e8a23694f99b04c2a7b,
        0xc5ff8dde483903ffd2fbe5bf54a02b80f2bae7f7,
        0xc60400289b32e840909795a063aeccfb093e0b47,
        0xc605471ae09e0b7daa9e8813707d0ddbf9429ad2,
        0xc6137bc1378c2396051e06417704d31615f77cb9,
        0xc62f53a6e4d8d2cb7ddc115846c86d6b3eb54243,
        0xc67963a226eddd77b91ad8c421630a1b0adff270,
        0xc68bc0a9b0544f0b4aa28ce253f9e1b28038f2cd,
        0xc69a09a20404ec10e62e5f0b8cd8004fa9718b3d,
        0xc6c60104ed3db10074537b30489a0b744add9545,
        0xc727069c0eb261be642272fe3848518192683ffc,
        0xc75d9591606f49a560a78ca1615179d9c3ae24c6,
        0xc7c0d22618723396e1a1701caf12cd9a6a7af874,
        0xc7d526efefa2e3073531f9e054f5c8cd1d0ec636,
        0xc7de6cca1f2af5faae1c098cc382287df9c0c3f9,
        0xc80d0013bc89ad23543dd78967e9e109146726c3,
        0xc81fd3ef5039d433e6015ee51e2019e59962fa34,
        0xc8e15b6c5ea2026c23b8acf8a8be79ed9fa4c5f6,
        0xc8e65f993c36da55eccccdc47d56de3b1c3c5d4f,
        0xc943c1cdd7b3fbb6a77f571698406b418c902f0c,
        0xc95a652e3f6042ae884a141925b274d785af6103,
        0xc96e696ba60a0eef3b74de142e0a6e67f83738cd,
        0xc97af70ab043927a5d9b682e77d1af3c52559a4e,
        0xc9b2ad82e70843c27ae4ec17a3363bcdc9093321,
        0xc9c5382ab772085112e2337b2640cb00afd964aa,
        0xc9d8768989ad7a202a808fb35c51bf5ed56055bd,
        0xca2328a5487a6ac29a16a3342eeced14e8fe330e,
        0xca452aff8729c9125ee448e60e8099ff6f4c3cf3,
        0xca814720257b3c9fd2a446d53f0b6acd7aaa0be0,
        0xcad0be6e135c3d2859ea0c872ccd510c962765b7,
        0xcbc9b61177444a793b85442d3a953b90f6170b7d,
        0xcbe38165263229144eb01c1eb0f913e691260f75,
        0xcc029ae7dff547fa893f831bb4a0e99b6bcb6ae0,
        0xcc20c3d32592c5d3a07742b0f8ad573d60b4bcdd,
        0xcc3f4c0aa2867be66551b1c01cdca393a3b01d88,
        0xcc45184138c6de9aa4e15d6f83fc737a363bd739,
        0xcc68543a13fd9c2a9ca9fe16e1b98f68c93daa10,
        0xcc99bb35624ff78c486413c721c0be7c6cb5b0f7,
        0xcd9eb0e024695429f7fd56c4df2bfc3e07707e0d,
        0xcdeedea579f96147b93b9c792c337d37ce53c4c6,
        0xce45ef0414de3516caf1bcf937bf7f2cf67873de,
        0xce8c10434737318cbdbda10b8dd8fb930ebcbed3,
        0xcebe3008bdba095a08b3ea6d5600cfefbfbb11ec,
        0xcee57c0f5060063f6875cff54225f814db604150,
        0xcf47fbe97aae77b8abea5e1f59c9bcb808a8d47d,
        0xcfc6a55aa72dcf3755a515ae8b82552028b63d2a,
        0xcff4f40f08e2eacdbffa04c672477b62cfcf15a9,
        0xd001f0a15d272542687b2677ba627f48a4333b5d,
        0xd005125e525664fec9394cee5466da15262ffe01,
        0xd0513833518b45cdb0f4c08dde470d324ab6a117,
        0xd06836f33c9c3c1d372097952c0e60240b1a3fde,
        0xd102c20c4b1a3556f93ba0218939590d9217ae9f,
        0xd1112a8b8f13f525639ed2697645cfdc7cb761d5,
        0xd1552d878fe4869539ba4d03d207b54913a5c273,
        0xd166d1b384eddd3631bc32c506d84672193d98ae,
        0xd185731ecf36db79787540bc2b4bb40e8f390c9b,
        0xd1a6a3b4f22bbe611be31a0e7ec359c4de1d6902,
        0xd212297ea3e344f1a4f33b34163d11aa324806ce,
        0xd27159604ae512c056cf282933b838a4d38b1d17,
        0xd2a7fcc10e5333f88eb2363881ac2f2593320660,
        0xd2c334ead25f006e98d927fba7452dad481f9ee6,
        0xd2ca0cb2d79ac4ba663d193d04f3b5b266951df1,
        0xd2d9cabc53672c3fdfd625717288431082c7d548,
        0xd33c4233414794154a5d68fbfdd2db99be61f901,
        0xd34cd67dbe8e029093cb9369bc1543787fd0b49a,
        0xd42dcd0f5fd239acc9cb6845e544eaaee51f11ca,
        0xd440ba5122d68626b5da5399b7157f813735397c,
        0xd45a56f5b67eba836295b4c95fd6ea48d1334938,
        0xd4ccf87cbfe6c1f1390706667917b5fd3ceb43bb,
        0xd5020aad0cf1ab6f1c020ba8b14b37e5fb869f5b,
        0xd50cf0252c772ce80fafd55d016dad5bbbc4d4d0,
        0xd53f83c7ca5189007c09b5d867a8116bc0540724,
        0xd5695d1c3c02dbcd8b004343459f1c9d699ff95b,
        0xd5b4cd50dd2a7dbc74347e572f730fe1eb286a67,
        0xd5b786e64eb320940eefb1570fa4c82ec54dbf72,
        0xd5f9afc441ca3f72b22d0b60d53e55b966c8de64,
        0xd6506db835b465d5d823add8667362d7b86cfe5f,
        0xd67c55a8dde667d2eb7f66a9363125a2db24eb17,
        0xd7b67cf0e7eda8268b0f42de82df87dfcc9a8537,
        0xd80d397dd0863e7cc437bd3b696f2496c234ced0,
        0xd816347c7e12f9649cfb94573035d581836a2030,
        0xd820c8129a853a04dc7e42c64ae62509f531ee5a,
        0xd89489eeec8a497e22e64e31c52e97ac9ffea5ff,
        0xd8b27cf359b7d15710a5be299af6e7bf904984c2,
        0xd8b93635b8c6d0ff98cbe90b5988e3f2d1cd9da1,
        0xd8feddc926acf23be9e2e7651323160de0c7b370,
        0xd90f695d98b6e1faa7ba516a777ff12cc3c111a4,
        0xd9bf69f6228eddd2bec11a32ed400f36c794e111,
        0xd9e758bd239e5d568f44d0a748633f6a8d52cbbb,
        0xda086178397b316282512046b65f451b89f873af,
        0xda3b2e94728f9585d95bf5770c2dcaaf92618045,
        0xda8a66a3bd832b02f331330cccc94d8e8987e9c7,
        0xdae9216e77fef9cfae15b57783d99c99b66de0d1,
        0xdb6165bd1f90cb507f30abdb42c4596ce4d894f4,
        0xdc1aef6cf0f13267281a0d3547d205ea32287e49,
        0xdc3f589dc09cc120a1ccf359a3fed22b053eceb7,
        0xdc41f8da76f4d08ac34be750695937fde32606d4,
        0xdc685c0b34edd19f702a8ad4cd4d8279f6452ac8,
        0xdc6d457b6cf5dfad338a7982608e3306fd9474c7,
        0xdc8cba68fb1b548ea7f4a3d313ba95c4692b9904,
        0xdc90d461e148552387f3ab3ebee0bdc58aa16375,
        0xdd3ec72d544f91840a02cfcb2e1e77eed418b11d,
        0xdd4b93673472648c4fd8f1f527d41a1403743fcb,
        0xdd53c053962771075085fd22950c1e8fed669dca,
        0xdd6d84bfb01f9e9a938347d1f87732390268f9b7,
        0xddd082d01852efccec0db5477f41f530ecb0c136,
        0xde60b6090570c87d9ed0ef164c381469184758eb,
        0xdeae9a720142c8bb217de7f9573053f35d9425c1,
        0xdeb244bc73c00f2c7dbb47fa4db9674613dec12c,
        0xded27a6da244a5f3ff74525a2cfad4ed9e5b0957,
        0xdef4e611b31dabef4d140e7fbb94e96e19481de5,
        0xdf3d2053997454bc9dfdc859e3785e24a8f4518b,
        0xdf78489c3cfc738194afe34fb3f379c0a3e0c5db,
        0xdfa6451eac51c913003bfeb52418f55376996a64,
        0xdfd1cddbbd9cbeb274dc45a91e1a40939faa1ab6,
        0xdfd25b2304f4f08031b4125ee49ea2df6ab8b19b,
        0xdff5497d5733a603d4c9162dc5bd83c6306ebd5d,
        0xdfff13b3d6c76386cea1f950ebd6c3259740b791,
        0xdfff70138fc73f0d71045ab51335f8a33fed4467,
        0xe00a44e1210bae0eaceeeaf202c349d4b16480fe,
        0xe01354f8a8fa44e87d96574d1e5bcd78d61d6ebe,
        0xe067311975278b7e7b81bf57d2a9e58e3ead75b4,
        0xe0695883730ddd5eb322a601e08890c301ffcc71,
        0xe0a80d35bb6618cba260120b279d357978c42bce,
        0xe0c1bdab9a7d487c4fecd402cb9b4f8b347e73c3,
        0xe0dadc92659a7d3ea89006fb2ba9920fe8a1bb08,
        0xe0f2bee393888640cfb0bc22fecda03620f92cd1,
        0xe0f8c07282bdc7831baea448c2f6bfec8eebdca7,
        0xe0f9409e2457787f14ca8c709248ce9452334e74,
        0xe110ce19a0402e4f52619317047b6ebce464d635,
        0xe11a462235a39c90921c4a59d4e8b2707330bcf2,
        0xe1900480ac69f0b296841cd01cc37546d92f35cd,
        0xe1ce9af672f8854845e5474400b6ddc7ae458a10,
        0xe1d2a34e34039711a655ac06bc1dba6f7ab786b3,
        0xe20a71f4eab87da446ff8d477637730c6011ad09,
        0xe232c49e0b43e5f50ca6797d6ae761e0976fd644,
        0xe27a96f4c9528e3d32e6f31c6aca9281ebea0338,
        0xe27dc1bdc3f47e44dda0b90901f3ee61e43ffe77,
        0xe2b187502b655be77bf04261f879c5cf3fc0639f,
        0xe2d6a2a16ff6d3bbc4c90736a7e6f7cc3c9b8fa9,
        0xe30663c6f83a06edee6273d72274ae24f1084a22,
        0xe345971c89923a0b6b4119bb7d91315915d3318e,
        0xe3b66ca897b4b844d5a8ee7a30982fac0d126760,
        0xe3bc2926178721668b2c02e7214fc6c4dbbe4293,
        0xe3ca8369346a35b0633da9a4eb48394478c8bec2,
        0xe3e33b69a9089d1b556c6aa9095291c7ac4a681c,
        0xe3ea69f8661ffac04e269f99c14ba73e2bb10633,
        0xe3eb096cd9a87c271567b0134f6de061c112a9e7,
        0xe3fd841fe4701bba147e478cfbc46889116b7d3d,
        0xe415952f5ee06f8a548f4f7d5be18fbf144b4e4d,
        0xe4199eae6a51fd4f26f998049f9ad945b2ebd4d9,
        0xe4266ed0ed99cb8e24cd3bae221a336e09f0ce75,
        0xe43a41f3dec91421b400ba0b6a6d19b78a96f4d4,
        0xe44eb816f7c6b5a3bec1f49f821e9eb9b19c38e1,
        0xe45c513dd473138d095221e0f923634f18795db0,
        0xe4704aee1c10b70c4f50fe2cef354b690c3722fd,
        0xe47babacfc9ce5f85126fab7c7e211da077d820e,
        0xe4b7d35f2f6835aa84581a9a6d8ba829413e9f27,
        0xe4b82be84391b9e7c56a1fc821f47569b364dd4a,
        0xe4bdfb842ad3eb3e49318fcb764419f473fb03c5,
        0xe5b9686c0cc4be8a47eb4ed265d4203ea8232f94,
        0xe5fae31638fc6755348958861e1b9e72dcbc8b70,
        0xe619f7dbcec4d8eb1a883ab03b5fa08d05ac0afd,
        0xe658571c45dcfc380c44ec17aac1e2560bee10ac,
        0xe668c3f45d126a72cf696ff46054918cf1337786,
        0xe846ca062ab869b66ae8dcd811973f628ba82eaf,
        0xe85dc543813b8c2cfeaac371517b925a166a9293,
        0xe8623ea315c66c1eb208beca0a8a4b4a994c21d5,
        0xe886eb92f5fd4977a1a21a943f4d474c0c88e5ff,
        0xe88e44c2c7dfc9bcb86e380d29375ccd6cd85406,
        0xe953ccdbd9cd59c24c621b2f5cc58696185852c0,
        0xe9ba91e5efddda4ee1ce99d4c7a8938924d47e7c,
        0xea0c048c728578b1510ebdf9b692e8936d6fbc90,
        0xea0d1af991fd8e738a67f2db52cbb73a1586feef,
        0xea1660c99b365218e9a6c86cee0e876c50d25610,
        0xea79e49a076a75a9bf6013505c2b92eed69e4fe1,
        0xeba46a9219297cfe7cdabf41172bad25a8785d96,
        0xec91b109817b20d4ebd364a181666327194763f0,
        0xeca5bb96aa39862ef9177914e9afa11f68874c57,
        0xed059cb7eb6251093fae10a4483519ab159e28d9,
        0xed1c167e1a340a57dcda4e8d6842b76942c149bf,
        0xed1d68cf6d5f5305633683b3706576206eb6784c,
        0xed667e0de292c040cf2183302c8dbde1c06447d7,
        0xee8693c11ace62839bb96beae86696c1e78aba3f,
        0xee944c7dd107617550ec11afcf652e14e7670a37,
        0xeef9a716869cf15f28e45de0b0ba0dc72b384436,
        0xef1d264ddcf1ebc0485d31daebe5c5698942f55f,
        0xef240d6f1f2373be393153f3125a3b514b204775,
        0xf037eeeba7729c39114b9711c75fbccca4a343c8,
        0xf0ee6229cb0c3ed8da93ca49191c7261566783af,
        0xf1ba8c5ca5ab011d06f31e64dad313d204acb9eb,
        0xf1f174f34defc276ff5a05d077e4ea2bb09246ff,
        0xf216adb3aec8899b8514066dcc903dcd1ddf7777,
        0xf21cb5fa9242de8270526f1c9717a9b91dd44f03,
        0xf230224626bbe12bdb0e8538cb4bbe1eec48689a,
        0xf26c68e6d26f725858e7cc353ee30e43adf0b732,
        0xf2b653f65bb2ebd06a04d6c6d8b306e709d9c646,
        0xf2ec2d8fe1351baff31643855c0f4d1e63bd1ce4,
        0xf2ef3e32fcf4bfe21266727281b73f95cd520411,
        0xf2f826c190d020a6d1ec422bf2269e63b8b315e0,
        0xf31280f6e33aa53ea23e1982b2071b688e3a9ca2,
        0xf4bc4239edca81ed0d305701cb18a5fd82cd06ca,
        0xf4be316983b70b5ff8dc8c0ddd62156ef2dca454,
        0xf55b46c10138782ade3275d81e44b8464100eaff,
        0xf57f64426efb4f39ccbcf8ec3280f37578f1c792,
        0xf5c8176e1eb0915359e46ded16e52c071bb435c0,
        0xf5e27cce3c82326616784638ef7201fdc242bf89,
        0xf5fc4c62840ed0e6fb95de9f5674a49dbd371675,
        0xf6066fafd24880879448867cfd683337146f4335,
        0xf680086ee52194ad55dc61117e8a84ab17e874c0,
        0xf69ff7901e199ae4fc354048da09c23c7699716c,
        0xf6a55e43ce6de7865f792ab15daf49558fe6efcc,
        0xf6e2efdf175e7a91c8847dade42f2d39a9ae57d4,
        0xf7047bd0d25ce04ae09d9f03ad37835f8b7315cb,
        0xf75d18f76859764abe4d13ca2ebaceff0b90b262,
        0xf7bb6e7adb3d206aadb3cef5a9d7eb0136a614de,
        0xf7d166bbbbc9b955907418c4d14ba9c84e5fbda0,
        0xf7d5113f9d04dcc1aeebc3a34aa7b523e32edb2b,
        0xf81b08cb4669049049b9c2a38c7d27d480655bb3,
        0xf849d2a1b7769262d9ecb558c06d139739a8dbbd,
        0xf888c589f13dc46e91407873dcda180d37329ff4,
        0xf88d8dfd7ac39870ed26ea5f4b121225987cb7fa,
        0xf8973f8ca6623d55ba6d9c3feb6a83ad2d96d9d5,
        0xf8b5494ebd68638edf2cf9a834a72af124964469,
        0xf8c84d6a51cf24c9ac79abce2823255ffa871145,
        0xf8d0275649dfbee659315b70dd8f7aa275c91012,
        0xf962a828361497327813e004c14fb16a7007052d,
        0xf9a23b059858cdd0e3ed0dde89864bb82b88aa19,
        0xf9caf8dd6c8ddf8e03f6304a926a0c263374e6cc,
        0xf9deac8aea00080e922c58a71c3f0bc981cdfefb,
        0xf9f71fc4dde80719d31e178b359ab7862e8eb5df,
        0xfa5ebcdfe10c7b1e00993ed36d06c98c7a76c4eb,
        0xfa68974d007d755697cc4d4e1e4057034ea666df,
        0xfa827c231062fa549143df3c1b3584a016642630,
        0xfacad9d934f17930d28b93f3c84a13bfac73347c,
        0xfae2bc6043011d1cc47989d4e746af8b4e3067a5,
        0xfb13877fd7570a9cb397b0f0d78f9bc39141fcdd,
        0xfb5dc814304f378500f25113bfec9857162f2006,
        0xfb7e8a3bbb8eb242ce46eac2a9e8e77f2d423667,
        0xfbb9eab19c9cf149f98a2d3f20bab8da78cebfc0,
        0xfbcc21fedd4c4e9097ef1baa65b7ad386b59512d,
        0xfbd4f1d0b2af661bd43ef6577966daa6587f0b7c,
        0xfbeb099a1437aed9d0725f2d306baa0dc6aca327,
        0xfc1b4e3d8291746ccdeb813805c8912bbe0a7316,
        0xfc323c1727853872a85098ea89a6882853b708dd,
        0xfc6600b186d5b8b2fe59667efc0a479a7ac3f1b4,
        0xfc67343ac17b158deb69de67ba8a2ed7c47f0c74,
        0xfc6f3a2badb53973f69449da690cfef84dc4a359,
        0xfc9d6dd08bee324a5a8b557d2854b9c36c2aec5d,
        0xfca060d350303600a6dbd310117c8bc4b85b1130,
        0xfcf0461dd3e6aa8eb3fe45d87f20d44a7115ea97,
        0xfd6fca00efed4bf82dd0dc1bf69efa9edf7f6d82,
        0xfd9a739f11e7ba41e9b3a347c9ede331b9b07bc0,
        0xfea56d701383ec7c0b5240efd60d4fc2ceee6ca9,
        0xfedea1af4a0ff4013aab4782cd316de587621af2,
        0xfeff0a00eb190aca2790e1c5706bf91947cb6bea,
        0xff03690ad397cb49b64963d193b275b394793c9a,
        0xff09741c7a6c9ff3aa8a8d54aa50812afef9c65e,
        0xff8645ccdd09b747a973a5bb6418ef535852a9ee,
        0xffbfc21fa9f3ee0b35b45f272ff83b315d5b5680,
        0xffe871d5e03c318fe81e8f01b6e9c85047f8e87a
           ) AS is_direct
    FROM dep d JOIN b ON d.block_hash=b.bh
    JOIN ethereum.transactions t ON t.block_hash=d.block_hash AND t.hash=d.tx_hash
    WHERE d.wei>0 AND t.block_date BETWEEN DATE '2026-11-06' AND DATE '2026-12-04'
      AND t.block_time>=TIMESTAMP '2026-11-06 22:38:49' AND t.block_time<TIMESTAMP '2026-12-04 22:38:49'
      AND (t."to" IS NULL OR t."to" NOT IN (
        0x0000000000d3c71f9d0a31e2f2139da1ca37b599,
        0x00000f91109c4d0007e90000d9facad5298a0cac,
        0x00acd5005200e7009beb000000e35e1e002b5565,
        0x05208eb95846a6c32f4e9e89a137ee5317f3e52c,
        0x09b4df50c3e2aa81c8e73fd5814d7ae3bbd635ff,
        0x0ab2e0b0aef4bb6291abbd0e24760cba12b8aec3,
        0x0b381f169319464115843861194e60f04418b56e,
        0x0c7e456d79daf167bf6019929fe42f9f7f9850da,
        0x0c9a3dd6b8f28529d72d7f9ce918d493519ee383,
        0x0cab9af0ecfc663e55bb850089ebf6af1bbf46de,
        0x1a0bdb81e2b869709a785125955344239f75ddc4,
        0x22330d953ae5b6e67cb0251cb55fdaa0f6b00005,
        0x255f5640c45edd611db6145a7638ad15e845be6b,
        0x2a3a270877f8ce747fd220659b2d8f8997d1f788,
        0x2ae6a0609bd5eee96806e80cd13daec3ade7aa3c,
        0x2b3bb92246b3a516286523f5d740179928fc45e3,
        0x2f58c31578c6d8cd481d2e49a8e511d42ee54992,
        0x36331e299247e5d0d3261e1d9852f6e0cffee95c,
        0x36d2572e326432d80b79ce3f1d404c7154d2237c,
        0x3a3afa84e98dc97fdc1e4894475a66bd7f3cea79,
        0x3bf88fcc6ef008df2b2d2bafee3a529652bf5e68,
        0x41e8e31ee3f52c3b9f5a971c0c7be27950b9732e,
        0x42180d6de102232fa65f8b62d16d7e5c2154d759,
        0x43d7e877dfa4bc9c65964dd32e30529af1502a9a,
        0x4425362d49f5649f48a1ab5d998b26618420b338,
        0x4767de2b71b8a8935384237ebf9506cca950aa40,
        0x4a00d2e63732932d00f3005c006141fe85000000,
        0x5200817264406833f00d19f5c99f4b88c795cd8d,
        0x523bc938404c4c3aceb6911be1725fdf33cdc8e0,
        0x5289fe26e15200d168d079879c13b1630d68e3fd,
        0x54579aec48060bfb66646fa5182b0c69bc83f38d,
        0x559cedf006cd7753bdc6fcc674611c458c92ce4a,
        0x5ec72d014d76bed6da4900b0f5b94703c8952811,
        0x6338afee3ff32599bff2ce3d8b7604bd6d6a41a7,
        0x69127398f02d2abdefcffa4580cd9584a637493c,
        0x6b007e69ef0375be6347f7d1a2607e0fa271643e,
        0x6d14fddf20c92f76ebfc62b41c1fc129cebb030c,
        0x75984cc09f1afcdd8afcc83911b6b132d7a66976,
        0x789e3f3cad898948759402b347d1d1e007f93f79,
        0x7cc79ab7b0b7f45ecf8b52a22a8b50e53d5b3311,
        0x812a3bef79ac1c31f589db9fd19feee436b8eaf3,
        0x81463b0f960f247f704377661ec81c1fd65b5128,
        0x871b243dd3a0f1e1c48921c0c619d9e01594919f,
        0x910b47bec380a9b85121afd374863a45eb889194,
        0x911b4d96779511ff47e2c1c2aa1c77085683e2e6,
        0x9295dceaffe31db39db3ea0d51ab939bbb94928f,
        0x93c5b86d3fa24176c5b8a9570bc13b4160642af5,
        0x95e85198e8f28cba099f201adc34237cb329c9e3,
        0x97306d632c7f78fd9b09995492f8c6b7b7ea3671,
        0x98a21b062201625bfece632f86eb524e08fc22ef,
        0x9a86788d69f0096557a70bc14be9cfcfd475b376,
        0x9de5fdfad142236177af28c18f03c13b4d88827f,
        0x9fe22930913648a066d83b6d5c3b0057069fabeb,
        0xa0000470c3e42e9ecc0ddf083cdce04c6c344457,
        0xa1d7b03f40c33593abb4e7312b77f7ccc9986200,
        0xa313d5536bd06237ab0493b80f836aff5510dcc6,
        0xa7d9aa8a4fcdb39427d567ed4692276b4bf08649,
        0xa8fcef0f8959befccd10060df57e51fad3fb44cc,
        0xaa700e1ea7dadb5d426fab0b70f88013c2cd13bc,
        0xae6366f96f90ccec1cd604266955869308d0f17c,
        0xb3bf69e6abc6fe12dbd6e5013c933a6baf828aa1,
        0xb75916e964a77faedeec582de84c09b554781080,
        0xb82aac6aecc9a8edf12345a3b1ec874575da97d4,
        0xbc034f2327b1d2fc51fe9e197dbc35c17f592672,
        0xbd32122bad41a09f2405bb374a83877d8245079c,
        0xbee7497e934d5f956fac391990085eecb4ac352d,
        0xcb19b762b37e09803e32d4c7b95b4f8cefc70ce0,
        0xd12810b19b596347a3afac206d3ca65d08594b3f,
        0xd1c6aca7ea7ed44e1873dafa054c28ceb690c7eb,
        0xd5032f5ea88cf8b74266ce9419abc841cc4c9660,
        0xd5fd6d3eeb669dcdd3d8bf78c2745fc920de39ba,
        0xdaac883cb7b45ef3a44899a5f335575211ef5fa4,
        0xe2536231fc1512babc8c856ad7499830a936bdd9,
        0xe31c6ab57f79de7b94277fcd577786ea3c2fdb00,
        0xe51c5ac675a17948f3caa6b90507725c6adb9721,
        0xe54598cd08eaf3f5fbbf3378aa3d011d448fccd2,
        0xe7b0855437d36a29d8ff806d29be78338a35645b,
        0xf000042d2b48921c234f15d167e7874f594f303e,
        0xf187dc07da836cf81d303e0f59c1609ec5f82b46,
        0xf2926bb3c5bccd7364920ffadad1dcfa6347ba4c,
        0xf87c2f3c4126f64df992c91c7fb508bf19f23dc2,
        0xf9e1e13eab80074cdb4d6dde0f1c6b7826e7e00a,
        0xfa653acca123c3d4af1f5f24daf8cf57de963beb,
        0xfe6e8f41f37e5ae914e830637260d4f222cb91b4
    ))
)
SELECT fr,CASE WHEN entry IS NULL THEN 'create' WHEN is_direct THEN 'direct' ELSE 'contract' END AS unit_type,
       CASE WHEN entry IS NULL THEN created WHEN is_direct THEN sender ELSE entry END AS unit,
       count(*) AS deposit_tx,count(DISTINCT n) AS blocks,CAST(sum(wei) AS varchar) AS dep_wei,
       CAST(sum(wei+priority) AS varchar) AS dep_plus_tip_wei
FROM relevant GROUP BY 1,2,3 ORDER BY 1,2,3
```

</details>

<details>
<summary>H1.sql</summary>

```sql
-- H1. Execution destination's transaction history, starting at the deployment in D.
WITH t AS (
    SELECT block_number,block_time,block_date,hash,"from" AS sender,success,
           IF(block_time<TIMESTAMP '2026-12-04 22:38:49','prior','focus') AS period
    FROM ethereum.transactions
    WHERE block_date BETWEEN DATE '2026-11-23' AND DATE '2026-12-04'
      AND block_number>=26479584 AND block_time<TIMESTAMP '2026-12-04 22:58:49'
      AND "to"=0x22330d953ae5b6e67cb0251cb55fdaa0f6b00005
)
SELECT period,block_date,min(block_number) AS first_block,max(block_number) AS last_block,
       min(block_time) AS first_time,max(block_time) AS last_time,
       count(*) AS transactions,count_if(success) AS successful,count(DISTINCT sender) AS senders,
       count(DISTINCT block_number) AS blocks
FROM t GROUP BY 1,2 ORDER BY block_date,first_block
```

</details>

<details>
<summary>H2.sql</summary>

```sql
-- H2. ETH legs at each named address. Do not add legs across addresses.
-- Prior event day, 28-day pre-focus baseline, then event focus. These are NOT annual totals.
WITH targets(account) AS (VALUES
    (0x149b41b1e4c00b5f9aa34b14fd9f84cfd2f014e5),
    (0x62a29205f7ff00f4233d9779c210150787638e7f)
), blocks AS (
    SELECT hash AS bh,number AS n,"date" AS dt,miner AS fr,
           CASE WHEN "date"=DATE '2025-10-10' THEN 'prior_day'
                WHEN time<TIMESTAMP '2026-12-04 22:38:49' THEN 'baseline' ELSE 'focus' END AS period
    FROM ethereum.blocks
    WHERE "date"=DATE '2025-10-10' OR ("date" BETWEEN DATE '2026-11-06' AND DATE '2026-12-04'
      AND time>=TIMESTAMP '2026-11-06 22:38:49' AND time<TIMESTAMP '2026-12-04 22:58:49')
), frames AS (
    SELECT block_hash,tx_hash,trace_address,type,call_type,value,success,error,
           IF(type='suicide',coalesce(address,"from"),"from") AS src,
           CASE WHEN type='suicide' THEN coalesce(refund_address,"to")
                WHEN type='create' THEN address ELSE "to" END AS dst
    FROM ethereum.traces
    WHERE (block_date=DATE '2025-10-10' OR (block_date BETWEEN DATE '2026-11-06' AND DATE '2026-12-04'
      AND block_time>=TIMESTAMP '2026-11-06 22:38:49' AND block_time<TIMESTAMP '2026-12-04 22:58:49'))
      AND tx_success AND tx_hash IS NOT NULL
), candidates AS (
    SELECT *,array_agg(IF(success AND error IS NULL,NULL,trace_address))
                  OVER (PARTITION BY block_hash,tx_hash) AS failures
    FROM frames
    WHERE NOT coalesce(success,false) OR error IS NOT NULL OR
          (value>0 AND ((type='call' AND call_type='call') OR type IN ('create','suicide'))
           AND (src IN (0x149b41b1e4c00b5f9aa34b14fd9f84cfd2f014e5,0x62a29205f7ff00f4233d9779c210150787638e7f) OR dst IN (0x149b41b1e4c00b5f9aa34b14fd9f84cfd2f014e5,0x62a29205f7ff00f4233d9779c210150787638e7f)))
), legs AS (
    SELECT block_hash,tx_hash,src,dst,CAST(value AS decimal(38,0)) AS wei
    FROM candidates
    WHERE success AND error IS NULL AND src<>dst
      AND NOT any_match(failures,p -> p IS NOT NULL AND slice(trace_address,1,cardinality(p))=p)
)
SELECT b.period,b.dt,t.account,min(b.n) AS first_block,max(b.n) AS last_block,
       count(DISTINCT b.n) AS blocks,
       count_if(l.dst=t.account) AS incoming_legs,count_if(l.src=t.account) AS outgoing_legs,
       CAST(sum(IF(l.dst=t.account,l.wei,0)) AS varchar) AS incoming_wei,
       CAST(sum(IF(l.src=t.account,l.wei,0)) AS varchar) AS outgoing_wei,
       CAST(sum(IF(l.dst=t.account AND l.src=b.fr,l.wei,0)) AS varchar) AS direct_fr_wei,
       CAST(sum(IF(l.src=t.account AND l.dst IN (0x149b41b1e4c00b5f9aa34b14fd9f84cfd2f014e5,0x62a29205f7ff00f4233d9779c210150787638e7f),l.wei,0)) AS varchar) AS between_targets_wei
FROM blocks b CROSS JOIN targets t LEFT JOIN legs l ON b.bh=l.block_hash
GROUP BY 1,2,3 ORDER BY first_block,t.account
```

</details>
