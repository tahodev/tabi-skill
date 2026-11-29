---
name: korea-emergency
description: 韓国旅行中の緊急連絡先の静的データ。警察112・救急119・観光案内1330(日本語可)・在韓日本国大使館など。「韓国で警察は何番?」「日本語で相談できる窓口は?」に対応。API不要・オフラインでも使える。
license: MIT
metadata:
  category: safety
  locale: ja-JP
---

# korea-emergency

韓国旅行中に必要になる連絡先の静的データ集。API不要。ネットが不安定な状況でもエージェントが即答できるようにするためのスキル。公式情報を2026-11-29に再確認した。電話番号は毎月、住所と受付時間は四半期ごとに公式ページで見直す。

## 緊急電話番号(韓国国内から)

| 用途 | 番号 | メモ |
| --- | --- | --- |
| 警察(경찰) | 112 | 通訳サポートあり |
| 救急・消防(소방) | 119 | 通訳サポートあり |
| 観光案内・苦情(관광안내) | 1330 | **日本語対応あり・07:00〜24:00(KST)**。道案内、観光通訳、旅行トラブルの相談窓口 |
| 出入国(출입국) | 1345 | ビザ・滞在関連。平日09:00〜22:00、日本語は18:00まで |
| 疾病・感染症相談(질병관리청) | 1339 | KDCA、24時間・年中無休。救急車の要請は119 |


- 海外からの番号は窓口ごとに異なる。観光案内は+82-2-1330、出入国相談は+82-2-1345。112/119にこの形式を機械的に当てはめない。
- 1330は韓国観光公社の公式窓口(07:00〜24:00 KST): https://japanese.visitkorea.or.kr/svc/contents/contentsView.do?vcontsId=140632
- 112/119と通訳の案内: https://english.visitkorea.or.kr/svc/contents/contentsView.do?vcontsId=248145
- 1345の受付時間・言語: https://www.immigration.go.kr/immigration/1530/subview.do
- 1339は現在も疾病・感染症相談の窓口として運用されている。外国語相談は1330/1345との3者通話で対応(各窓口の対応時間内): https://kdca.go.kr/kdca/2777/subview.do
- 2013年の保健福祉部資料は旧「救急医療相談」の119への移管を説明したもの。現在の1339まで廃止されたという意味ではない: https://www.mohw.go.kr/board.es?act=view&bid=0027&cg_code=&list_no=287774&mid=a10503010100&tag=

## 在韓日本国大使館(주한 일본대사관)

- 所在地: ソウル特別市 鍾路区 栗谷路6(서울특별시 종로구 율곡로 6)、ツインツリータワーA棟
- 領事・旅券紛失: +82-2-739-7400(時間外も緊急連絡に接続)
- 夜間・休館日の緊急オペレーター接続の公式案内: https://www.kr.emb-japan.go.jp/itpr_ja/ryoji_260127_01.html
- 旅券紛失・事件事故・邦人援護の窓口。釜山・済州には総領事館/総領事館分室がある。最新の住所・電話番号・開館時間は外務省・大使館の公式案内で必ず確認する。

## 旅行者に伝えるべき前提

- 112/119では「Interpreter please」と伝えて通訳を依頼する。119の日本語通訳については大使館の案内も参照: https://www.kr.emb-japan.go.jp/itpr_ja/hospital.html
- 夜間・週末は病院の日本語担当者が不在の場合がある。緊急時は日本語窓口を探して通報を遅らせず119へ連絡する。
- クレジットカード紛失はカード会社の海外デスクに即連絡(カード裏面の番号)。このスキルは個社の番号を持たない。

## データの鮮度について

出典: 韓国観光公社、疾病管理庁、法務部、韓国保健福祉部、在韓日本国大使館領事部(https://www.kr.emb-japan.go.jp/itpr_ja/consulate.html)。検証日: 2026-11-29。電話番号は毎月、住所・受付時間は四半期ごとに再確認する。

電話番号や住所は変わることがある。**人命に関わる場面では、このデータをそのまま鵜呑みにせず、1330や大使館の公式案内で再確認する**よう必ず添える。

## English summary

Static emergency contacts for Korea: police 112, fire/ambulance 119, tourist help 1330 (Japanese, 07:00-24:00 KST), immigration 1345 (weekdays 09:00-22:00, Japanese until 18:00), and KDCA 1339 (disease/infection advice, 24/7). The 2013 transfer of emergency medical advice to 119 does not mean the current 1339 service is abolished. For an ambulance, call 119. Embassy consular line: +82-2-739-7400, with after-hours emergency routing. Overseas dialing varies by service; do not add +82-2 to 112/119. Official sources rechecked 2026-11-29; no calls were placed.
