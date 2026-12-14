# 모델 입력 원자료

PDF는 파일 순번, HWP·HWPX는 빈 문자열을 제외한 추출 행 순번이다. 공고 제목과 시점을 확인하고, 예전 사업 조건을 2026년 확정 조건으로 적용하지 않는다.

| 기호 | 공개자료 | 발췌 |
|---|---|---|
| G | [기획재정부 2026년 예산안 발표자료, 2025.8](https://www.mofe.go.kr/com/cmm/fms/FileDown.do?atchFileId=ATCH_000000000029850&fileSn=11) | Q4 17, 21 / Q5 31, 32, 56 / Q6 26, 27 |
| I | [산업통상자원부 2025년 산업 글로벌 진출역량 강화 모집공고 제2024-842호](https://www.bizinfo.go.kr/sii/siia/selectSIIA200Detail.do?pblancId=PBLN_000000000103298) | Q4 1, 2, 3, 4, 7, 8, 9 |
| M | [중소벤처기업부 2025년 수출바우처 1차 모집공고 제2024-629호](https://www.bizinfo.go.kr/sii/siia/selectSIIA200Detail.do?pblancId=PBLN_000000000103711) | Q4 1, 2, 3, 4, 5, 6, 10, 12 |
| T | [산업통상자원부 2025년 관세 대응 수출바우처 추경 공고 제2025-577호, 2025.8.18](https://www.bizinfo.go.kr/sii/siia/selectSIIA200Detail.do?pblancId=PBLN_000000000113808) | Q4 1~142, 320~388 |
| H | [중소벤처기업부 소상공인 경영부담 완화 3대 사업, 2025.6.24](https://www.mss.go.kr/site/smba/ex/bbs/View.do?cbIdx=86&bcIdx=1059740) | Q5 1~133, 180~214 |
| K | [중소벤처기업부 소상공인 부담경감 크레딧 지원사업 안내, 2025년](https://www.mss.go.kr/common/board/Download.do?bcIdx=1059355&cbIdx=255&streFileNm=8a09a73e-6d2e-4581-a5cd-376608a98891.pdf) | Q5 1, 2 |
| U | [중소벤처기업부 부담경감 크레딧 사용처 확대, 2025.8.6](https://www.mss.go.kr/site/smba/ex/bbs/View.do?cbIdx=86&bcIdx=1060766) | Q5 1~79 |
| F | [금융위원회 청년도약계좌 도입 1년, 2024.7.23](https://www.fsc.go.kr/no010101/82720) | Q6 1, 2, 3, 4 |
| L | [금융위원회 청년도약계좌 개설 150만 명 돌파, 2024.10.31](https://www.fsc.go.kr/no010101/83298) | Q6 1, 2 |
| Y | [금융위원회 2025년 청년도약계좌 기여금 확대, 2024.12.26](https://www.fsc.go.kr/no010101/83729) | Q6 1, 2, 3 |

G·I·M·K·F·L·Y는 PyMuPDF로 텍스트를 읽었다. T는 pyhwp의 XML 행, H·U는 HWPX의 본문 XML 텍스트 요소를 추출했다. L2와 Y3의 담당자 정보 일부, 이메일과 일부 전화번호는 제외했다. 텍스트 추출 과정에서 표나 도해의 배치, 글자 간격이 달라질 수 있다. 원본과 발췌문이 충돌할 경우 해당 위치와 문제를 메모한다.
