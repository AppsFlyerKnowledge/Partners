---
title: TUNE（旧HasOffers）とAppsFlyerの連携
metadata:
  keywords:
    - Advertisers
    - Ad Networks
    - Partners
    - Tune
    - Marketers
    - Mobile Attribution
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-ravid-naori
    - Marketers
    - Mobile Attribution
    - Ad Networks
  created_at: '2015-12-22T14:55:13Z'
  edited_at: '2026-11-12T12:08:24Z'
  id: 207034806
  locale: ja
  section: Platforms for ad networks
  section_id: 6551055575185
  url: https://support.appsflyer.com/hc/ja/articles/207034806
---
> **概要：** TUNE（旧HasOffers）でアフィリエイトマーケティングキャンペーンを管理するアドネットワークが、AppsFlyerと連携してインストールとアプリ内イベントのアトリビューションデータを受信する方法を紹介します。

**連携を開始するには、以下を用意してAppsFlyerに送付してください。**

1. [アトリビューションリンク](/docs/tune-formerly-hasoffers-integration-with-appsflyer#アトリビューションリンクの作成)
2. [ポストバック](/docs/tune-formerly-hasoffers-integration-with-appsflyer#インストールとアプリ内イベントのポストバックの作成)（インストールとアプリ内イベント用）

<div id="create-attribution-link" />

## アトリビューションリンクの作成

アトリビューションリンクは、以下のAppsFlyerの基本リンクに、アドネットワークが追加するマクロを組み合わせて作成します。

AppsFlyerの基本のアトリビューションリンクと、各マクロの詳細を以下に示します。

| AppsFlyerのベースURL | 説明 |
| --- | --- |
| https://app.appsflyer.com | AppsFlyerのエンドポイント |
| app\_id | アプリ固有のID。プロモーションするアプリごとに値が異なります。 |
| pid= | メディアソース名に`_int`を付けます。これは、連携済みのネットワークを識別するために使用されます。 |
| c= | キャンペーン名 |

<div id="example-attribution-link-after-adding-tune-macros" />

### TUNEのマクロを追加したアトリビューションリンクの例

```
 
```

```http
https://app.appsflyer.com/com.appsflyer?pid=mediaName_int&clickid=
{transaction_id}&af_siteid={affiliate_id}&af_c_id={offer_id}&af_ad_id={offer_file_id}&idfa=
{ios_ifa}&advertiser_id={google_aid}&af_sub5={offer_id}
```

* 上記のリンクには、TUNEのレポート用に`af_sub5={offer_id}`を追加しています。

[TUNEのマクロ](https://help.tune.com/hasoffers/parameters-macros-in-hasoffers/)の詳細をご覧ください。

<div id="create-install-and-in-app-event-postbacks" />

## インストールとアプリ内イベントのポストバックの作成

インストールとアプリ内イベントのポストバックを作成する手順は、以下のとおりです。

1. Postback w/Transaction IDプロトコルを使用するオファー（広告案件）を作成するか、既存のオファーを選択します。
2. オファーのページの詳細セクションで、<strong>［Tracking］</strong>リンクをクリックします。
3. <strong>［Postback URL］</strong>欄からURLをコピーします。
4. ポストバックURLから`offer_id`パラメータとその値を削除し、特定のオファー用のポストバックをグローバルポストバックに変更します。

[TUNEのグローバルポストバックURL](http://help.tune.com/hasoffers/global-postback-urls/)の詳細をご覧ください。

<div id="sample-postbacks" />

### ポストバックの例

<div id="global-install-postback" />

#### グローバルインストールポストバック

```
 
```

```http
https://NETWORK_ID.go2cloud.org/aff_lsr?offer_id={af_c_id}&transaction_id={clickid}
```

<div id="in-app-event-postback" />

#### アプリ内イベントポストバック

```
 
```

```http
https://NETWORK_ID.go2cloud.org/aff_goal?a=lsr&goal_id={goal_id}&transaction_id={clickid}
```

上記のポストバックURLで使用している値は、以下のとおりです。

* NETWORK\_ID = TUNEから提供されるドメイン名（ネットワークID）
  * アトリビューションを正しく行うため、NETWORK\_IDには必ずTUNEから提供されるブランドドメイン名を使用してください。特定のオファーでカスタムトラッキングドメインを使用している場合でも、そのドメインは指定しないでください。
* goal\_id = AppsFlyer管理画面でアプリごとに設定するイベントタグこれは、アプリ内で使用されている実際のイベント名です。

詳細は、<Anchor target="_blank" href="/partners/ja/docs/dynamic-event-mapping-for-in-app-events">アプリ内イベントの動的イベントマッピング</Anchor>をご覧ください。

<div id="finalizing-your-registration" />

## 登録の完了

* すでにAppsFlyerと連携している場合は、<Anchor target="_blank" href="https://af-static-content.s3.eu-west-1.amazonaws.com/marketplace/static/logo/Help_GIF_Final-min.gif">パートナーアシスタントウィジェット</Anchor>からお問い合わせください。
* まだAppsFlyerと連携していない場合は、<Anchor target="_blank" href="https://www.appsflyer.com/partners-registration/">広告パートナー登録フォーム</Anchor>に必要事項を入力してください。

<div data-zendesk-anchors="create-attribution-link=%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF%E3%81%AE%E4%BD%9C%E6%88%90 h_01ET22GJ5N67DKECBQ41QEPEAT=%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF%E3%81%AE%E4%BD%9C%E6%88%90 example-attribution-link-after-adding-tune-macros=tune%E3%81%AE%E3%83%9E%E3%82%AF%E3%83%AD%E3%82%92%E8%BF%BD%E5%8A%A0%E3%81%97%E3%81%9F%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF%E3%81%AE%E4%BE%8B 01JFT1MXJJF3C17B3Y9Q8604BM=tune%E3%81%AE%E3%83%9E%E3%82%AF%E3%83%AD%E3%82%92%E8%BF%BD%E5%8A%A0%E3%81%97%E3%81%9F%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF%E3%81%AE%E4%BE%8B create-install-and-inapp-event-postbacks=%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%81%A8%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AE%E4%BD%9C%E6%88%90 h_01ET22H0A0MQ3HH30AJ1TMFNTQ=%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%81%A8%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AE%E4%BD%9C%E6%88%90 sample-postbacks=%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AE%E4%BE%8B 01JFT1MXJNSTV7YRVX3BPZ50CY=%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AE%E4%BE%8B global-install-postback=%E3%82%B0%E3%83%AD%E3%83%BC%E3%83%90%E3%83%AB%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF 01JFT1MXJNJBY1P51JQ3ES7QYS=%E3%82%B0%E3%83%AD%E3%83%BC%E3%83%90%E3%83%AB%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF inapp-event-postback=%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF 01JFT1MXJNMF0FWJ2RFER3E316=%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF finalizing-your-registration=%E7%99%BB%E9%8C%B2%E3%81%AE%E5%AE%8C%E4%BA%86 01JFT1MXJQAXV53RKACW0VAS6E=%E7%99%BB%E9%8C%B2%E3%81%AE%E5%AE%8C%E4%BA%86" />
