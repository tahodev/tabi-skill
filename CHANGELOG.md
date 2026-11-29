# Changelog

このファイルは [Keep a Changelog](https://keepachangelog.com/ja/1.1.0/) の形式にしたがう。バージョン付けは [SemVer](https://semver.org/lang/ja/) ベース。

## 更新ルール(メンテナ向け)

- **スキルを追加・削除したとき**: 対象バージョンの `Added` / `Removed` にスキル名と概要を1行で記録する。
- **スキルが使うエンドポイント・データソースを変えたとき**: `Changed` に新旧のURLや式を記録する。外部データの仕様変更への追従もここ。
- CHANGELOG を更新したら、リリース時に git tag と GitHub Release を同じバージョンで切る(現状は手動)。

## [Unreleased]

### Fixed
- `arex-timetable`: 取得失敗した旧arex.or.krページから、現行の公式旅客サイト airportrailroad.com/train/express/info へ変更。平日・休日の表を2026-11-29に再確認し、ブラウザ利用のフォールバックを明記。
- HTMLのCSSクラス名・画像URL・スクリプト内のエラー文字列をAPIエラーと誤認しないよう、HTMLでは本文テキストを検査。JSON/XMLと実際のエラー本文の検出は維持。
- URL抽出が改行・タブを含めて次の箇条書きを取り込む不具合を修正し、回帰テストを追加。
- `korea-emergency`: 現行のKDCA 1339疾病・感染症相談を追記し、119救急との区別を修正。1345の日本語受付時間、海外発信の注意点と公式出典を追加。2026-11-29に再照合し、検証期限切れ(issue #11)に対応。
- URLヘルスチェックで `${TRAVEL_DATE}` などの変数を正しく置換し、URL末尾の `{KEY}` の閉じ括弧を保持する。オフライン回帰テストをCIに追加。

### Added
- `SECURITY.md`: 脆弱性の非公開報告窓口、APIキーの扱い、対象範囲を明記(kurashi-skill / baodao-skill と同水準)
- `docs/roadmap.md`: 収録方針・メンテナンス優先順位・対象外(SRT、スクレイピング、状態変更操作)の一覧。README からリンク
- `.github/PULL_REQUEST_TEMPLATE.md` と `.github/CODEOWNERS`: 姉妹リポジトリと同構成に


## [0.4.0] - 2026-11-04

### Added
- `japan-customs-allowance` - 日本帰国時の税関免税範囲(酒類・たばこ: 紙巻200本/加熱式 個装等10個/葉巻50本/その他250g・その他20万円枠)を収録した静的スキル(税関「海外旅行者の免税範囲」を2026-10-28に照合)
- `korea-emergency-room` - 国立中央医療院(E-Gen)APIで救急医療機関・救急室リアルタイム空き病床・重症疾患の収容可能情報を照会(4オペレーション。2026-10-28に認証応答で実在確認、実キー未実行)。受け入れ保証ではなく参考情報であることを明記
- `korea-tax-refund` - 事後免税(タックスリファンド)の条件・即時還付・空港/市内カウンターの手順を収録した静的スキル(韓国観光公社「免税制度と税金還付」最終更新2025-10-21を2026-10-28に照合)
- 検証ポリシー `docs/verification.md` と検証レジストリ `docs/verification.json`: 当初38スキル(本リリース時点で全41スキル)に `live-data-verified` / `endpoint-confirmed` / `experimental` の等級と検証日を付与
- `scripts/check-verification.py`: 等級・検証日の形式、鮮度期限(live-data-verified 90日、endpoint-confirmed 180日、個別 `review_days`)、READMEマトリクスとの一致をCIで検査
- スターターガイド `docs/starter.md`: 初めての韓国 / ソウル週末 / 地方都市 / 緊急・安全の4パック、5分クイックスタート、APIキー発行ページ一覧。READMEに日英の導入セクションを追加
- `scripts/check-fixtures.py`: `examples/` のレスポンス例をパース・成功ステータス・レコード件数・SKILL.mdでの captured/illustrative 表記の一致でスモークテスト

### Changed
- `seoul-subway`: 駅名検索(SearchInfoBySubwayNameService)・駅時刻表/終電照会(SearchSTNTimeTableByIDService・ByFRCodeService・SearchLastTrainTimeByIDService)の節を追加し、実データフィクスチャ3件を追加(2026-10-28 サンプルキーで実測)
- `scripts/check-fixtures.py`: ソウルオープンデータ広場APIの成功ステータス `RESULT.CODE=INFO-000`(検索・時刻表系サービスの応答形)を成功として判定するよう修正。従来は `errorMessage.code` 形のみ成功扱いだった
- `incheon-airport`: 空港バス情報(getBusInfo、2026-10-28 に認証応答で実在確認)と出国場混雑度(odp.airport.kr、公式詳細ページで確認したが検証環境から接続不可で認証応答は未確認)の節を追加
- `korea-emergency` を再検証(2026-10-28): 1330の受付時間(07:00〜24:00 KST)、在韓日本国大使館の住所・領事部電話番号を公式ページと再照合。health-check の鮮度切れ(issue #8)を解消
- `korea-etiquette` に公式出典(韓国観光公社「電圧・通信・郵便」「交通カード:Tmoney&cashbee」)を追記し、`experimental` から `live-data-verified` へ昇格(2026-10-28照合)。ソウルのバスの現金不可の記述を「路線が多い」に修正
- `scripts/check-verification.py`: 鮮度判定の「今日」をAsia/Seoul基準に変更。UTCのGitHubランナーではKST午前中の検証日が「未来日」と誤判定され、push時のhealth-checkが失敗していた
- READMEの検証マトリクスを3等級の表記に統一。0.4.0時点の内訳は `live-data-verified` 11 / `endpoint-confirmed` 30 / `experimental` 0(`korea-emergency` は公式出典照合済みとして30日で再確認、`korea-etiquette` は公式出典を追記して `live-data-verified` に昇格)
- health-check ワークフローに検証等級チェックとfixtureスモークテストを追加。鮮度切れは push/PR では WARN、定期・手動実行では FAIL(issue自動作成)
- CONTRIBUTING / AGENTS に検証等級の運用ルールを追加

## [0.3.0] - 2026-09-23

### Added - live-data-verified
- `seoul-wifi` - ソウル市公共Wi-Fi位置データを住所・座標で検索(2026-09-19 実データ応答確認)
- `arex-timetable` - 空港鉄道AREXの公式時刻表データを照会(2026-09-19 実データ応答確認)

### Added - endpoint-confirmed
- `kto-stay-detail`, `kto-festival`, `korea-pharmacy`, `korea-hospital` - 公式APIのオペレーション実在・認証エラー応答を確認(2026-09-19、実キー未実行)
- `kto-nearby` - TourAPI JpnService2 `locationBasedList2` で現在地周辺の観光スポットを座標・半径指定で検索(無料APIキー。2026-09-21 オペレーション実在確認)
- `kto-food` - TourAPI JpnService2 で飲食店(コンテンツ種別39)を地域・キーワード検索。`areaBasedList2` / `searchKeyword2` を使用(無料APIキー。2026-09-21 オペレーション実在確認)
- `kto-course` - TourAPI JpnService2 で旅行コース(コンテンツ種別25)を地域検索(無料APIキー。2026-09-21 オペレーション実在確認)
- `korea-trail` - 韓国観光公社 Durunubi API で歩行コースの距離・所要時間・難易度を照会(無料APIキー。2026-09-21 オペレーション実在確認)
- `korea-camping` - 韓国観光公社 GoCamping API で全国のキャンプ場を照会(無料APIキー。2026-09-21 オペレーション実在確認)
- `kr-city-bus` - TAGOバス情報APIで地方都市の市内バス到着予測を照会(無料APIキー。2026-09-21 オペレーション実在確認)
- `korea-disaster-alert` - 行政安全部の災難文字APIで緊急メッセージと対象地域を照会(無料APIキー。2026-09-21 キーエラー応答で実在確認)
- `korea-beach` - 海洋水産部の海水浴場情報APIで全国の海水浴場を照会(無料APIキー。2026-09-21 オペレーション実在確認)
- `korea-uv-index` - 気象庁の生活気象指数APIで地域別紫外線指数を照会(無料APIキー。2026-09-21 オペレーション実在確認)
- `korea-public-toilet`, `korea-parking`, `korea-museum`, `korea-tourist-site`, `korea-cultural-festival` - 全国標準データAPIのオペレーション実在を確認(2026-09-21、実キー未実行)

### Changed
- `check-urls.py`: WARN/オープンAPIゲートウェイのホスト一覧に `www.safetydata.go.kr` / `safetydata.go.kr` / `api.data.go.kr` を追加
- 緊急連絡先を現行公式情報へ更新(1339廃止、1330受付時間、大使館領事番号)
- READMEをスキル別検証マトリクスへ変更し、検証レベルの過大表現を修正
- seoul-subway / incheon-airport の検証状態、seoul-eventsの変動件数、用語、運用例の日付を修正
- seoul-subway に realtimePosition / realtimeStationArrival の再現可能な実データ確認例を追加し、README検証マトリクスを実データ確認済みへ更新(2026-09-22再実測)
- 静的データに出典・検証日・再確認周期を追加

## [0.2.0] - 2026-09-14

### Added
- `korea-holidays` - 韓国天文研究院(KASI)特日情報APIで祝日・国慶日・記念日を照会(無料APIキー。2026-09-14 エンドポイント実在確認)
- `korea-air-quality` - エアコリア(AirKorea)APIで都市別PM2.5/PM10/統合大気環境指数を照会(無料APIキー。2026-09-14 エンドポイント実在確認)
- `seoul-bike` - タルンイ(따릉이)リアルタイム貸出台数をソウルオープンデータ広場APIで照会(無料APIキー。2026-09-14 サンプルキーで実データ取得を実測)
- `seoul-events` - ソウル市の文化イベントを月・ジャンル・タイトルで検索(無料APIキー。2026-09-14 サンプルキーで実データ取得・各フィルタを実測)
- `korea-weather-warning` - 気象庁(KMA)気象特報APIで発表中の注意報・警報と通報文を照会(無料APIキー。2026-09-10 エンドポイント実在確認)
- `seoul-crowd` - ソウル市リアルタイム都市データAPIで主要スポットの混雑度を照会(無料APIキー。2026-09-14 サンプルキーで実データ取得を実測。サンプルキーは地点固定の挙動も確認)
- `korea-weather-midterm` - 気象庁(KMA)中期予報APIで3〜10日先の見通しを照会(無料APIキー。2026-09-14 エンドポイント実在確認)
- `kr-intercity-bus` - TAGO市外バス(시외버스)APIでターミナル間の時刻・運賃を照会(無料APIキー。2026-09-14 オペレーション実在確認)
- `kr-metro` - TAGO地下鉄情報APIで釜山・大邱・大田・光州の駅検索と時刻表を照会(無料APIキー。2026-09-14 オペレーション実在確認)
- 全API系スキルに `examples/` のレスポンス例を追加。krw-jpy-rate のECOS例は実測取得、他は「記述例」と明記した構造再現
- `seoul-subway`: 主要観光駅44件の日本語→韓国語対応CSV(`data/stations-ja-ko.csv`)を同梱
- `korea-weather`: 格子座標表を12都市に拡張(仁川・水原・大田・大邱・慶州・全州・光州・江陵・西帰浦を追加)

### Changed
- `check-urls.sh`: オープンAPIゲートウェイのホスト一覧に `openapi.seoul.go.kr` を追加(seoul-bike / seoul-events のベースURLがキーなし・パラメータなしで 4xx を返しても「実在」と判定するため)
- `check-urls.sh`: geo-restricted WARN 対象に `*data.go.kr*` / `*ecos.bok.or.kr*` / `*openapi.seoul.go.kr*` を追加。2026-09-12 以降 GitHub Actions ランナーからこれらの韓国政府系ホストへの接続が 000 となり health-check が連続失敗していた(issue #2)のに対応
- README: 市外バス未収録の注記を更新(kr-intercity-bus 収録)し、SRT(公開APIなし)を対象外として明記

### Fixed
- `check-urls.sh`: apis.data.go.kr などオープンAPIゲートウェイの 400/401/403 を「エンドポイント実在」として扱うように。ベースURL無パラメータ呼び出しでの誤検知(issue #1)を解消
- `lint-skills.sh`: CONTRIBUTING.md が必須とする metadata(category, locale) のチェックを追加
- `kr-train` 他: 「verified live」表記を「エンドポイント実在の確認」に修正(実キーでの応答検証は未実施と明記)
- `seoul-subway`: curl例の生の韓国語駅名をパーセントエンコード化し、エンコード方法を追記

## [0.1.0] - 2026-09-09

初回リリース。日本から韓国への旅行者を助ける照会系スキル9件を収録。全エンドポイントは公開当日に実測検証済み(キー必要なAPIは認証エラーでの実在確認、ECOS・ソウル地下鉄は実データ取得)。

### Added
- `krw-jpy-rate` - ウォン・円の為替レートを韓国輸出入銀行API / 韓国銀行ECOSから取得(無料APIキー)
- `seoul-subway` - ソウル地下鉄のリアルタイム到着情報をソウルオープンデータ広場APIで取得。日本語駅名データつき(無料APIキー)
- `kr-train` - KTXなど列車の時刻・運賃を国土交通部TAGO列車APIで取得(無料APIキー)
- `kr-bus` - 高速バスの時刻・運賃をTAGO高速バスAPIで取得(無料APIキー)
- `korea-weather` - 気象庁(KMA)公共データ短期予報APIで韓国各地の天気を取得(無料APIキー)
- `kto-tour` - 韓国観光公社 TourAPI 4.0 の日本語サービス(JpnService2)で観光地・祭り・宿を検索(無料APIキー)
- `incheon-airport` - 仁川空港の旅客便到着・出発情報を仁川国際空港公社APIで取得。空港鉄道データつき(無料APIキー)
- `korea-emergency` - 緊急連絡先・在韓日本国大使館・観光案内1330などの静的データ(API不要)
- `korea-etiquette` - コンセント・チップ・交通マナーなどのチートシート(API不要)

[Unreleased]: https://github.com/tahodev/tabi-skill/compare/v0.4.0...HEAD
[0.4.0]: https://github.com/tahodev/tabi-skill/compare/v0.3.0...v0.4.0
[0.3.0]: https://github.com/tahodev/tabi-skill/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/tahodev/tabi-skill/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/tahodev/tabi-skill/releases/tag/v0.1.0
