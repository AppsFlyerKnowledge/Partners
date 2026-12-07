---
title: アドネットワーク向けProtect360レポート
metadata:
  keywords:
    - Ad Networks
    - Partners
    - Protect360
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-roy-yanai
    - Protect360
    - Ad Networks
  created_at: '2022-02-08T14:53:48Z'
  edited_at: '2026-11-12T12:02:05Z'
  id: 4420246395793
  locale: ja
  section: Rejected traffic
  section_id: 6551666000273
  url: https://support.appsflyer.com/hc/ja/articles/4420246395793
---
> **概要：** ユーザー獲得やリターゲティングを担うアドネットワークは、ブロックされたクリックとインプレッションのデータを取得できます。

<div id="protect360-reports-for-ad-networks" />

## アドネットワーク向けProtect360レポート

**注意**：本記事では、アドネットワークのみが利用できるProtect360レポートを説明します。広告主も利用できるデータについては、<Anchor target="_blank" href="/partners/ja/docs/protect360-for-integrated-partners">連携済みパートナー向けProtect360</Anchor>を参照してください。

アドネットワークは、以下の理由でブロックされたクリックとインプレッションに関する有用な情報を含むレポートを、<Anchor target="_blank" href="/partners/ja/docs/data-locker-for-partners">パートナー向けData Locker</Anchor>経由で取得できます。

* アドネットワークが不正の基準値を超えた際に発生する、クリックとインプレッションのブロック。レポートには、ブロックの総数と、クリックおよびインプレッションの受け付け制限によるブロック数が含まれます。<Anchor target="_blank" href="/partners/ja/docs/protect360-for-integrated-partners#インプレッションの受け付け制限キャッピング">受け付け制限（キャッピング）の詳細</Anchor>
* クリック署名の検証失敗：アドネットワークのPIDパラメータとクリックを検証するための署名が付いたクリックで、署名を検証できなかった場合です。<Anchor target="_blank" href="/partners/ja/docs/click-signing-for-ad-networks">クリック署名の詳細</Anchor>

アドネットワークは、自社全体を対象とするこのデータを取り込み、ブロックされたクリックとインプレッションを顧客横断で把握して、不正対策に活用できます。

<div id="report-considerations" />

### レポートに関する注意事項

* ユーザー獲得 / リターゲティングを担うパートナーのバケットに、CSV形式でデータが配信されます。
* 当該アドネットワークに関連するディメンションと指標が含まれ、無関係なディメンションは除外されます。
* <Anchor target="_blank" href="/partners/ja/docs/data-locker-for-partners">パートナー向けData Locker</Anchor>経由で利用できます。
* 更新頻度：<Anchor target="_blank" href="/marketers/ja/docs/about-data-freshness-and-timezone-support#ad-revenue">日次。ある日のデータは翌日に配信されます</Anchor>。データは毎日07:00<Anchor target="_blank" href="/marketers/ja/docs/about-data-freshness-and-timezone-support#daily">（UTC）</Anchor>に、Data Lockerバケットのh=23フォルダに書き込まれます。
* 対象アプリ：すべてのアプリのデータが、1つのレポートに含まれます。

<div id="report-types" />

## レポートの種類

<div id="blocked-clicks-and-impressions" />

<Accordion title="ブロックされたクリックとインプレッション">

このレポートには、受け付け制限やその他の理由でブロックされたクリックとインプレッションの集計データが含まれます。 

<div id="report-structure-fieldsdimensions" />

#### レポートの構成 ｜ フィールド / ディメンション

| **フィールド** | **説明** |
| --- | --- |
| app\_id | AppsFlyer上のアプリID。 |
| site\_id | 広告を表示したパブリッシャーの識別ID。 |
| date | ブロックされた日付 |
| agency | <ul><li>当該アドネットワークを通じて送客した代理店。</li><li>代理店が関与していない場合、nullが返されます。</li></ul> |

<div id="report-structure-metrics" />

#### レポートの構成 ｜ 指標

| **フィールド** | **説明** |
| --- | --- |
| number\_of\_blocked\_clicks | 当該アドネットワークでブロックされたクリックの総数 |
| number\_of\_blocked\_impressions | 当該アドネットワークでブロックされたインプレッションの総数 |
| number\_of\_capped\_clicks | 当該アドネットワークで受け付け制限によりブロックされたクリック数（ブロックされたクリック全体の内数） |
| number\_of\_capped\_impressions | 当該アドネットワークで受け付け制限によりブロックされたインプレッション数（ブロックされたインプレッション全体の内数） |

</Accordion>

<div id="failed-click-signatures" />

<Accordion title="クリック署名の検証失敗">

このレポートには、クリック署名の検証失敗に関するユーザーレベルのデータが含まれます。アドネットワークが<Anchor target="_blank" href="/partners/ja/docs/click-signing-for-ad-networks">AppsFlyerのクリック署名方式</Anchor>を使用している場合、自社のPIDを含むURLへのクリックのうち、署名が無効または期限切れであるか、署名が付いていないために検証できなかったクリックが含まれます。クリック署名の検証失敗は、アドネットワークによる署名の実装に技術的な誤りがある場合や、第三者がそのアドネットワークのPIDを使用して、当該アドネットワークに代わってクリックを送信した場合に発生することがあります。

<div id="report-structure-fieldsdimensions-1" />

#### レポートの構成 ｜ フィールド / ディメンション

| **フィールド** | **説明** |
| --- | --- |
| event\_time |  |
| original\_url |  |
| failed\_signing\_reason | 例：<ul><li>Invalid signature（無効な署名）</li><li>Missing signature（署名なし）</li><li>Expired signature（署名の有効期限切れ）</li><li>Expired secret key（シークレットキーの有効期限切れ）</li></ul> |
| is\_blocking\_enabled | <Anchor target="_blank" href="/partners/ja/docs/click-signing-for-ad-networks">クリック署名API</Anchor>の設定モードを表します。<ul><li>有効の場合はTRUE。</li><li>レポートのみの場合はFALSE。</li><li>無効の場合、このフィールドはレポートに含まれません。</li></ul> |

</Accordion>

<div data-zendesk-anchors="protect360-reports-for-ad-networks=%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E5%90%91%E3%81%91protect360%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88 report-considerations=%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88%E3%81%AB%E9%96%A2%E3%81%99%E3%82%8B%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A0%85 report-types=%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88%E3%81%AE%E7%A8%AE%E9%A1%9E report-structure-fieldsdimensions=%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88%E3%81%AE%E6%A7%8B%E6%88%90--%E3%83%95%E3%82%A3%E3%83%BC%E3%83%AB%E3%83%89--%E3%83%87%E3%82%A3%E3%83%A1%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%B3 report-structure-metrics=%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88%E3%81%AE%E6%A7%8B%E6%88%90--%E6%8C%87%E6%A8%99 report-structure-fieldsdimensions::44afb679=%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88%E3%81%AE%E6%A7%8B%E6%88%90--%E3%83%95%E3%82%A3%E3%83%BC%E3%83%AB%E3%83%89--%E3%83%87%E3%82%A3%E3%83%A1%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%B3-1" />
