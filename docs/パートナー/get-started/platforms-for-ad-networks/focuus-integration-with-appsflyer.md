---
title: FOCUUSとAppsFlyerの連携
metadata:
  keywords:
    - Focuus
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
  created_at: '2016-10-02T05:18:19Z'
  edited_at: '2026-11-12T12:08:05Z'
  id: 213374546
  locale: ja
  section: Platforms for ad networks
  section_id: 6551055575185
  url: https://support.appsflyer.com/hc/ja/articles/213374546
---
> **概要：** FOCUUSを利用するアドネットワークは、AppsFlyerの確率論的モデリングを活用して、インストールとアプリ内イベントのアトリビューションデータを受信できます。

<div id="creating-your-attribution-link" />

## アトリビューションリンクの作成

アトリビューションリンクは、以下のAppsFlyerの基本リンクに、アドネットワークが追加するマクロを組み合わせて作成します。

AppsFlyerの基本のアトリビューションリンクと、各マクロの詳細を以下に示します。

| AppsFlyerのベースURL | 説明 |
| --- | --- |
| https://app.appsflyer.com | AppsFlyerのエンドポイント |
| app\_id | アプリ固有のID |
| pid | メディアソース名に\_intを付けます。AppsFlyerのサーバーは、これを使って連携済みのネットワークを識別します。 |
| c | キャンペーン名 |

<div id="recommended-attribution-link-parameters" />

### 推奨するアトリビューションリンクパラメータ

| AppsFlyerのパラメータ | FOCUUSのマクロ | 説明 |
| --- | --- | --- |
| **clickid** | **`{tid}`** | **各ユーザーセッションのリクエストID**（**必須**） |
| af\_siteid | `{publisher_id}` | オファー（広告案件）を配信するアフィリエイト（広告配信パートナー）のID（任意） |

AppsFlyerのパラメータ一覧は、<Anchor target="_blank" href="/marketers/ja/docs/about-link-structure-and-parameters#計測リンクのパラメータ">こちら</Anchor>をご覧ください。

FOCUUSでは、マクロの数に制限はなく、自由に名前を付けられます。<Anchor target="_blank" href="/marketers/ja/docs/about-link-structure-and-parameters#計測リンクのパラメータ">詳しくは</Anchor><Anchor target="_blank" href="http://support.focuus.com/knowledgebase/articles/827379-traffic-source-template-tokens-macros">こちら</Anchor>をご覧ください。

<div id="complete-attribution-link-template" />

### アトリビューションリンクの完成形テンプレート

`https://app.appsflyer.com/com.appsflyer?pid={traffic_source}&clickid={tid}&af_siteid={publisher_id}`

このアトリビューションリンクを、FOCUUSキャンペーンの<Anchor target="_blank" href="http://support.focuus.com/knowledgebase/articles/827784-adding-a-new-link">リンク先</Anchor>に設定します。

<div id="install-and-in-app-event-postbacks" />

## インストールとアプリ内イベントのポストバック

**FOCUUS**でインストールとアプリ内イベントのポストバックを作成する手順：

1. インストールやその他のアプリ内イベントに対応する<Anchor target="_blank" href="http://support.focuus.com/knowledgebase/articles/827775-events">新しいイベント</Anchor>を作成します。
2. 実装用の<Anchor target="_blank" href="http://support.focuus.com/knowledgebase/articles/827766-s2s-integration">ピクセル（ポストバック）を生成</Anchor>します。
3. ［<Anchor target="_blank" href="http://support.focuus.com/knowledgebase/articles/827766-s2s-integration">Server2Server Pixel</Anchor>］欄に表示されるポストバックURLをコピーします。
4. TRANSACTION\_IDを、AppsFlyerのマクロ「**clickid**」に置き換えます。  
   `https://pixel.focuusing.com/event.php?type=imp&tid={clickid}`

**任意のポストバックパラメータ**

| FOCUUSのマクロ | 説明 | 例 |
| --- | --- | --- |
| event\_value | イベントの種類ごとの報酬額 | `https://pixel.focuusing.com/event.php?type=cpi&tid={Your_TRANSACTION_ID}&eid=49816&event_value={25}` |

**生成されたピクセルには、デフォルトでイベント名（インストール、登録など）が表示されます。例：**

* `https://traffic.focuusing.com/install?tid={TRANSACTION_ID}`
* `https://traffic.focuusing.com/conversion?tid={TRANSACTION_ID}`
* `https://traffic.focuusing.com/ftd?tid={TRANSACTION_ID}`

<div data-zendesk-anchors="creating-your-attribution-link=%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF%E3%81%AE%E4%BD%9C%E6%88%90 01JFT11W3GWZ3QFYPHEZTS7EX7=%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF%E3%81%AE%E4%BD%9C%E6%88%90 recommended-attribution-link-parameters=%E6%8E%A8%E5%A5%A8%E3%81%99%E3%82%8B%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF 01JFT11W3QWT08KMGEPGK7MV5R=%E6%8E%A8%E5%A5%A8%E3%81%99%E3%82%8B%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF complete-attribution-link-template=%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF%E3%81%AE%E5%AE%8C%E6%88%90%E5%BD%A2%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88 01JFT11W3Y7HRB7FYS1K173G2W=%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF%E3%81%AE%E5%AE%8C%E6%88%90%E5%BD%A2%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88 install-and-inapp-event-postbacks=%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%81%A8%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF 01JFT11W3YMN4RBW0WFTQ9EADK=%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%81%A8%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF" />
