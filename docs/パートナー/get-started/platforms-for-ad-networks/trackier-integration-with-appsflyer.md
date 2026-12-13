---
title: TrackierとAppsFlyerの連携
metadata:
  keywords:
    - AdNetwork Integration
    - ad networks
    - Advertisers
    - ad network
    - Partners
    - trackier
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
  created_at: '2020-02-24T13:25:45Z'
  edited_at: '2026-11-12T12:08:22Z'
  id: 360006111917
  locale: ja
  section: Platforms for ad networks
  section_id: 6551055575185
  url: https://support.appsflyer.com/hc/ja/articles/360006111917
---
> **概要：** Trackierを利用するアドネットワークは、AppsFlyerからインストールとアプリ内イベントのアトリビューションデータを受信できます。

連携を開始するには、アトリビューションリンクのURLとポストバックURLの両方をAppsFlyerに送付してください。これらのURLは、レポートに使用します。この記事では、これらのURLの作成方法を説明します。

<div id="attribution-link-url" />

## アトリビューションリンクURL

このセクションでは、基本のアトリビューションリンクと、関連するパラメータの説明を紹介します。

<div id="base-attribution-link-url" />

### 基本のアトリビューションリンクURL

```http
https://app.appsflyer.com/com.yourapp?pid=mediaName_int&clickid={click_id}&af_siteid={publishedr_id}
&af_c_id={camp_id}
```

| AppsFlyerのベースURL | 定義 | 説明 |
| --- | --- | --- |
| https://app.appsflyer.com | ベースURL | AppsFlyerのエンドポイント |
| app\_id | アプリID | アプリごとに異なる値 |
| pid= | メディアソース名 | **\_int**は、**連携済み**ネットワークであることを示します。 |
| c= | キャンペーン名 | 広告主が指定する名前 |

<div id="attribution-link-parameters" />

### アトリビューションリンクのパラメータ

<div id="note" />

> 📘 **注意**
>
> 以下の表に示すアトリビューションリンクのパラメータは、**必須**です。
>
> パラメータの全一覧は、以下をご覧ください。
>
> * <Anchor target="_blank" href="/marketers/ja/docs/about-link-structure-and-parameters">AppsFlyer</Anchor>
> * <Anchor target="_blank" href="https://trackier.com/support/kb/tracking-macros/">Trackier</Anchor>

| AppsFlyerのパラメータ | Trackierのマクロ | 説明 |
| --- | --- | --- |
| &clickid= | `{click_id}` | 各ユーザーセッションのリクエストID |
| &af\_siteid= | `{publisher_id}` | オファー（広告案件）をプロモーションするアフィリエイト（広告配信パートナー）のID |
| &af\_c\_id= | `{camp_id}` | オファーID |

<div id="postback-urls-for-install-and-in-app-events" />

## インストールとアプリ内イベントのポストバックURL

このセクションでは、インストールとアプリ内イベントのポストバックURLおよびパラメータの例を紹介します。

<div id="ios-postback-urls" />

### **iOS**のポストバックURL

<div id="global-install-postback" />

#### グローバルインストールポストバック

```http
https://yourdomain.com/acquisition?click_id={clickid}&security_token=xxxxxxxxxxxxxxx&idfa={idfa}
```

<div id="global-in-app-event-postback" />

#### グローバルアプリ内イベントポストバック

```http
https://yourdomain.com/acquisition?click_id={clickid}&security_token=xxxxxxxxxxxxxxx&idfa={idfa}&goal_value={event-name}
```

<div id="android-postback-urls" />

### **Android**のポストバックURL

<div id="global-install-postback-1" />

#### グローバルインストールポストバック

```http
https://yourdomain.com/acquisition?click_id={clickid}&security_token=xxxxxxxxxxxxxxx&gaid={android_id}
```

<div id="global-in-app-event-postback-1" />

#### グローバルアプリ内イベントポストバック

