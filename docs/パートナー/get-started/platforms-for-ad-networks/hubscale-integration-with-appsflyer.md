---
title: HubscaleとAppsFlyerの連携
metadata:
  keywords:
    - Advertisers
    - Ad Networks
    - Hubscale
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
  created_at: '2017-12-19T12:25:07Z'
  edited_at: '2026-11-12T12:08:11Z'
  id: 115005874869
  locale: ja
  section: Platforms for ad networks
  section_id: 6551055575185
  url: https://support.appsflyer.com/hc/ja/articles/115005874869
---
> **概要：** Hubscaleを利用するアドネットワークが、AppsFlyerと連携する方法を紹介します。

**連携を開始するには、以下をAppsFlyerに送付する必要があります**。

1. アトリビューションリンク
2. ポストバック（インストールとアプリ内イベント用）

<div id="creating-the-attribution-link" />

## アトリビューションリンクの作成

アトリビューションリンクは、以下のAppsFlyerの基本リンクに、アドネットワークが追加するマクロを組み合わせて作成します。

AppsFlyerの基本のアトリビューションリンクと、各マクロの詳細を以下に示します。

| AppsFlyerのベースURL | 説明 |
| --- | --- |
| https://app.appsflyer.com | AppsFlyerのエンドポイント |
| app\_id | アプリ固有のID。プロモーションするアプリごとに値が異なります。 |
| pid | メディアソース名に\_intを付けます。これは、連携済みのネットワークを識別するために使用されます。 |
| c | キャンペーン名 |

Hubscaleの追加マクロを設定したアトリビューションリンクの完成例を以下に示します。

```http
https://app.appsflyer.com/com.appsflyer?pid=mediaName_int&clickid=
{transaction_id}&af_siteid={affiliate_id}&af_sub5={offer_id}af_ad_id=
{offer_file_id}&advertising_id={google_aid}&idfa={ios_ifa}" target="
_blank" rel="nofollow noopener noreferrer" data-is-link="https://
app.appsflyer.com/com.appsflyer?pid=mediaName_int&clickid={transaction_id}
&af_siteid={affiliate_id}&af_sub5={offer_id}af_ad_id={offer_file_id}
&advertising_id={google_aid}&idfa={ios_ifa}">
https://app.appsflyer.com/com.appsflyer?pid=mediaName_int&clickid=
{transaction_id}&af_siteid={pub_id}-{sub_pub_id}&advertising_id=
{google_id}&idfa={ios_ifa}
```

<Anchor target="_blank" href="/marketers/ja/docs/about-link-structure-and-parameters">AppsFlyerのパラメータ一覧</Anchor>

<div id="global-postbacks-for-installs-and-in-app-events" />

## インストールとアプリ内イベントのグローバルポストバック

Hubscaleでは、インストールとアプリ内イベントにグローバルポストバックを使用します。

インストールの場合：

```http
https://companyname.156th.com/conv?transaction_id={publisher_ref_id}&ios_ifa={ios_ifa}
&google_id={google_aid}&app_version={app_version}&language={language}&ext_country_code={country_code}
&ext_city={city}&user_agent={user_agent}&user_ip={device_ip}&adv_revenue={revenue_usd}
```

Hubscaleでは、同じトランザクションIDについて、インストール後のイベントを最大9件記録できます。以下のように、9つのグローバルポストバックをテンプレートとして作成する必要があります。

<Table>
  <thead>
    <tr>
      <th>
        イベント番号
      </th>
      <th>
        URLテンプレート
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td>
        イベント2（イベント1はインストール）
      </td>
      <td>
        ```http
        https://companyname.156th.com/conv?transaction_id={publisher_ref_id}
        &ios_ifa={ios_ifa}&google_id={google_aid}&app_version={app_version}
        &language={language}&ext_country_code={country_code}&ext_city={city}
        &user_agent={user_agent}&user_ip={device_ip}
        &adv_revenue={revenue_usd}&level=2
        ```
      </td>
    </tr>
    <tr>
      <td>
        イベント3
      </td>
      <td>
        ```http
        https://companyname.156th.com/conv?transaction_id={publisher_ref_id}
        &ios_ifa={ios_ifa}&google_id={google_aid}&app_version={app_version}
        &language={language}&ext_country_code={country_code}&ext_city={city}
        &user_agent={user_agent}&user_ip={device_ip}
        &adv_revenue={revenue_usd}&level=3
        ```
      </td>
    </tr>
    <tr>
      <td>
        イベント4
      </td>
      <td>
        ...
      </td>
    </tr>
    <tr>
      <td>
        ...
      </td>
      <td>
        ...
      </td>
    </tr>
    <tr>
      <td>
        イベント10
      </td>
      <td>
        ```http
        https://companyname.156th.com/conv?transaction_id={publisher_ref_id}
        &ios_ifa={ios_ifa}&google_id={google_aid}&app_version={app_version}
        &language={language}&ext_country_code={country_code}&ext_city={city}
        &user_agent={user_agent}&user_ip={device_ip}
        &adv_revenue={revenue_usd}&level=10
        ```
      </td>
    </tr>
  </tbody>
