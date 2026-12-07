---
title: EverflowとAppsFlyerの連携
metadata:
  keywords:
    - everflow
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
  created_at: '2017-11-21T07:36:24Z'
  edited_at: '2026-11-12T12:08:02Z'
  id: 115005709185
  locale: ja
  section: Platforms for ad networks
  section_id: 6551055575185
  url: https://support.appsflyer.com/hc/ja/articles/115005709185
---
> **概要：** Everflowは、AppsFlyerの連携済みパートナーです。 AppsFlyerは、インストールとアプリ内イベントのアトリビューションデータをEverflowに送信します。

<div id="initiating-the-integration-with-appsflyer" />

## AppsFlyerとの連携の開始

**AppsFlyerとの連携を開始する手順：**

1. <Anchor target="_blank" href="https://www.appsflyer.com/partners-registration/">**パートナー登録情報フォーム**</Anchor>に必要事項を入力します。
2. 登録フォームを送信すると、24時間以内にパートナーデベロップメントマネージャー（PDM）からメールが届きます。
3. 連携を開始するAppsFlyerのクライアント名を、そのメールへの返信に記載してください。パートナーアシスタントウィジェットから、以下の情報をAppsFlyerに送付してください。
   * 会社名
   * 背景が透明なロゴ
   * 推奨するEverflowのアトリビューションリンクテンプレート（以下のテンプレートを使用してください）
   * *pid*には、選択した名称を設定する必要があります。この名称がAppsFlyerのレポートに表示されます。
   * 追加で使用したい値
   * インストールとアプリ内イベントのポストバックを設定するための、EverflowのネットワークID（nid）とポストバック用ドメイン

<div id="attribution-url-template" />

### アトリビューションURLテンプレート

```http
https://app.appsflyer.com/{app_id}?pid=mediaName_int&clickid={transaction_id}&af_siteid={affiliate_id}
&af_sub_siteid={affiliate_source_id}&idfa={idfa}&sha1_idfa={idfa_sha1}&advertising_id={google_aid}
&af_cost_value={amount}&af_cost_currency={offer_currency}&af_cost_model=CPI
```

すでにAppsFlyerと連携している場合は、パートナーアシスタントウィジェットからお問い合わせください。

 その際、新しいEverflowのポストバックとアトリビューションリンクのテンプレートを添付してください。

<div id="creating-your-attribution-link" />

## アトリビューションリンクの作成

アトリビューションリンクは、AppsFlyerの基本リンクに、以下で説明するアドネットワーク側の追加マクロを組み合わせて作成します。 

AppsFlyerの基本のアトリビューションリンクと、各マクロの詳細を以下に示します。

| AppsFlyerのベースURL | 説明 |
| --- | --- |
| `https://app.appsflyer.com/{app_id}?` | AppsFlyerのエンドポイント<br /><br />app\_ id= アプリ固有のID。プロモーションするアプリのIDを指定します。 |
| pid= | メディアソース名に\_intを付けます。これは、連携済みのネットワークを識別するために使用されます。例：mediaName\_int |
| c= | キャンペーン名 |

Everflowの追加マクロを設定したアトリビューションリンクの完成例を以下に示します。

```http
https://app.appsflyer.com/com.appsflyer?pid=mediaName_int&clickid={transaction_id}&af_siteid={affiliate_id}
&af_sub_siteid={affiliate_source_id}&idfa={idfa}&sha1_idfa={idfa_sha1}&advertising_id={google_aid}
&af_cost_value={amount}&af_cost_currency={offer_currency}&af_cost_model=CPI
```

<div id="note" />

> 📘 **注意**
>
> * CPI以外のコストモデルを使用するキャンペーンでは、**&af\_cost\_model=** パラメータを、該当するモデルに変更してください。例：CPA、CPC
> * すでにAppsFlyerのパートナーで、他のプラットフォームからEverflowへ移行する場合は、アトリビューションリンクに必ず`&af_additional_postback=1`を追加してください。

AppsFlyerのパラメータ一覧は、<Anchor target="_blank" href="/partners/ja/docs/postback-macros-for-ad-networks">こちら</Anchor>をご覧ください。

Everflowのマクロ一覧は、<Anchor target="_blank" href="https://help.everflow.io/support/solutions/articles/22000176119-parameters-and-macros">こちら</Anchor>をご覧ください。

<div id="integrating-your-install-and-in-app-event-postbacks" />

## インストールとアプリ内イベントのポストバック連携

<div id="note-1" />

> 📘 **注意**
>
> * Everflow向けのインストールとアプリ内イベントのポストバックの書式を以下で説明します。
> * 以下のポストバックの[everflow\_domain\_placeholder]を自社のEverflowカスタムドメインに置き換えて、AppsFlyerに送付する必要があります。
> * NIDは、Everflowが提供するネットワークIDです。

<div id="global-install-postback" />

## グローバルインストールポストバック

