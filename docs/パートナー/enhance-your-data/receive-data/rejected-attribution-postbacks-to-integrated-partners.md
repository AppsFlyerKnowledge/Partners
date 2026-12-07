---
title: 拒否されたアトリビューションのポストバック ｜ 連携パートナー向け
metadata:
  keywords:
    - fraud
    - Ad Networks
    - Partners
    - Mobile Attribution
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-ravid-naori
    - Mobile Attribution
    - Ad Networks
  created_at: '2017-09-19T07:03:47Z'
  edited_at: '2026-11-12T12:04:29Z'
  id: 115004744123
  locale: ja
  section: Receive data
  section_id: 6551235995281
  url: https://support.appsflyer.com/hc/ja/articles/115004744123
---
> **概要：** 連携パートナーは、不正または検証ルールへの違反を理由に拒否されたインストールやアプリ内イベントのポストバックを受信できます。

<div id="rejected-attribution-postbacks-relating-to-fraud-and-validation-rules" />

## 不正・検証ルールによるアトリビューションの拒否とポストバック

**用語**：

* **不正イベント：** Protect360によってブロックされたインストールおよびアプリ内イベント。
* **ルール違反のイベント**：検証ルールに準拠していないインストールおよびアプリ内イベント。
* **拒否されたイベント**：不正イベントおよび検証ルールに違反したイベント。
* **アトリビューション修正済みインストール：** インストールハイジャックが検出されてブロックされた後、アトリビューション先が本来のメディアソースに修正されたインストール。

**ポストバック**

* 連携パートナーは、拒否されたイベントのポストバックをリアルタイムで受信します。
* アトリビューション修正済みインストールのアプリ内イベントについては、不正イベントのポストバックは送信されません。
* 拒否されたイベントのポストバックは、パートナーがインストールと拒否されたイベントのポストバック用に指定したエンドポイントに送信されます。次のパラメータが追加されます。  
  * ブロック理由
  * 拒否の詳細理由
  * 拒否されたイベントかどうか
  * 拒否理由の値（取得できる場合）。例：`reject_reason=site_blacklist&reject_reason_value="1123456"&is_rejected=1`

以下の表に、拒否理由、拒否理由の値、および各理由の説明を示します。

| 拒否理由 | 拒否理由の値 | ユーザーによる設定 | 説明 |
| --- | --- | --- | --- |
| ctit\_anomalies | 計測されたクリックからインストールまでの時間（秒） | **x** | CTIT（クリックからインストールまでの時間）が不自然なために、アトリビューション対象のクリックがブロックされたケース。 |
| store\_install\_validation | 該当なし | **x** | App Storeによる検証に失敗したインストール。 |
| site\_blacklist | サイトID | **x** | 不正行為の割合が高いためにAppsFlyerがブロックしたサイトIDからのインストール。 AppsFlyerの内部アルゴリズムによって判定されます。 |
| bots | 該当なし | **x** | ボットによるインストールの試みがブロックされたケース。 |
| click\_flood | サイトIDまたは空欄 | **x** | CTITが長くコンバージョン率が低いインストールが多数見られたために、AppsFlyerがブロックしたクラスターからのインストール。 |
| behavioral\_anomalies | 該当なし | **x** | インストール後の挙動に一貫性がなく異常が見られるために、インストール不正としてブロックされたケース。 |
| install\_hijacking | 該当なし | **x** | Google PlayのサーバーサイドAPIの情報に基づき、クリックとインストールのタイミングが不自然なために、アトリビューション対象のクリックがインストールハイジャックとしてブロックされたケース。 |
| validation\_bots | ルール名または空欄 | ✓ | 顧客が定義したルール。 |
| validation\_hijacking | ルール名 | ✓ | 顧客が定義したルール。 |
| ai\_layer | 該当なし | **x** | AIモデルで膨大なデータを分析することで、不正なデバイスやインストール行為の検出精度を高めています。 |

<div id="reject-reasons-for-in-app-events" />

#### アプリ内イベントの拒否理由

| 拒否理由 | 拒否理由の値 | 説明 |
| --- | --- | --- |
| インストールの値を引き継ぐ | インストールの値を引き継ぐ | <Anchor target="_blank" href="/marketers/ja/docs/protect360-raw-data-reports#ブロック理由">インストール</Anchor>または<Anchor target="_blank" href="/marketers/ja/docs/protect360-raw-data-reports#ブロック理由">ブロックリスト</Anchor>のレベルでの判定により、最初のインストールが不正と判断されたケース。 |
| inapps\_bots | fake\_device\_parameters | AppsFlyerのアルゴリズムによって不正が検出されたケース。 |
| validation\_inapps | invalid\_event\_name | リクエストされた検証ルール、または手動で定義した検証ルールに基づきます。 |
| validation\_inapps | invalid\_event\_value | リクエストされた検証ルール、または手動で定義した検証ルールに基づきます。 |
| validation\_inapps | ルール名 | 手動で定義したルールに基づきます。 |

<div id="important" />

> 🚧 **重要**
>
> * 正当なイベントのポストバックと拒否されたイベントのポストバックを区別するには、<Anchor target="_blank" href="/partners/ja/docs/postback-macros-for-ad-networks#インストールアプリ内イベント拒否されたイベントのマクロ">拒否されたイベント用のポストバックマクロ</Anchor>を設定する必要があります。
> * 高プライバシーモード（AP）で拒否されたイベントのポストバックを有効にするには、まず<Anchor target="_blank" href="/partners/ja/docs/self-serve-integration-management-for-ad-networks#通常のポストバック">デフォルトのポストバック</Anchor>に次のパラメータを追加してください。
>   * `is-rejected`
>   * `blocked-reason`
>   * `blocked-sub-reason`
>   * `blocked-reason-value`
> * 上記のパラメータをデフォルトのポストバックと高プライバシーモード（AP）のポストバックの両方に追加すると、拒否されたインストール／アプリ内イベントのポストバックが有効になります。

<div data-zendesk-anchors="rejected-attribution-postbacks-relating-to-fraud-and-validation-rules=%E4%B8%8D%E6%AD%A3%E6%A4%9C%E8%A8%BC%E3%83%AB%E3%83%BC%E3%83%AB%E3%81%AB%E3%82%88%E3%82%8B%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%81%AE%E6%8B%92%E5%90%A6%E3%81%A8%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF h_01J5597AMDVWR2KTANSF7Y7T4P=%E4%B8%8D%E6%AD%A3%E6%A4%9C%E8%A8%BC%E3%83%AB%E3%83%BC%E3%83%AB%E3%81%AB%E3%82%88%E3%82%8B%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%81%AE%E6%8B%92%E5%90%A6%E3%81%A8%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF reject-reasons-for-inapp-events=%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%81%AE%E6%8B%92%E5%90%A6%E7%90%86%E7%94%B1 h_01J5597AMDHT5GJQN7QJZKV41F=%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%81%AE%E6%8B%92%E5%90%A6%E7%90%86%E7%94%B1 h_01J5597AMD29TAZSKZS9WTFSM5=%E9%87%8D%E8%A6%81" />