```http
https://yourdomain.com/acquisition?click_id={click_id}&security_token=xxxxxxxxxxxxxxx&gaid={android_id}&goal_value={event-name}
```

<div id="postback-parameters" />

### ポストバックのパラメータ

| AppsFlyerのベースURL | 説明 |
| --- | --- |
| yourdomain.com | <ul><li>ネットワークID（ドメイン）名</li><li>Trackierから提供されます。</li></ul> |
| event-name | <ul><li>アプリ内イベント名</li><li>広告主が定義します。</li></ul> |
| security\_token | Trackierから提供されます。 |
| 国コード、広告ID、IDFAなど | ［任意］ポストバックに追加できるアトリビューション情報 |

<div id="finalizing-your-registration" />

## 登録の完了

すでにAppsFlyerと連携している場合<Anchor target="_blank" href="https://af-static-content.s3.eu-west-1.amazonaws.com/marketplace/static/logo/Help_GIF_Final-min.gif">パートナーアシスタントウィジェット</Anchor>から、URLを送付してください。

まだAppsFlyerと連携していない場合<Anchor target="_blank" href="https://www.appsflyer.com/partners-registration/">広告パートナー登録フォーム</Anchor>に必要事項を入力してください。

<div data-zendesk-anchors="attribution-link-url=%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AFurl 01JFT1SETSSMD0Z0EEQZCYPDB6=%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AFurl base-attribution-link-url=%E5%9F%BA%E6%9C%AC%E3%81%AE%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AFurl 01JFT1SETTCEC1CAGT89SGNZNX=%E5%9F%BA%E6%9C%AC%E3%81%AE%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AFurl attribution-link-parameters=%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF%E3%81%AE%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF 01JFT1SEVJTM09KHEKS51KQB7F=%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF%E3%81%AE%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF 01JFT1SEVJR7TW06CAZWGMBZEB=%E6%B3%A8%E6%84%8F postback-urls-for-install-and-inapp-events=%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%81%A8%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AFurl 01JFT1SEWCM9DFRANRJRDSG5DC=%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%81%A8%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AFurl ios-postback-urls=ios%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AFurl 01JFT1SEWCSS585NF8P0T251PZ=ios%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AFurl global-install-postback=%E3%82%B0%E3%83%AD%E3%83%BC%E3%83%90%E3%83%AB%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF 01JFT1SEWD3A0JP6MRM1QXKX53=%E3%82%B0%E3%83%AD%E3%83%BC%E3%83%90%E3%83%AB%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF global-inapp-event-postback=%E3%82%B0%E3%83%AD%E3%83%BC%E3%83%90%E3%83%AB%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF 01JFT1SEWDT1CWHHTVWVACDT0B=%E3%82%B0%E3%83%AD%E3%83%BC%E3%83%90%E3%83%AB%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF android-postback-urls=android%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AFurl 01JFT1SEWD0HA5WKC83V8HYAA2=android%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AFurl global-install-postback::1726dfc2=%E3%82%B0%E3%83%AD%E3%83%BC%E3%83%90%E3%83%AB%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF-1 01JFT1SEWDY7882HGY032SPGP7=%E3%82%B0%E3%83%AD%E3%83%BC%E3%83%90%E3%83%AB%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF-1 global-inapp-event-postback::ab23c9cb=%E3%82%B0%E3%83%AD%E3%83%BC%E3%83%90%E3%83%AB%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF-1 01JFT1SEWDYKTWDE536A4ZY34G=%E3%82%B0%E3%83%AD%E3%83%BC%E3%83%90%E3%83%AB%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF-1 postback-parameters=%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AE%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF 01JFT1SEWEZQF38K9V9M6TNP3N=%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AE%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF finalizing-your-registration=%E7%99%BB%E9%8C%B2%E3%81%AE%E5%AE%8C%E4%BA%86 01JFT1SEWTPX9BH7N1FPN4NJJW=%E7%99%BB%E9%8C%B2%E3%81%AE%E5%AE%8C%E4%BA%86" />
