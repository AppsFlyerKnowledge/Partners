---
title: CAKEとAppsFlyerの連携
metadata:
  keywords:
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
  created_at: '2016-01-11T14:44:55Z'
  edited_at: '2026-11-12T12:07:57Z'
  id: 207273986
  locale: ja
  section: Platforms for ad networks
  section_id: 6551055575185
  url: https://support.appsflyer.com/hc/ja/articles/207273986
---
> **概要：** CAKEを利用するアドネットワークは、インストールとアプリ内イベントのアトリビューションデータをAppsFlyerから受信できます。

<div id="base-attribution-link" />

## 基本のアトリビューションリンク

基本のアトリビューションリンクと、各パラメータの詳細を以下に示します。

`https://app.appsflyer.com/app_id?pid=mediaName_int&c={campaign}`

| AppsFlyerのベースURL | 説明 |
| --- | --- |
| https://app.appsflyer.com | AppsFlyerのエンドポイント |
| app\_id | アプリ固有のID。プロモーションするアプリごとに値が異なります。 |
| pid | メディアソース名に **\_int**を付けます。AppsFlyerのサーバーは、これを使って**連携済み**のネットワークを識別します。 |
| c | キャンペーン名 |

<div id="recommended-attribution-link-parameters" />

### 推奨するアトリビューションリンクパラメータ

| AppsFlyerのパラメータ | CAKEのマクロ | 説明 |
| --- | --- | --- |
| clickid | #oreqid# | 各ユーザーセッションのリクエストID。**必須**。 |
| af\_siteid | #affid# | オファー（広告案件）を配信するアフィリエイト（広告配信パートナー）のID。**任意**。 |

AppsFlyerのパラメータ一覧は、<Anchor target="_blank" href="/marketers/ja/docs/about-link-structure-and-parameters">こちら</Anchor>をご覧ください。

CAKEのマクロ一覧は、<Anchor target="_blank" href="https://support.getcake.com/support/solutions/articles/5000566463-tokens">こちら</Anchor>をご覧ください。

<div id="complete-attribution-link-template" />

### アトリビューションリンクの完成形テンプレート

```http
https://app.appsflyer.com/com.appsflyer?pid=mediaName_int&clickid=#oreqid#
```

<div id="install-and-in-app-event-postbacks" />

## インストールとアプリ内イベントのポストバック

<div id="global-install-postback" />

### グローバルインストールポストバック

```http
https://{company-domain}.com/p.ashx?f=pb&r=(Click-ID)
```

<div id="global-in-app-event-postback" />

### グローバルアプリ内イベントポストバック

```http
Click-ID
```

`{Company-Domain}`は、CAKEが提供するネットワークID（ドメイン）です。  
e= 広告主が、アプリごとにAppsFlyerの管理画面の［**Event Tag（イベントタグ）**］に設定する値です。アプリ内で実際に使用されているイベント名を指定します。  
CAKEのポストバック構造の詳細はこちら

<div id="appsflyer-in-app-events-dashboard" />

### AppsFlyerのアプリ内イベントダッシュボード

<Image align="center" alt="IAEP.png" src="https://files.readme.io/3ce734c3930649fdb0b119cd6e12e135e6bcba19225862e9e93b93991451fc8b-360002326529.png" />

ご要望に応じて、国コード、広告ID、IDFAなどのアトリビューション情報をポストバックに追加できます。

<div id="finalizing-your-registration" />

## 登録の完了

* すでにAppsFlyerと連携している場合は、<Anchor target="_blank" href="https://af-static-content.s3.eu-west-1.amazonaws.com/marketplace/static/logo/Help_GIF_Final-min.gif">パートナーアシスタントウィジェット</Anchor>からお問い合わせください。
* まだAppsFlyerと連携していない場合は、<Anchor target="_blank" href="https://www.appsflyer.com/partners-registration/">広告パートナー登録フォーム</Anchor>に必要事項を入力してください。

<div data-zendesk-anchors="base-attribution-link=%E5%9F%BA%E6%9C%AC%E3%81%AE%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF 01EZPMKP0AFM26H2ZG9FY1D2S4=%E5%9F%BA%E6%9C%AC%E3%81%AE%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF recommended-attribution-link-parameters=%E6%8E%A8%E5%A5%A8%E3%81%99%E3%82%8B%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF 01EZPMKP0A7DBV5KAGZ08C3R49=%E6%8E%A8%E5%A5%A8%E3%81%99%E3%82%8B%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF complete-attribution-link-template=%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF%E3%81%AE%E5%AE%8C%E6%88%90%E5%BD%A2%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88 01EZPMKP0AH1MB0XYE3PXQPP0V=%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF%E3%81%AE%E5%AE%8C%E6%88%90%E5%BD%A2%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88 install-and-inapp-event-postbacks=%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%81%A8%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF 01EZPMKP0A2D0PB41GD04HX9JX=%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%81%A8%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF global-install-postback=%E3%82%B0%E3%83%AD%E3%83%BC%E3%83%90%E3%83%AB%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF 01EZPMKP0AVAJRP8YM48T4GV47=%E3%82%B0%E3%83%AD%E3%83%BC%E3%83%90%E3%83%AB%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF global-inapp-event-postback=%E3%82%B0%E3%83%AD%E3%83%BC%E3%83%90%E3%83%AB%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF 01EZPMKP0AM7JD7HWW7BCJDQF3=%E3%82%B0%E3%83%AD%E3%83%BC%E3%83%90%E3%83%AB%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF appsflyer-inapp-events-dashboard=appsflyer%E3%81%AE%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%83%80%E3%83%83%E3%82%B7%E3%83%A5%E3%83%9C%E3%83%BC%E3%83%89 01EZPMKP0AJTYT0G9E8G833KT0=appsflyer%E3%81%AE%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%83%80%E3%83%83%E3%82%B7%E3%83%A5%E3%83%9C%E3%83%BC%E3%83%89 finalizing-your-registration=%E7%99%BB%E9%8C%B2%E3%81%AE%E5%AE%8C%E4%BA%86 h_01HY03H1PMWZX3T12RZFV15CFE=%E7%99%BB%E9%8C%B2%E3%81%AE%E5%AE%8C%E4%BA%86" />