</Table>

イベントタグは、広告主がイベントをマッピングする際に入力する値です。

<Image align="center" alt="In-App_Events.png" src="https://files.readme.io/5fa9ea3c2428e0dce7ce6a8062ebdf9aca5b2f873cc4e3d76d815d83b3a72b64-360002301369.png" />

Hubscaleを利用するパートナーの名前がPARTNERの場合、ドメインは通常partner.156th.comとなります。

汎用のアトリビューションリンク：

```http
https://app.appsflyer.com/com.appsflyer?pid=partnername_int&clickid={transaction_id}&af_siteid={pub_id}-{sub_pub_id}&advertising_id={google_id}&idfa={ios_ifa}
```

<div id="finalizing-your-registration" />

## 登録の完了

* すでにAppsFlyerと連携している場合は、<Anchor target="_blank" href="https://af-static-content.s3.eu-west-1.amazonaws.com/marketplace/static/logo/Help_GIF_Final-min.gif">パートナーアシスタントウィジェット</Anchor>からお問い合わせください。
* まだAppsFlyerと連携していない場合は、<Anchor target="_blank" href="https://www.appsflyer.com/partners-registration/">広告パートナー登録フォーム</Anchor>に必要事項を入力してください。

<div id="mapping-of-appsflyer-parameters-and-hubscale-macros" />

## AppsFlyerのパラメータとHubscaleのマクロの対応

| AppsFlyerのパラメータ | Hubscaleのマクロ | 説明 |
| --- | --- | --- |
| pid | pub\_id | 連携済みパートナーのメディアソース名です。  <br />変更しないでください。<Anchor target="_blank" href="/marketers/ja/docs/about-link-structure-and-parameters#partner-id-pid-parameter">詳細はこちら</Anchor> |
| c | campaign\_name | キャンペーン名。広告主が指定します。 |
| clickid | transaction\_id | アドネットワークが発行する一意のクリック識別子 |
| af\_siteid | pub\_id | アドネットワークのパブリッシャーID |
| af\_sub\_siteid | sub\_pub\_id | 広告サブネットワーク / パブリッシャーのID |
| af\_c\_id | campaign\_id | キャンペーンID。広告主が指定します。 |
| af\_adset |  | 広告セット名。広告主が指定します。広告セットは、  <br />キャンペーンと広告の間に位置する  <br />中間の階層です。<Anchor target="_blank" href="/marketers/ja/docs/about-link-structure-and-parameters#データの詳細度の階層">詳細はこちら</Anchor> |
| af\_ad | adv\_name | 広告名（<Anchor target="_blank" href="/marketers/ja/docs/about-link-structure-and-parameters#データの詳細度の階層">詳細はこちら</Anchor>） |
| af\_ad\_id | adv\_id | 広告ID |
| af\_cost\_model | adv\_payout\_model | コストモデル。現在対応しているのは  <br />CPIのみです。 |
| af\_cost\_currency | adv\_payout\_currency | 通貨コード（例：USD） |
| af\_cost\_value | adv\_payout\_amount | コスト値 |

<div data-zendesk-anchors="creating-the-attribution-link=%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF%E3%81%AE%E4%BD%9C%E6%88%90 01JFT1EB6KZE1D6C9HMXQ5A841=%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF%E3%81%AE%E4%BD%9C%E6%88%90 global-postbacks-for-installs-and-inapp-events=%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%81%A8%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%81%AE%E3%82%B0%E3%83%AD%E3%83%BC%E3%83%90%E3%83%AB%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF 01JFT1EB6PH56T619J1197TAK2=%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%81%A8%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%81%AE%E3%82%B0%E3%83%AD%E3%83%BC%E3%83%90%E3%83%AB%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF finalizing-your-registration=%E7%99%BB%E9%8C%B2%E3%81%AE%E5%AE%8C%E4%BA%86 01JFT1EB70G5V9EBMD4XMAR3GF=%E7%99%BB%E9%8C%B2%E3%81%AE%E5%AE%8C%E4%BA%86 mapping-of-appsflyer-parameters-and-hubscale-macros=appsflyer%E3%81%AE%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF%E3%81%A8hubscale%E3%81%AE%E3%83%9E%E3%82%AF%E3%83%AD%E3%81%AE%E5%AF%BE%E5%BF%9C 01JFT1EB71F36JD4QNB8KHKZRX=appsflyer%E3%81%AE%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF%E3%81%A8hubscale%E3%81%AE%E3%83%9E%E3%82%AF%E3%83%AD%E3%81%AE%E5%AF%BE%E5%BF%9C" />
