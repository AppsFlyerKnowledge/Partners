---
title: FuseClickとAppsFlyerの連携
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
  created_at: '2016-01-11T14:46:45Z'
  edited_at: '2026-11-12T12:08:09Z'
  id: 207583573
  locale: ja
  section: Platforms for ad networks
  section_id: 6551055575185
  url: https://support.appsflyer.com/hc/ja/articles/207583573
---
> **概要：** FuseClickを利用するアドネットワークは、AppsFlyerの確率論的モデリングを活用して、インストールとアプリ内イベントのアトリビューションデータを受信できます。

<div id="basic-attribution-link" />

## 基本のアトリビューションリンク

基本のアトリビューションリンクと、各パラメータの詳細を以下に示します。

```http
https://app.appsflyer.com/app_id?pid=mediaName_int&c={campaign}
```

| AppsFlyerのベースURL | 説明 |
| --- | --- |
| https://app.appsflyer.com | AppsFlyerのエンドポイント |
| app\_id | アプリ固有のID。プロモーションするアプリごとに値が異なります。 |
| pid | メディアソース名に **\_int**を付けます。AppsFlyerのサーバーは、これを使って**連携済み**のネットワークを識別します。 |
| c | キャンペーン名 |

**推奨するアトリビューションリンクパラメータ**

| AppsFlyerのパラメータ | FuseClickのマクロ | 説明 |
| --- | --- | --- |
| clickid | `{TID}` | 各ユーザーセッションのリクエストID。**必須**。 |
| af\_siteid | `{SC}` | オファー（広告案件）を配信するアフィリエイト（広告配信パートナー）のID。**任意**。 |

AppsFlyerのパラメータ一覧は、<Anchor target="_blank" href="/partners/ja/docs/postback-macros-for-ad-networks">こちら</Anchor>をご覧ください。

FuseClickのマクロ一覧は、<Anchor target="_blank" href="https://support.fuseclick.com/documentation/open/iwf/2016/0805/199.html">こちら</Anchor>をご覧ください。

アトリビューションリンクの完成形テンプレート

```http
https://app.appsflyer.com/com.appsflyer?pid=mediaName_int&clickid={TID}&af_siteid={ADV_SID}
```

<div id="install-and-in-app-event-postbacks" />

### インストールとアプリ内イベントのポストバック

グローバルインストールポストバック

```
https://tracking.zadsmobile.com/pb?tid={TID}
```

ご要望に応じて、国コード、広告ID、IDFAなどのアトリビューション情報をポストバックに追加できます。

<div id="finalizing-your-registration" />

## 登録の完了

* すでにAppsFlyerと連携している場合は、<Anchor target="_blank" href="https://af-static-content.s3.eu-west-1.amazonaws.com/marketplace/static/logo/Help_GIF_Final-min.gif">パートナーアシスタントウィジェット</Anchor>からお問い合わせください。
* まだAppsFlyerと連携していない場合は、<Anchor target="_blank" href="https://www.appsflyer.com/partners-registration/">広告パートナー登録フォーム</Anchor>に必要事項を入力してください。

<div data-zendesk-anchors="basic-attribution-link=%E5%9F%BA%E6%9C%AC%E3%81%AE%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF 01JFT0DX287AWQND2BYFSV50HW=%E5%9F%BA%E6%9C%AC%E3%81%AE%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF install-and-inapp-event-postbacks=%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%81%A8%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF 01JFT0DX2B6FFE3K7VTXG1YVJ1=%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%81%A8%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF finalizing-your-registration=%E7%99%BB%E9%8C%B2%E3%81%AE%E5%AE%8C%E4%BA%86 01JFT0DX2BD8A19BY9197X11QW=%E7%99%BB%E9%8C%B2%E3%81%AE%E5%AE%8C%E4%BA%86" />
