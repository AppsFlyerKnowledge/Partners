---
title: SKANコンバージョン値の設定ルールAPI ｜ アドネットワーク向け
metadata:
  keywords:
    - Partners
    - Marketers
    - SKAdNetwork (SKAN)
table_of_contents: false
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-gil-or
    - Marketers
    - SKAdNetwork (SKAN)
  created_at: '2022-12-26T15:03:54Z'
  edited_at: '2026-11-12T12:03:58Z'
  id: 11705009866001
  locale: ja
  section: End-user privacy
  section_id: 6551186412689
  url: https://support.appsflyer.com/hc/ja/articles/11705009866001
---
> **概要**：広告主が設定したSKANコンバージョン値の設定ルールを確認できます。

<div id="skan-cv-schema-api-for-ad-networks" />

## アドネットワーク向けSKANコンバージョン値の設定ルールAPI

SKAdNetwork（SKAN）アトリビューションでは、広告主は、インストール後の所定の期間（ウィンドウ）におけるユーザーの行動に基づいてコンバージョン値（CV）を設定し、ユーザーの質を評価します。 <Anchor target="_blank" href="/marketers/ja/docs/skadnetwork-skan-solution-guide">SKANの詳細</Anchor>

iOSは、広告を配信したアドネットワークへのポストバックを通じてCVを報告します。 iOS 15以降では、広告主の設定により、iOSからAppsFlyerにもポストバックを直接送信できます。

このAPIは、CVとアトリビューションイベント・値の対応関係をアドネットワークに提供します。アドネットワークは、この情報を使って受信したポストバックをデコードします。

APIのレスポンスは、入れ子になったJSON形式で返されます。設定ルールはアプリごとに分かれています。各CVのマッピングは、conversion\_value\_mapping配列に含まれます。

APIを利用するには、<Anchor target="_blank" href="https://dev.appsflyer.com/hc/reference/overview">アドネットワーク向けSKANコンバージョン値の設定ルールAPIの手順</Anchor>に従って対応するよう、開発者に依頼してください。キーの一覧と説明は、シミュレーターで200をクリックすると確認できます。

**注意**：

* CVの値の範囲は、以下のとおりです。
  * SKAN 4のウィンドウ1の細かいコンバージョン値：0-63。
  * SKAN 4のウィンドウ1、2、3の粗いコンバージョン値：low、medium、high。
  * SKAN 3以前：0-63。
* 広告主は、CVのマッピングをいつでも変更できます。
* 常に最新の設定ルールを取得できるよう、アドネットワーク側では、このAPIに毎日クエリを送信する必要があります。

<div data-zendesk-anchors="skan-cv-schema-api-for-ad-networks=%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E5%90%91%E3%81%91skan%E3%82%B3%E3%83%B3%E3%83%90%E3%83%BC%E3%82%B8%E3%83%A7%E3%83%B3%E5%80%A4%E3%81%AE%E8%A8%AD%E5%AE%9A%E3%83%AB%E3%83%BC%E3%83%ABapi" />
