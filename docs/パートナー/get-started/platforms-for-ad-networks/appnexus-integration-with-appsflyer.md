---
title: AppNexusとAppsFlyerの連携
metadata:
  keywords:
    - Integration
    - AppNexus
    - Advertisers
    - Ad Networks
    - Partners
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
  created_at: '2016-01-11T14:45:34Z'
  edited_at: '2026-11-12T12:07:55Z'
  id: 207583523
  locale: ja
  section: Platforms for ad networks
  section_id: 6551055575185
  url: https://support.appsflyer.com/hc/ja/articles/207583523
---
> **概要：** AppNexusを利用するアドネットワークは、AppsFlyerの確率論的モデリングを活用して、インストールとアプリ内イベントのアトリビューションデータを受信できます。

<div id="starting-the-integration" />

## 連携の開始

連携を開始するには、レポートに使用するアトリビューションリンクとポストバックの両方をAppsFlyerに送付する必要があります。

基本のアトリビューションリンクと、各パラメータの詳細を以下に示します。

`https://app.appsflyer.com/app_id?pid=mediaName_int&c={campaign}`

| AppsFlyerのベースURL | 説明 |
| --- | --- |
| https://app.appsflyer.com | AppsFlyerのエンドポイント |
| app\_id | アプリ固有のID。プロモーションするアプリごとに値が異なります。 |
| pid | メディアソース名に **\_int**を付けます。AppsFlyerのサーバーは、これを使って**連携済み**のネットワークを識別します。 |
| c | キャンペーン名 |

**AppNexusの広告IDマクロ**

| OS | マクロ |
| --- | --- |
| Android | &advertising\_id=$`{DEVICE_AAID}` |
| iOS | idfa=$`{DEVICE_APPLE_IDA}` |

**推奨するアトリビューションリンクパラメータ**

| AppsFlyerのパラメータ | AppNexusのマクロ | 説明 |
| --- | --- | --- |
| clickid | $`{SSP_DATA}` | 各ユーザーセッションのリクエストID。**必須**。 |
| af\_siteid | $`{PUBLISHER_ID}` | オファー（広告案件）を配信するアフィリエイト（広告配信パートナー）のID。**任意**。 |

AppsFlyerのパラメータ一覧は、<Anchor target="_blank" href="/marketers/ja/docs/about-link-structure-and-parameters">こちら</Anchor>をご覧ください。

AppNexusのマクロ一覧は、<Anchor target="_blank" href="https://wiki.appnexus.com/display/sdk/Welcome">こちら</Anchor>をご覧ください。

<div id="complete-attribution-link-template" />

### アトリビューションリンクの完成形テンプレート

```http
https://app.appsflyer.com/com.appsflyer?pid=mediaName_int&clickid=${SSP_DATA}&af_siteid=${PUBLISHER_ID}
```

<div id="install-and-in-app-event-postbacks" />

### インストールとアプリ内イベントのポストバック

グローバルインストールポストバック

```http
https://sspx-router.adnxs.net/sspx?id={ID}&sspdata={clickid}
```

`{ID}`は、AppNexusが提供するネットワークIDです。アプリごとにAppsFlyerの管理画面に入力します。

<div id="appsflyer-install-dashboard" />

### AppsFlyerのインストールダッシュボード

<Image align="center" alt="appnexus-pixelid.png" src="https://files.readme.io/0f14632fc7421fbbb26f90c13cc37afad58e4e217f4bcebd931cddb7576c5113-360018728918.png" />

ご要望に応じて、国コード、広告ID、IDFAなどのアトリビューション情報をポストバックに追加できます。

<div id="finalizing-your-registration" />

## 登録の完了

* すでにAppsFlyerと連携している場合は、<Anchor target="_blank" href="https://af-static-content.s3.eu-west-1.amazonaws.com/marketplace/static/logo/Help_GIF_Final-min.gif">パートナーアシスタントウィジェット</Anchor>からお問い合わせください。
* まだAppsFlyerと連携していない場合は、<Anchor target="_blank" href="https://www.appsflyer.com/partners-registration/">広告パートナー登録フォーム</Anchor>に必要事項を入力してください。

<div data-zendesk-anchors="starting-the-integration=%E9%80%A3%E6%90%BA%E3%81%AE%E9%96%8B%E5%A7%8B 01JFT0Z4H4N0SFK6CAKQGW41Q4=%E9%80%A3%E6%90%BA%E3%81%AE%E9%96%8B%E5%A7%8B complete-attribution-link-template=%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF%E3%81%AE%E5%AE%8C%E6%88%90%E5%BD%A2%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88 01JFT0Z4H7MA1B9FMNWKESF170=%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF%E3%81%AE%E5%AE%8C%E6%88%90%E5%BD%A2%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88 install-and-inapp-event-postbacks=%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%81%A8%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF 01JFT0Z4H7TZPQCFGZCASNWHD7=%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%81%A8%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF appsflyer-install-dashboard=appsflyer%E3%81%AE%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%83%80%E3%83%83%E3%82%B7%E3%83%A5%E3%83%9C%E3%83%BC%E3%83%89 01JFT0Z4H89BP3YWFRSJ69RK6D=appsflyer%E3%81%AE%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%83%80%E3%83%83%E3%82%B7%E3%83%A5%E3%83%9C%E3%83%BC%E3%83%89 finalizing-your-registration=%E7%99%BB%E9%8C%B2%E3%81%AE%E5%AE%8C%E4%BA%86 01JFT0Z4H9TF582WHB69MT9VP2=%E7%99%BB%E9%8C%B2%E3%81%AE%E5%AE%8C%E4%BA%86" />
