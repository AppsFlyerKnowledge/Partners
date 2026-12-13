---
title: venedashとAppsFlyerの連携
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
  created_at: '2020-04-24T21:20:47Z'
  edited_at: '2026-11-12T12:08:27Z'
  id: 360007705617
  locale: ja
  section: Platforms for ad networks
  section_id: 6551055575185
  url: https://support.appsflyer.com/hc/ja/articles/360007705617
---
> **概要：** AppsFlyerからvenedashにアトリビューションデータを送信します。 AppsFlyerは、インストールとアプリ内イベントの両方のデータをvenedashに送信できます。

<div id="venedash-integration-setup" />

## venedashとの連携設定

* すでにAppsFlyerと連携している場合は、<Anchor target="_blank" href="https://af-static-content.s3.eu-west-1.amazonaws.com/marketplace/static/logo/Help_GIF_Final-min.gif">パートナーアシスタントウィジェット</Anchor>からお問い合わせください。
* まだAppsFlyerと連携していない場合は、<Anchor target="_blank" href="https://www.appsflyer.com/partners-registration/">広告パートナー登録フォーム</Anchor>に必要事項を入力してください。

**AppsFlyerとの連携を有効にするには：**

1. <strong>AppsFlyer</strong>で、<strong>［連携］</strong> > <strong>［パートナー連携］>［アクティブな連携］</strong>に移動し、パートナーの一覧からVenedashを選択します。
2. <strong>［連携］</strong>タブで、<strong>［パートナーを有効化］</strong>をオンにします。
3. <strong>［アトリビューションリンク］</strong>タブに移動し、以下の必須パラメータを含むアトリビューションリンクを生成します。

   

| AppsFlyerのパラメータ | venedashのパラメータ | 説明 |
| --- | --- | --- |
| &clickid= | `{#ydrid#}` | 各ユーザーセッションのリクエストID |
| &af\_siteid= | `{#ydr_pid#}` | オファー（広告案件）をプロモーションするアフィリエイト（広告配信パートナー）のID |
| &advertising\_id | `{#android_adv#}` | AndroidのデバイスID |
| &idfa= | `{#iosidfa#}` | iOSのデバイスID |

   pidパラメータの値はAppsFlyerチームが入力します。  
   例

   ```http
   https://app.appsflyer.com/com.appsflyer?pid=mediaName_int&clickid=#ydrid#&af_siteid=#ydr_pid#&advertising_id=advertising_id&idfa=#iosidfa#">https://app.appsflyer.com/com.appsflyer?pid=mediaName_int&clickid=#ydrid#&af_siteid=#ydr_pid#&advertising_id=advertising_id&idfa=#iosidfa#
   ```

   詳細は、<Anchor target="_blank" href="/marketers/ja/docs/about-link-structure-and-parameters">アトリビューションリンクのパラメータ</Anchor>をご覧ください。
4. Venedashでオファーを作成し、［Destination URL］フィールドにAppsFlyerのアトリビューションリンクを貼り付けます。

   <Image align="center" alt="venedash-destination_url-en_us.png" src="https://files.readme.io/2a284eab8d25f57f1bfa2981e2d86bf16bce16b64b61858fdb819d5ac14eac20-360016242798.png" />

<div data-zendesk-anchors="venedash-integration-setup=venedash%E3%81%A8%E3%81%AE%E9%80%A3%E6%90%BA%E8%A8%AD%E5%AE%9A h_01HKW87R2DGCXHZSVSV9D9203Z=venedash%E3%81%A8%E3%81%AE%E9%80%A3%E6%90%BA%E8%A8%AD%E5%AE%9A" />
