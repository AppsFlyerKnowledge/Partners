---
title: PeerClickとAppsFlyerの連携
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
  created_at: '2024-01-07T08:27:18Z'
  edited_at: '2026-11-12T12:08:19Z'
  id: 21479841979793
  locale: ja
  section: Platforms for ad networks
  section_id: 6551055575185
  url: https://support.appsflyer.com/hc/ja/articles/21479841979793
---
> **概要：** PeerClickを利用するアドネットワークは、AppsFlyerの確率論的モデリングを活用して、インストールとアプリ内イベントのアトリビューションデータを受信できます。

<div id="starting-the-integration" />

## 連携の開始

連携を開始するには、レポートに使用するアトリビューションリンクとポストバックの両方をAppsFlyerに送付する必要があります。

基本のアトリビューションリンクと、各パラメータの詳細を以下に示します。

`https://app.appsflyer.com/app_id?pid=mediaName_int&c={campaign}`

| AppsFlyerのベースURL | 説明 |
| --- | --- |
| https://app.appsflyer.com | AppsFlyerのエンドポイント |
| app\_id | アプリ固有のID。プロモーションするアプリごとに値が異なります。 |
| pid= | メディアソース名に **\_int**を付けます。これは、AppsFlyerのサーバーで**連携済み**ネットワークを識別するために使用されます。 |
| c= | キャンペーン名 |

**推奨するアトリビューションリンクパラメータ**

| AppsFlyerのパラメータ | PeerClickのマクロ | 説明 |
| --- | --- | --- |
| &clickid= | `{clickid}` | ユーザーセッションを一意に識別するトランザクションID。**必須**。 |
| &af\_siteid= | `{trafficsource.id}` | トラフィックソースのID。**任意**。 |

<div id="note" />

> 📘 **注意**
>
> * AppsFlyerのパラメータの全一覧は、<Anchor target="_blank" href="/marketers/ja/docs/about-link-structure-and-parameters">こちら</Anchor>をご覧ください。
> * PeerClickのマクロの全一覧は、<Anchor target="_blank" href="https://help-center.peerclick.com/en/">こちら</Anchor>をご覧ください。

<div id="complete-attribution-link-template" />

### アトリビューションリンクの完成形テンプレート

```http
https://app.appsflyer.com/com.appsflyer?pid=mediaName_int&clickid={clickid}&af_siteid={trafficsource.id}
```

<div id="install-and-in-app-event-postbacks" />

### インストールとアプリ内イベントのポストバック

**グローバルインストールポストバック**

```http
https://pstb.gopeerclick.com/postback?userid={peerclick_userid}&cid={clickid}
```

**グローバルアプリ内イベントポストバック**

`https://pstb.gopeerclick.com/postback?userid={peerclick_userid}&cid={clickid}&payout={monetary}&txid={event-name}`

* **userid：** PeerClickから提供されるユーザーIDです。
* **txid：** アプリ内で使用されている実際のイベント名です。広告主がAppsFlyer管理画面でアプリごとに**イベントタグ**として設定します。

<div id="appsflyers-in-app-event-dashboard" />

### AppsFlyerのアプリ内イベントダッシュボード

<Image align="center" alt="Voluum_msc_new_1.png" src="https://files.readme.io/ecad61ab31de52e88c483daeaa05cd223ece998f3d8c22ae400c68fc2b7537f2-21479841978001.png" />
ご要望に応じて、国コード、広告ID、IDFAなどのアトリビューション情報をポストバックに追加できます。

<div data-zendesk-anchors="starting-the-integration=%E9%80%A3%E6%90%BA%E3%81%AE%E9%96%8B%E5%A7%8B h_01HKHFT3RFWF5H349GP7MHDAYX=%E9%80%A3%E6%90%BA%E3%81%AE%E9%96%8B%E5%A7%8B h_01HM8M27S5WFJVKBG0JAFW548H=%E6%B3%A8%E6%84%8F complete-attribution-link-template=%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF%E3%81%AE%E5%AE%8C%E6%88%90%E5%BD%A2%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88 h_01HKHFT3RFDW6GZM3E72SYPJSD=%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF%E3%81%AE%E5%AE%8C%E6%88%90%E5%BD%A2%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88 install-and-inapp-event-postbacks=%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%81%A8%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF h_01HKHFT3RF1PTSJ4SF9RTQ93N8=%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%81%A8%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF appsflyers-inapp-event-dashboard=appsflyer%E3%81%AE%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%83%80%E3%83%83%E3%82%B7%E3%83%A5%E3%83%9C%E3%83%BC%E3%83%89 h_01HKHFT3RFDVPCSKJGZPRFB55V=appsflyer%E3%81%AE%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%83%80%E3%83%83%E3%82%B7%E3%83%A5%E3%83%9C%E3%83%BC%E3%83%89" />