```http
https://[everflow_domain_placeholder]/?nid=[everflow_network_placeholder]&transaction_id=$$click(clickid)
```

<div id="global-in-app-event-postback" />

## グローバルアプリ内イベントポストバック

```http
https://[everflow_domain_placeholder]/?event_id=[everflow_eventid_placeholder]&nid=[everflow_network_placeholder]&transaction_id=$$click(clickid)
```

**Event\_ID**

オファー（広告案件）内の各イベントに対して、Everflowが生成する一意のアプリ内イベントIDです。

**Event\_ID= 広告主が、アプリごとにAppsFlyerの管理画面の［Event Tag（イベントタグ）］に設定する値です。**

アプリ内で実際に使用されているイベント名です。

アプリ内イベントの動的イベントマッピングについては、<Anchor target="_blank" href="/partners/ja/docs/dynamic-event-mapping-for-in-app-events">こちら</Anchor>をご覧ください。

<div id="event-setup-in-everflow" />

## Everflowでのイベント設定

**Everflowでイベントを設定するには、以下の手順を実行します**。

1. オファー単位でイベントを設定する方法は、<Anchor target="_blank" href="https://help.everflow.io/support/solutions/articles/22000176131-add-post-conversion-events-">こちらのガイド</Anchor>をご覧ください。
2. 設定後、各イベントに対応するイベントIDを控えておきます。以下の例では、購入のイベントIDは275、登録のイベントIDは276です。
3. これらのイベントをAppsFlyerのアトリビューションリンクに追加します。  
   「&goalid\_x」の値ごとに、1つのイベントIDを設定する必要があります。  
   「x」は、それぞれ異なるgoalidの番号に置き換えてください。この例では、&goalid\_1=275と&goalid\_2=276を使用しています。
4. オファーを編集したら、［**General（一般設定）**］ページにあるAppsFlyerのアトリビューションリンクに、これらの値を追加します。 ![](https://files.readme.io/2c8e34fb91800fefac0da3c9285579833cdb17366234529001683ae008fba851-360002535645.png)
5. AppsFlyerのアトリビューションリンクに&goalid\_1=275&goalid\_2=276を追加し、保存をクリックします。  
   設定が完了すると、以下のようになります（イベントIDは環境によって異なる場合があります）。 ![](https://files.readme.io/9c62bc03423febe5e990bb230c5a5c3023dba723b7c8877ead5d3328a24ee3bb-360002539489.png)
6. 広告主に、AppsFlyerでこれらのイベントをマッピングするよう依頼してください。詳しくは、アプリ内イベントの動的イベントマッピングを参照してください。
7. Everflowからイベントポストバックを取得してAppsFlyerに送付します。広告主側の各イベントに、正しいgoalidマクロがマッピングされていることを確認してください。

<div data-zendesk-anchors="initiating-the-integration-with-appsflyer=appsflyer%E3%81%A8%E3%81%AE%E9%80%A3%E6%90%BA%E3%81%AE%E9%96%8B%E5%A7%8B h_01KPJWT3XQ0WZRT7PD6GVRR6SH=appsflyer%E3%81%A8%E3%81%AE%E9%80%A3%E6%90%BA%E3%81%AE%E9%96%8B%E5%A7%8B attribution-url-template=%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3url%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88 h_01KPJWT3XQZKMBEP7S20TNT82Q=%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3url%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88 creating-your-attribution-link=%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF%E3%81%AE%E4%BD%9C%E6%88%90 h_01KPJWT3XQ4M7Z0G1EDD2BNGXP=%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF%E3%81%AE%E4%BD%9C%E6%88%90 h_01KPJWT3XQEX5TFPKBW14CZPQ3=%E6%B3%A8%E6%84%8F integrating-your-install-and-inapp-event-postbacks=%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%81%A8%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E9%80%A3%E6%90%BA h_01KPJWT3XQ86V1D429YC6FSP2Z=%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%81%A8%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E9%80%A3%E6%90%BA h_01KPJWT3XQ8E01ZJAZPXSFH55P=%E6%B3%A8%E6%84%8F-1 global-install-postback=%E3%82%B0%E3%83%AD%E3%83%BC%E3%83%90%E3%83%AB%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF h_01KPJWT3XQW3TKNPR7Z6K2NCQZ=%E3%82%B0%E3%83%AD%E3%83%BC%E3%83%90%E3%83%AB%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF global-inapp-event-postback=%E3%82%B0%E3%83%AD%E3%83%BC%E3%83%90%E3%83%AB%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF h_01KPJWT3XQCM2BWTJVDXSVSBQP=%E3%82%B0%E3%83%AD%E3%83%BC%E3%83%90%E3%83%AB%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF event-setup-in-everflow=everflow%E3%81%A7%E3%81%AE%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E8%A8%AD%E5%AE%9A h_01KPJWT3XQ9K4WPVCSGGGC4Z6S=everflow%E3%81%A7%E3%81%AE%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E8%A8%AD%E5%AE%9A" />
