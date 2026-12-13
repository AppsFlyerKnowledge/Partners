---
title: SKAN連携ガイド ｜ アドネットワーク向け
metadata:
  keywords:
    - Ad Networks
    - Partners
    - SKAD
    - SKAdNetwork (SKAN)
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-gil-or
    - SKAdNetwork (SKAN)
    - Ad Networks
  created_at: '2020-08-03T08:56:14Z'
  edited_at: '2026-11-12T12:04:01Z'
  id: 360011502657
  locale: ja
  section: End-user privacy
  section_id: 6551186412689
  url: https://support.appsflyer.com/hc/ja/articles/360011502657
---
> **概要**：アドネットワークがAppsFlyerのSKAdNetwork（SKAN）ソリューションと連携することで、自社が獲得したトラフィックのアトリビューションと、キャンペーンの最適化が可能になります。

<div id="appsflyer-offering-for-ad-networks" />

## AppsFlyerがアドネットワークに提供する機能とメリット

**広告主向けのAppsFlyer SKANソリューションの詳細は、以下を参照してください。**

<Anchor target="_blank" href="/marketers/ja/docs/skadnetwork-skan-solution-guide">SKANソリューションガイド ｜</Anchor> <Anchor target="_blank" href="/marketers/ja/docs/skadnetwork-skan-overview-dashboard-by-appsflyer">SKANダッシュボード</Anchor>

* **キャンペーンによるコンバージョンを自社にアトリビューションする：**
  * AppsFlyerと連携すると、広告主に代わって実施したキャンペーンから生じたインストール、アプリ内イベント、収益が、すべて自社のアドネットワークにアトリビューションされます。
  * 連携していない場合、インストール、アプリ内イベント、収益はアドネットワークにアトリビューションされず、オーガニックとして扱われます。
* **キャンペーンの最適化：**
  * ポストバックに含まれるコンバージョン値は、エンコードされています。
  * AppsFlyerは各ポストバックのコンバージョン値をデコードするため、アドネットワークはアプリごとのデコード結果に基づいてキャンペーンを最適化できます。
* **広告主ごとの直接連携が不要：** SKANポストバックはアドネットワークにのみ送信されるため、広告主は以下のいずれかの方法でデータを取得します。
  * 各アドネットワークと個別に連携する。この方法では、アドネットワーク側も広告主側も、連携先が増えるにつれて対応の負担が大きくなります。
  * AppsFlyerとの連携に一本化する。広告主とアドネットワークの双方が、連携先の増加に対応しやすくなります。
* **AppsFlyer上でSKAN対応をアピールする：**
  * SKAN連携を完了したアドネットワークは認定を受け、AppsFlyer管理画面でSKAN対応パートナーとして表示されます。
  * これにより、広告主は、このアトリビューションモデルによる決定論的な計測に対応したアドネットワークであることを確認できます。

<div id="skan-data-flow" />

## SKANデータの流れ

<Image align="center" alt="5754_Postback_flow_for_SKAD__1_.png" src="https://files.readme.io/dff0fb00721802f59d199ae6a69f9ea7484bc0ef038c669904aa1a7c2b97dfc8-12574373654161.png" />

SKANポストバックの全体の流れは、以下のとおりです。

1. **iOS**が、アトリビューション先のアドネットワークにSKANポストバックを送信します。
2. **アドネットワーク**は、次のいずれかの処理を行います。
   * **情報を追加して転送：** SKANポストバックに、アドネットワークのキャンペーンID／ソース識別子、キャンペーン名、iOSデバイスのIPアドレスを追加します。
   * **リダイレクト：** ポストバックと、アドネットワークが追加したキャンペーンデータをAppsFlyerに送信するよう、iOSデバイスにリダイレクトを指示します。
3. **AppsFlyer**が、ポストバックを検証してデコードします。その後、デコード結果と追加情報を含むポストバックをアドネットワークに送信します。同時に、広告主にもデータを共有します。

<div id="main-integration-parts" />

## 連携の主な構成

AppsFlyerとアドネットワークのSKAN連携は、主に以下の2つで構成されます。この記事でそれぞれ説明します。

* アドネットワークからAppsFlyerへのSKANデータの送信
* AppsFlyerが情報を追加してデコードしたデータを、アドネットワークがポストバックで受信

<div id="send-data-to-appsflyer" />

## AppsFlyerにデータを送信する

アドネットワークはデバイスからSKANポストバックを受信した後、以下のいずれかの方法でAppsFlyerに転送します。

* 情報を追加して転送（POST）
* リダイレクト（HTTP 307リダイレクト）

SKANポストバックを受信すると、AppsFlyerは以下の処理を行います。

* ポストバックの検証：重複していないことを確認します。
* コンバージョン値のデコード：アトリビューションされたインストール／アプリ内イベントのレコードを生成します。
* デコードしたポストバックをアドネットワークに送信します。
* 管理画面やレポートを通じて、広告主にアトリビューションデータを提供します。

<div id="enrich-and-forward" />

<Accordion title="情報を追加して転送（Enrich and forward）">

この方法では、アドネットワークが、デバイスから受信した各ポストバックをAppsFlyerに転送します。

**アドネットワーク側では、以下の処理を行います。**

* iOSデバイスからポストバックを受信します。
* ［必須］次の情報をポストバックに追加します。
  * アドネットワークのキャンペーンIDとキャンペーン名
  * iOSデバイスから送信されたポストバックのタイムスタンプ
* ［任意］次の情報をポストバックに追加します。
  * デバイスから受信したIPアドレス。主に地域情報の特定に必要です。
  * 広告セットのIDと名前
  * 広告のIDと名前
  * アドネットワーク名
  * 国コード
  * 広告掲載元アプリのID
  * クリエイティブ
  * チャネル
* AppsFlyerにポストバックを送信します。
* **注意：** AppsFlyerにポストバックを送信する前に、送信する内容を使用してAppleの<Anchor target="_blank" href="https://developer.apple.com/documentation/storekit/SKAdnetwork/verifying_an_install-validation_postback">アトリビューション署名</Anchor>を検証し、意図せずデータを破損していないことを確認してください。

<div id="skan-enriched-postback-protocol" />

#### 情報を追加したSKANポストバックのプロトコル

| エンドポイント | `https://skadpostbacks.appsflyer.com/api/postbacks` |
| --- | --- |
| HTTPメソッド | POST |
| 受け付けるContent-Type | `application/json` |
| レスポンスコード | 200 OK：受信したポストバックの形式が有効です。<br /><br />400 Bad request：JSONの形式が不正、JSONが空、または必須フィールドが不足しています。 |

<div id="skan-enriched-postback-json-parameters" />

#### 情報を追加したSKANポストバックのJSONパラメータ

| パラメータ | 形式 | 説明 | データソース |
| --- | --- | --- | --- |
| version | 文字列 | SKAdNetworkのバージョン。<br /><br />例：`"version":"2.0"` | SKANポストバック |
| ad-network-id | 文字列 | アドネットワークID。<br /><br />例：`"ad-network-id":" abc123defg.SKAdnetwork"` | SKANポストバック |
| ad-network-name | 文字列 | <ul><li>アドネットワーク名。</li><li>例：`ad_network_name=your_network`</li></ul> | アドネットワーク |
| ad-network-country-code | 文字列 | <ul><li>アドネットワークが判定したユーザーの地域情報。</li><li><Anchor target="_blank" href="https://www.iso.org/iso-3166-country-codes.html">ISO 3166（alpha-2）</Anchor>のコードを指定してください。</li><li>例：CN、ZA</li><li>アドネットワークでは、キャンペーンの配信対象地域に基づいて地域情報を判定することがよくあります。</li><li>AppsFlyerは、この国コードを使用して、レポートや管理画面の地域関連フィールドに値を設定します。</li></ul> | アドネットワーク |
| campaign-id | 整数 | <ul><li>SKAN 3以前のみ。</li><li>SKAdNetworkのキャンペーンID。</li><li>例：`"campaign-id":23`</li></ul> | SKANポストバック |
| transaction-id | 文字列 | SKAdNetworkポストバックのトランザクションID。 | SKANポストバック |
| app-id | 整数 | <ul><li>AppsFlyerに表示される対象アプリのID。必ず接頭辞idが付きます。</li><li>例：`app_id=id123456789`</li></ul> | SKANポストバック |
| attribution-signature | 文字列 | アトリビューション署名。 | SKANポストバック |
| redownload | ブール値 | redownload = trueは、ユーザーがApp Storeからアプリを再ダウンロードしたことを示します。 | SKANポストバック |
| source-app-id | 整数 | <ul><li>広告掲載元アプリのID（パブリッシャー）。</li><li>SKAN 4では、ティア3の最初のポストバックでのみ取得できます。 [Appleのドキュメント](https://developer.apple.com/documentation/storekit/skadnetwork/receiving_postbacks_in_multiple_conversion_windows)を参照してください。</li></ul> | SKANポストバック |
| conversion-value | 整数 | AppsFlyer SDKが、広告主の設定に従ってコンバージョン値を設定します。<br /><br />**注意**<ul><li>iOSのプライバシー保護のしきい値により、このパラメータがポストバックに含まれず、値がNullになる場合があります。</li><li>Nullと0では、意味が異なります。<ul><li>Null：iOSがコンバージョン値を開示しなかったことを示します。</li><li>0：ユーザーはアプリをインストールしましたが、計測対象の行動は行っていません。</li></ul></li></ul> | SKANポストバック |
| ad-network-campaign-id | 文字列 | アドネットワーク、広告主、AppsFlyerの間でキャンペーンを共通のIDで識別できるよう、自社のcampaign-idを指定する必要があります。 | アドネットワーク |
| ad-network-campaign-name | 文字列 | アドネットワークのキャンペーンIDに対応するキャンペーン名。この名前が管理画面やレポートに表示されます。 | アドネットワーク |
| ad-network-adset-id | 文字列 | アドネットワークの広告セットID。 | アドネットワーク |
| ad-network-adset-name | 文字列 | アドネットワークの広告セット名。 | アドネットワーク |
| ad-network-ad-name | 文字列 | アドネットワークの広告名。 | アドネットワーク |
| ad-network-ad-id | 文字列 | アドネットワークの広告ID。 | アドネットワーク |
| ip | 文字列 | <ul><li>ポストバックを送信したデバイスのIPアドレス。</li><li>IPv4とIPv6に対応しています。</li><li>例：`"ip":"198.51.100.1"`</li></ul> | アドネットワーク |
| timestamp | 文字列 | <ul><li>アドネットワークがSKANポストバックを受信した時刻。 10桁のUNIXエポックタイムスタンプ。［任意］13桁のエポックタイムスタンプも使用できます。</li><li>例：2020年8月4日07:25（UTC）は、`"timestamp": "1596525944"`に相当します。</li></ul> | アドネットワーク |
| fidelity-type | 整数 | <ul><li>アトリビューションに影響する<Anchor target="_blank" href="https://developer.apple.com/documentation/storekit/SKAdnetwork/receiving_ad_attributions">広告の表示方式</Anchor>を区別します。以下のように、0と1で示されます。<ul><li>ビュースルー広告（0）</li><li>StoreKitで表示される広告（1）</li></ul></li><li>SKAN V2.2以降で必須のフィールドです。</li></ul> | SKANポストバック（V2.2以降） |
| did-win | ブール値 | <ul><li>インストールへの[貢献が認められたキャンペーンと、アトリビューション先に選ばれたキャンペーン](https://developer.apple.com/documentation/storekit/SKAdnetwork/SKAdnetwork_release_notes/SKAdnetwork_version_3_0_release_notes)を区別します。</li><li>trueの場合、そのキャンペーンがインストールのアトリビューション先です。</li><li>falseの場合、そのキャンペーンはインストールへの貢献が認められたキャンペーンです。</li></ul> | SKANポストバック（V3.0以降） |
| ad-network-source-app-id | 文字列 | 広告を掲載するアプリに対応する*パブリッシャーID*を指定してください。通常は、Appleが生成したIDではなく、アドネットワークがパブリッシャーに割り当てたIDです。 | アドネットワーク |
| postback-sequence-index | 整数 | <ul><li>SKAN 4以降のみ。</li><li>SKANウィンドウの順序を示す番号です。値は`0`、`1`、`2`のいずれかです。</li></ul> | SKAN 4.0ポストバック（iOS 16.2） |
| coarse-conversion-value | 文字列 | <ul><li>SKAN 4以降のみ。</li><li>値は`low`、`medium`、`high`のいずれかです。</li><li>最初のポストバックでは、ティア1でのみ取得できます。 2回目と3回目のポストバックでは、ティア1-3で取得できます。 [Appleのドキュメント](https://developer.apple.com/documentation/storekit/skadnetwork/receiving_postbacks_in_multiple_conversion_windows)を参照してください。</li></ul> | SKAN 4.0ポストバック（iOS 16.2） |
| source-identifier | 文字列 | <ul><li>SKAN 4以降のみ。</li><li>`campaign-id`に代わるパラメータです。</li><li>値は最大4桁です。</li><li>最初のポストバックでは、ティア2-3で最大4桁、ティア0-1で2桁の値を取得できます。 2回目と3回目のポストバックでは、ティア1-3で2桁の値を取得できます。ティア0では、ポストバックはありません。 [Appleのドキュメント](https://developer.apple.com/documentation/storekit/skadnetwork/receiving_postbacks_in_multiple_conversion_windows)を参照してください。</li></ul> | SKAN 4.0ポストバック（iOS 16.2） |
| source-domain | 文字列 | <ul><li>SKAN 4以降のみ。</li><li>アトリビューション対象となるWeb広告の配信元を示します。例：`example.com`</li><li>Web広告の場合のみ、ティア3の最初のポストバックで取得できます。 [Appleのドキュメント](https://developer.apple.com/documentation/storekit/skadnetwork/receiving_postbacks_in_multiple_conversion_windows)を参照してください。</li></ul> | SKAN 4.0ポストバック（iOS 16.2） |
| creative | 文字列 | <ul><li>SKAN 4以降のみ対象。</li><li>キャンペーンをより細かく分類するため、source\_identifierの追加の桁を使用している場合に取得できます。</li></ul> | アドネットワーク |
| channel | 文字列 | <ul><li>SKAN 4以降のみ対象。</li><li>キャンペーンをより細かく分類するため、source\_identifierの追加の桁を使用している場合に取得できます。</li></ul> | アドネットワーク |

<div id="curl-exampleenriched-skan-3-postback" />

#### **curlの例 ｜ 情報を追加したSKAN 3ポストバック**

```bash
curl --location --request POST 'https://skadpostbacks.appsflyer.com/api/postbacks?app_id=id888707074' \
  --header 'Content-type: application/json' \
  --data-raw '{
      "version":"3.0",
      "app-id": 888707086,
      "ip": "192.0.2.0",
      "ad-network-campaign-name": "skadnetwork_abc_campaign",
      "source-app-id": 888707074,
      "ad-network-id": "abcabcabc.skadnetwork",
      "transaction-id": "68eb3d91-15f5-44ee-9267-25c7655c20b6",
      "redownload": false,
      "attribution-signature": "MDYCGQCsQ4y8d4BlYU9b8Qb9BPWPi+ixk/OiRysCGQDZZ8fpJnuqs9my8iSQVbJO/oU1AXUROYU=",
      "timestamp": "1596525944",
      "ad-network-campaign-id": "222222",
      "conversion-value": 63,
      "campaign-id": 99
  }'
```

<div id="curl-exampleenriched-skan-4-postback-with-fine-conversion-values" />

#### **curlの例 ｜ 細かいコンバージョン値を含む、情報を追加したSKAN 4ポストバック**

```bash
curl --location --request POST 'https://skadpostbacks.appsflyer.com/api/postbacks?app_id=id888707074' \
  --header 'Content-type: application/json' \
  --data-raw '{
      "version": "4.0"
      "ad-network-id": "example123.skadnetwork",
      "ad-network-campaign-name": "skadnetwork_abc_campaign",
      "ad-network-campaign-id": "222222",
      "source-identifer": "5239",
      "app-id": 525463029,
      "transaction-id": "6aafb7a5-0170-41b5-bbe4-fe71dedf1e30",
      "redownload": false,
      "source-app-id": 1234567891,
      "fidelity-type": 1, 
      "did-win": true,
      "conversion-value": 63
      "postback-sequence-index": 0
      "attribution-signature": "MEUCIGRmSMrqedNu6uaHyhVcifs118R5z/AB6cvRaKrRRHWRAiEAv96ne3dKQ5kJpbsfk4eYiePmrZUU6sQmo+7zfP/1Bxo="
  }'
```

<div id="curl-exampleenriched-skan-4-postback-with-coarse-conversion-values" />

#### **curlの例 ｜ 粗いコンバージョン値を含む、情報を追加したSKAN 4ポストバック**

```bash
curl --location --request POST 'https://skadpostbacks.appsflyer.com/api/postbacks?app_id=id888707074' \
  --header 'Content-type: application/json' \
  --data-raw '{
      "version": "4.0"
      "ad-network-id": "example123.skadnetwork",
      "ad-network-campaign-name": "skadnetwork_abc_campaign",
      "ad-network-campaign-id": "222222",
      "source-identifer": "39",
      "app-id": 525463029,
      "transaction-id": "6aafb7a5-0170-41b5-bbe4-fe71dedf1e31",
      "redownload": false,
      "source-app-id": 1234567891,
      "fidelity-type": 1, 
      "did-win": true,
      "coarse-conversion-value": "high"
      "postback-sequence-index": 0
      "attribution-signature": "MEUCIQD4rX6eh38qEhuUKHdap345UbmlzA7KEZ1bhWZuYM8MJwIgMnyiiZe6heabDkGwOaKBYrUXQhKtF3P/ERHqkR/XpuA="
  }'
```

</Accordion>

<div id="redirect" />

<Accordion title="リダイレクト">

<Image align="center" alt="Redirect_us-en__2_.png" src="https://files.readme.io/17d4a668cde784a2f823e702e04fc75a2bbbdb483e44d9d10edfad03d865bbb7-360012352758.png" />

この方法では、アドネットワークがデバイスにHTTPリダイレクト（307）を返し、AppsFlyerにポストバックを直接送信するよう指示します。

リダイレクト方式には、以下の利点があります。

* **広告主からの信頼の向上：** MMPは広告主に代わって計測を行います。 AppsFlyerがポストバックを直接受信することで、広告主は転送の途中でポストバックが改変されていないと確信できます。
* **アドネットワーク側での処理が不要：** アドネットワークはデバイスにリダイレクトを返すため、ポストバックを処理する必要がなくなります。一方、情報を追加して転送する方式では、アドネットワークがポストバックを受信し、パラメータを追加してからAppsFlyerに転送する必要があります。

<div id="implementation" />

#### **実装方法**

1. ポストバックの転送先を[https://skadredirect.appsflyer.com/api/redirects](https://skadredirect.appsflyer.com/api/redirects)とするHTTP 307レスポンスを返すよう、サーバーを設定してください。
2. 以下の表に記載されたクエリパラメータを使用して、キャンペーンの詳細を追加します。キャンペーンの詳細は、必須情報として送信してください。キャンペーンの詳細があれば、SKANデータにコストなどのキャンペーン情報を追加でき、広告主はキャンペーンを効果的に最適化できます。

**リダイレクトURLの例**

```http
https://skadredirect.appsflyer.com/api/redirects?
  &ad-network-campaign-id=243232&ad-network-campaign-name=yarg_campaign_name
  &ad-network-adset-name=dsdsa&creative=examplecreative&channel=channelexample
```

<div id="query-params-for-campaign-details-not-mandatory" />

#### キャンペーンの詳細を指定するクエリパラメータ（任意）

| クエリパラメータ | 説明 |
| --- | --- |
| ad-network-name | <ul><li>アドネットワーク名。</li><li>例：`ad_network_name=your_network`</li></ul> |
| ad-network-campaign-id | キャンペーンID |
| ad-network-campaign-name | キャンペーン名 |
| ad-network-adset-id | 広告セットID |
| ad-network-adset-name | 広告セット名 |
| ad-network-ad-id | 広告ID |
| ad-network-ad-name | 広告名 |
| ad-network-country-code | <ul><li>アドネットワークが判定したユーザーの地域情報。</li><li><Anchor target="_blank" href="https://www.iso.org/iso-3166-country-codes.html">ISO 3166（alpha-2）</Anchor>のコードを指定してください。</li><li>例：CN、ZA</li><li>アドネットワークでは、キャンペーンの配信対象地域に基づいて地域情報を判定することがよくあります。</li><li>AppsFlyerは、この国コードを使用して、レポートや管理画面の地域関連フィールドに値を設定します。</li></ul> |
| ad-network-source-app-id | 広告を掲載するアプリに対応する*パブリッシャーID*を指定してください。通常は、Appleが生成したIDではなく、アドネットワークがパブリッシャーに割り当てたIDです。 |
| ip | <ul><li>ポストバックを送信したデバイスのIPアドレス。</li><li>IPv4とIPv6に対応しています。</li><li>例：`"ip":"198.51.100.1"`</li></ul> |
| timestamp | <ul><li>アドネットワークがSKANポストバックを受信した時刻。 10桁のUNIXエポックタイムスタンプ。［任意］13桁のエポックタイムスタンプも使用できます。</li><li>例：2020年8月4日07:25（UTC）は、`"timestamp": "1596525944"`に相当します。</li></ul> |
| creative | <ul><li>SKAN 4以降のみ対象。</li><li>キャンペーンをより細かく分類するため、source\_identifierの追加の桁を使用している場合に取得できます。</li></ul> |
| channel | <ul><li>SKAN 4以降のみ対象。</li><li>キャンペーンをより細かく分類するため、source\_identifierの追加の桁を使用している場合に取得できます。</li></ul> |

</Accordion>

<div id="receive-data-from-appsflyer" />

## AppsFlyerからデータを受信する

最初のポストバックを受信する前に、以下を確認してください。

* アドネットワークは、ポストバックのエンドポイントとテンプレートを定義する必要があります。<Anchor target="_blank" href="https://af-static-content.s3.eu-west-1.amazonaws.com/marketplace/static/logo/Help_GIF_Final-min.gif">Partner Assistantウィジェット</Anchor>からAppsFlyerの担当者（PDM）に連絡し、設定が完了していることを確認してください。
* AppsFlyerは、既存のポストバックと同じ仕組みでSKANポストバックを送信します。

<div id="principles" />

<Accordion title="基本方針">

* アドネットワークからAppsFlyerに送信されたポストバック1件に対し、AppsFlyerは以下を送信します。
  * インストールポストバック1件。再ダウンロードかどうかは、redownloadパラメータで示されます。
  * アプリ内イベントポストバック0件～複数件。件数は、コンバージョン値のデコード結果によって異なります。[テスト用ポストバック](/docs/skan-integration-guide-for-ad-networks#simulated-postbacks)を参照してください。
* ポストバックを取り込む際は、同じインストールやイベントが、AppsFlyerの複数のアトリビューションソリューションで計測される場合があることに注意してください。 *attribution\_source*パラメータで、ポストバックの種類を区別してください。

</Accordion>

<div id="postback-macros-available-to-ad-network-partners" />

<Accordion title="アドネットワークパートナーが使用できるポストバックマクロ">

<table><thead><tr><th>ポストバックマクロ（名前）</th><th>説明</th><th>形式と例</th><th>アプリ内イベントのみ対象</th></tr></thead><tbody><tr><td>site_id</td><td>広告を掲載するアプリ（広告掲載元アプリのID）。</td><td>文字列：876534</td><td> </td></tr><tr><td>install_time</td><td> <em>updateConversion</em>ウィンドウに基づき、AppsFlyerが推定します。 10桁のUNIXエポックタイムスタンプ、または日時を読み取れる形式のタイムスタンプで提供されます。</td><td><ul><li>文字列：1596119460 </li><li>2020年7月30日14:31（UTC）に相当します。</li></ul></td><td> </td></tr><tr><td>skadnetwork_ad_network_time</td><td>アドネットワークがiOSデバイスからポストバックを受信した時刻。アドネットワークから報告されます。 10桁のUNIXエポックタイムスタンプ、または日時を読み取れる形式のタイムスタンプで提供されます。</td><td><ul><li>文字列：1596119460 </li><li>2020年7月30日14:31（UTC）に相当します。</li></ul></td><td> </td></tr><tr><td> <br/>skadnetwork_received_time</td><td>AppsFlyerがアドネットワークからポストバックを受信した時刻。 10桁のUNIXエポックタイムスタンプ、または日時を読み取れる形式のタイムスタンプで提供されます。</td><td><ul><li>文字列：1596119460 </li><li>2020年7月30日14:31（UTC）に相当します。</li></ul></td><td> </td></tr><tr><td>event_name</td><td><p>イベント名 </p><ul><li>af_skadnetwork_revenue</li><li>af_login</li><li>af_skadnetwork_revenue</li><li>または広告主が設定した名前。 </li></ul></td><td><p>文字列：af_skadnetwork_revenue、abc123</p></td><td>はい</td></tr><tr><td>revenue</td><td>指定された通貨コードで表した収益額。</td><td>数値：5、20、0.4</td><td>はい</td></tr><tr><td>currency</td><td>広告主が設定したアプリ固有の通貨コード。</td><td>文字列：EUR、USD、ZAR</td><td>はい</td></tr><tr><td>attribution_source</td><td><p>アトリビューションデータのソース：</p><p>SKAdNetwork：SKAdNetwork</p></td><td>文字列：SKAdNetwork</td><td> </td></tr><tr><td>app_id</td><td>アプリID（広告主のアプリ）。</td><td>文字列：ID123456790</td><td> </td></tr><tr><td>country</td><td>アドネットワークが判定したインストールの地域（国）。</td><td>文字列：US、UK、ZA </td><td> </td></tr><tr><td>campaign</td><td>アドネットワークからのポストバックで送信されたa<em>d-network-campaign-name</em>を使用して設定されるキャンペーン名。</td><td>文字列：UA_US_23+</td><td> </td></tr><tr><td>campaign_id</td><td>アドネットワークからのポストバックで送信された<em>ad network-campaign-id</em>を使用して設定される、アドネットワークのキャンペーンID。<strong>注意</strong>：SKAN 4では、この値は常にnullです。</td><td>文字列：3456745</td><td> </td></tr><tr><td>redownload</td><td><p>設定される値：true、false</p><p>redownload = trueは、ユーザーがApp Storeからアプリを再ダウンロードしたことを示します。</p></td><td>ブール値：true、false</td><td> </td></tr><tr><td><p>skadnetwork_ambiguous_event</p><p>（SKAN 4以降では廃止）</p></td><td><p>広告主が管理画面でSKANの設定を変更してから、最初の72時間以内に受信したイベント。 SKANにはさまざまなタイマーがあるため、AppsFlyerはイベントを正確にマッピングできません。</p><ul><li>SKAN 4以降では使用できません。</li></ul></td><td>ブール値：true、false</td><td> </td></tr><tr><td>skadnetwork_campaign_id</td><td>元のSKANポストバックで提供されたSKANキャンペーンID。</td><td>56, 23</td><td> </td></tr><tr><td>af_skadnetwork_nonce</td><td>パートナーがポストバックの重複を識別するための、一意のランダムな識別子。</td><td> </td><td> </td></tr><tr><td>event_id</td><td>アドネットワーク側のイベント名／ID。</td><td> </td><td>はい</td></tr><tr><td>transaction_id</td><td><p>SKANポストバックのトランザクションID。</p><p><strong>注意</strong>：transaction_idをパートナーに共有するには、広告主による明示的な許可が必要です。<a href="/marketers/ja/docs/set-up-an-integrated-partner#integration-tab" target="_blank"><strong>連携</strong></a>タブで許可するよう、広告主に依頼してください。</p></td><td> </td><td> </td></tr><tr><td>ad_network_adset_id</td><td>アドネットワークがiOSポストバックに追加する値。</td><td>文字列</td><td> </td></tr><tr><td>ad_network_adset_name</td><td>アドネットワークがiOSポストバックに追加する値。</td><td>文字列</td><td> </td></tr><tr><td>ad_network_ad_name</td><td>アドネットワークがiOSポストバックに追加する値。</td><td>文字列</td><td> </td></tr><tr><td>ad_network_ad_id</td><td>アドネットワークがiOSポストバックに追加する値。</td><td>文字列</td><td> </td></tr><tr><td>SKAN_min_event_counter</td><td>注意事項（1）を参照。</td><td>整数</td><td>はい</td></tr><tr><td>SKAN_max_event_counter</td><td>注意事項（1）を参照。</td><td>整数</td><td>はい</td></tr><tr><td>SKAN_min_time_post-install</td><td>注意事項（2）を参照。</td><td>整数</td><td>はい</td></tr><tr><td>SKAN_max_time_post-install</td><td>注意事項（2）を参照。</td><td>整数</td><td>はい</td></tr><tr><td>SKAN_min_event_revenue</td><td>注意事項（3）を参照。</td><td>実数</td><td>はい</td></tr><tr><td>SKAN_max_event_revenue</td><td>注意事項（3）を参照。</td><td>実数 </td><td>はい</td></tr><tr><td>fidelity-type</td><td><p>アトリビューションに影響する<a href="https://developer.apple.com/documentation/storekit/SKAdnetwork/receiving_ad_attributions" target="_blank">広告の表示方式</a>を区別します。以下のように、0と1で示されます。 </p><ul><li>ビュースルー広告（0）</li><li>StoreKitで表示される広告（1）</li></ul></td><td>整数</td><td> </td></tr><tr><td>skad_af_attribution_flag</td><td> <a href="/marketers/ja/docs/single-source-of-truth-ssot-guide-for-ios-attribution#アトリビューションフラグのフィールド" target="_blank">SSOT（Single Source of Truth）の仕組み</a>によって、ユーザーがAppsFlyerでアトリビューションされたかどうかを示します。 </td><td>ブール値</td><td> </td></tr><tr><td>skad_postback_sequence_index</td><td><ul><li>SKANウィンドウを示す値です。<code>0</code>、<code>1</code>、<code>2</code>のいずれかです。</li><li>SKAN 3では、値は<code>0</code>です。 </li></ul></td><td>整数</td><td> </td></tr><tr><td>skad_coarse_conversion_value</td><td><ul><li>値は<code>low</code>、<code>medium</code>、<code>high</code>のいずれかです。</li><li>SKAN 3では、値は<code>null</code>です。</li></ul></td><td>文字列</td><td> </td></tr><tr><td>skad_source_identifier</td><td><ul><li>値は最大4桁です。</li><li>SKAN 3では、値は<code>null</code>です。 </li></ul></td><td>文字列</td><td> </td></tr><tr><td>skad_source_domain</td><td><ul><li>アトリビューション対象となるWeb広告の配信元を示します。</li><li>SKAN 3では、値は<code>null</code>です。</li></ul></td><td>文字列</td><td> </td></tr><tr><td>ad_network_creative</td><td><ul><li>アドネットワークから受信した追加情報に基づく値です。</li><li>SKAN 3では、値は<code>null</code>です。</li></ul></td><td>文字列</td><td> </td></tr><tr><td>ad_network_channel</td><td><ul><li>SKAN 4以降のみ対象。</li><li>キャンペーンをより細かく分類するため、<span>source_identifier</span>の追加の桁を使用している場合に取得できます。</li></ul></td><td>文字列</td><td> </td></tr><tr><td colspan="4"><p>注意事項：</p><ol><li> <strong>イベントの発生回数</strong>：イベントの発生回数は、次の式で算出します。<br/><code>[round up (SKAN_min_event_counter+SKAN_max_event_counter) / 2]</code><br/>注意：計算結果は、小数点以下を切り上げて整数にする必要があります。</li></ol><ul><li>例：<ul><li>A. min=0、max=1の場合、イベントの発生回数は1です。</li><li>B. min=0、max =10の場合、イベントの発生回数は5です。</li></ul></li><li> <strong>インストール時刻の算出</strong>：カスタムコンバージョンを実装している広告主については、AppsFlyerは「ポストバックの到着時刻 - 48h - average (min_time_post_install + max_time_post_install)」でインストール時刻を算出します。アドネットワーク側で、これらのマクロを使用する必要はありません。  </li><li> <strong>収益の算出</strong>：AppsFlyerは、最小値と最大値の平均を求めてイベントの収益を算出します。アドネットワーク側で、これらのマクロを使用する必要はありません。 </li></ul></td></tr></tbody></table>

</Accordion>

<div id="skan-postback-examples" />

<Accordion title="SKANポストバックの例">

**AppsFlyerから送信されるインストールのSKANポストバックの例**

```http
http://YourCompanyDomain.com/event?site_id=(publisher-id)&install_time=(timestamp)
  &skan_ad_network_time=(timestamp)
  &skan_af_received_time=(timestamp)
  &attribution_source=skadnetwork
  &app_id=(id123456789)&country=(ZA)&campaign=(campaign-name)
  &campaign_id=(campaign-id)&SKAN_ambiguous_event=(boolean)
&redownload=(boolean)
&af_SKAN_nonce=(uuid)
```

**AppsFlyerから送信されるアプリ内イベントのSKANポストバックの例**

```http
http://YourCompanyDomain.com/event?site_id=(publisher-id)&install_time=(timestamp)
  &skan_ad_network_time=(timestamp)
  &skan_af_received_time=(timestamp)&revenue=(value)
  &currency=(code)&event_name=(event-name)&attribution_source=skadnetwork
  &app_id=(id123456789)&country=(ZA)&campaign=(campaign-name)
  &campaign_id=(campaign-id)&SKAN_ambiguous_event=(boolean)
&redownload=(boolean)
&af_SKAN_nonce=(uuid)
```

</Accordion>

<div id="integration-testing" />

## 連携テスト

AppsFlyerとの連携を検証するには、次のいずれか、または両方の方法を使用します。

* 実際のSKANポストバック：アドネットワークが受信した実際のSKANトラフィックを使用します。
* テスト用ポストバック：AppsFlyerのテストアプリを使用します。

**iOSデバイスから実際のSKANポストバックを受信するには、アドネットワーク側で以下の対応を行います。**

* <Anchor target="_blank" href="https://developer.apple.com/documentation/storekit/SKAdnetwork/registering_an_ad_network">Appleに登録する</Anchor>
* <Anchor target="_blank" href="https://developer.apple.com/documentation/storekit/skadnetwork/generating_the_signature_to_validate_storekit-rendered_ads">SKAdNetworkの署名で広告に署名します</Anchor>。
* パブリッシャーのアプリ：<Anchor target="_blank" href="https://developer.apple.com/documentation/storekit/skadnetwork/configuring_a_source_app">info.plistファイルにネットワークIDを追加</Anchor>し、<Anchor target="_blank" href="https://developer.apple.com/documentation/storekit/SKAdnetwork/generating_the_signature_to_validate_an_installation">広告のインプレッション時にloadProduct関数を呼び出します</Anchor>。
* 広告対象のアプリ：最新のAppsFlyer <Anchor target="_blank" href="/marketers/ja/docs/sdk-integration-overview">iOS SDK</Anchor>を使用します。 V6.0.3より前のバージョンには対応していません。

**テスト用ポストバックを受信するには：**

* <Anchor target="_blank" href="https://af-static-content.s3.eu-west-1.amazonaws.com/marketplace/static/logo/Help_GIF_Final-min.gif">Partner Assistantウィジェット</Anchor>から、テストアプリとの連携を依頼してください。
* [次のセクション](/docs/skan-integration-guide-for-ad-networks#simulated-postbacks)の一覧から、対象のアプリIDを指定してください。

<div id="real-environment" />

<Accordion title="本番環境">

この方法では、アドネットワークが、本番アプリの実際のSKANポストバックをAppsFlyerに送信します。

<div id="testing-integration" />

#### 連携テストの手順

| 担当 | 対応内容 |
| --- | --- |
| アドネットワーク | Appleから付与されたSKANネットワークIDを、AppsFlyerの担当者（PDM）に伝えるか、<Anchor target="_blank" href="https://af-static-content.s3.eu-west-1.amazonaws.com/marketplace/static/logo/Help_GIF_Final-min.gif">Partner Assistantウィジェット</Anchor>から連絡してください。 |
| アドネットワークとAppsFlyer | ポストバック連携の検証に使用する共通の顧客を、双方で合意のうえ決めます。対象の顧客は、最新のAppsFlyer SDKを実装している必要があります。 |
| アドネットワーク | この記事で説明したいずれかの方法で、アプリのSKANポストバックをAppsFlyerに送信します。 |
| AppsFlyer | 広告主が設定したコンバージョン値のマッピングに従って、デコードしたポストバックをアドネットワークに送信します。 |

<div id="test-criteria" />

#### テストの確認項目

| 担当 | 対応内容 |
| --- | --- |
| アドネットワーク | 合意した共通の顧客について、指定した期間内に送信したSKANポストバックの件数をAppsFlyerに伝えます。 |
| AppsFlyer | 受信したポストバックの件数と、アドネットワークから報告された送信件数を照合します。 |
| AppsFlyer | 対象アプリについて、アドネットワークに送信したポストバックの件数を、以下の種類別に共有します。<ul><li>インストール／再ダウンロードのポストバック</li><li>アプリ内イベントのポストバック</li></ul>注意：確率論的モデリングによるポストバックと同じエンドポイントを使用する場合は、*attribution\_source=skadnetwork*でフィルタリングし、SKANポストバックとそれ以外のポストバックを区別してください。 |

</Accordion>

<div id="simulated-postbacks" />

<Accordion title="テスト用ポストバック">

* この方法では、以下の表に示すAppsFlyerのテストアプリを対象に、事前に用意したポストバックをアドネットワークからAppsFlyerに送信します。 AppsFlyerは、デコードしたポストバックをアドネットワークに返します。
* テストアプリごとにコンバージョン値のマッピングが異なります。詳細は表を参照してください。

| アプリID | コンバージョンの計測モード | 手順 |
| --- | --- | --- |
| <span id="id888707085"></span>id888707085 | 収益。単位は1米ドル。<br /><br />想定される結果： | <ol><li>**連携**タブで、アプリ**内イベントポストバック**を有効にします。</li><li>イベント名*af\_SKAN\_revenue*を選択し、パートナー側のイベント識別子にマッピングします。</li><li>設定を保存します。</li><li>コンバージョン値を7に設定したポストバックを送信します。</li><li>AppsFlyerは、以下を返します。<ul><li>インストールポストバック</li><li>収益額が7米ドルのaf\_SKAN\_revenueポストバック</li></ul></li></ol> |
| <span id="id888707086"></span>id888707086 | コンバージョン。以下のアプリ内イベントを使用します。<ul><li>af\_level\_complete</li><li>af\_login</li><li>af\_SKAN\_revenue</li><li>af\_register</li><li>af\_subscription</li><li>af\_custom\_event</li></ul> | <ol><li>**連携**タブで、アプリ**内イベントポストバック**を有効にします。</li><li>一覧にあるアプリ内イベントをそれぞれ選択し、パートナー側のイベント識別子にマッピングします。</li><li>設定を保存します。</li><li>コンバージョン値を63に設定したポストバックを送信します。</li><li>AppsFlyerは、以下を返します。<ul><li>インストールポストバック</li><li>af\_level\_completeのポストバック</li><li>af\_loginのポストバック</li><li>af\_SKAN\_revenueのポストバック</li><li>af\_registerのポストバック</li><li>af\_subscriptionのポストバック</li><li>af\_custom\_eventのポストバック</li></ul></li></ol> |
| <span id="id888707087"></span>id888707087 | エンゲージメント。af\_skad\_revenueイベントで計測します。 | <ol><li>**連携**タブで、アプリ**内イベントポストバック**を有効にします。</li><li>イベント名*af\_skad\_revenue*をパートナー側のイベント識別子にマッピングします。</li><li>設定を**保存**します。</li><li>コンバージョン値を3に設定したポストバックを送信します。</li><li>AppsFlyerは、以下を返します。<ul><li>インストールポストバック</li><li>af\_skad\_revenueイベントのポストバック3件</li></ul></li></ol> |

<div id="integration-steps" />

#### 連携手順

| 担当 | 対応内容 |
| --- | --- |
| アドネットワーク | Appleから付与されたSKANネットワークIDとSKANポストバックテンプレートを、<Anchor target="_blank" href="/partners/ja/docs/self-serve-integration-management-for-ad-networks">ポストバック管理画面</Anchor>で設定します。質問やサポートの依頼は、<Anchor target="_blank" href="https://af-static-content.s3.eu-west-1.amazonaws.com/marketplace/static/logo/Help_GIF_Final-min.gif">Partner Assistantウィジェット</Anchor>からお問い合わせください。 |
| アドネットワーク | <ol><li><Anchor target="_blank" href="/partners/ja/docs/turn-on-test-app-integration-for-ad-networks">テストアプリを有効にします</Anchor>。</li><li>各アプリについて、上の表の「手順」列に記載された設定を行います。</li><li>上の表にあるテストアプリを使用して、テスト用ポストバックを送信します。テスト用ポストバックを送信する際の注意事項：<ul><li>app\_idとコンバージョン値は、上の表に指定された値を設定してください。</li><li>アドネットワークではAppleの仕様に準拠した署名を生成できないため、テスト用ポストバックに署名フィールドを含める必要はありません。 AppsFlyerは、テスト用ポストバックの署名を検証しません。</li><li>アドネットワークは、POST方式またはREDIRECT方式でポストバックを送信します。</li></ul></li></ol> |
| AppsFlyer | 連携時にアドネットワークが指定したエンドポイントに、デコードしたポストバックを返します。 |

<div id="test-criteria-1" />

#### テストの確認項目

| 担当 | 対応内容 |
| --- | --- |
| AppsFlyer | ポストバックを処理し、アドネットワークにポストバックを送信します。 |
| アドネットワーク | <ul><li>アドネットワークは、変換済みのポストバックを受信してデコードします。</li><li>AppsFlyerから送信されたアプリ内イベントポストバックが、想定される処理の流れと一致することを確認します。たとえば、アプリID888707087でコンバージョン値が3の場合、アドネットワークは*af\_SKAN\_revenue*イベントのポストバックを3件受信します。</li></ul> |

</Accordion>

<div id="clarifications" />

## 補足事項

必須フィールド、追加情報、認定などについて補足します。

<div id="faq" />

<Accordion title="よくある質問">

| ポストバックに関する質問と回答 |
| --- |
| **追加情報のフィールドは必須ですか？**<br /><br />現時点では、以下の追加パラメータが1つ以上欠けていても、ポストバックは処理されます。ただし、これらの情報は次の理由で必要です。<ul><li>**アドネットワークのキャンペーンID**：コスト連携を行っている場合、コストはこのキャンペーンIDを使用して報告されます。</li><li>**アドネットワークのキャンペーン名**：多くの広告主は、キャンペーン番号ではなくキャンペーン名を使用してキャンペーンを識別します。</li><li>**IPアドレス**：地域情報の特定に必要です。</li><li>**タイムスタンプ**：インストールを正しい日付にアトリビューションするために使用します。</li></ul> |
| **キャンペーンIDとキャンペーン名は、どちらか一方だけ送信してもよいですか？**<br /><br />上の回答を参照してください。 IDと名前の両方に、同じ値を設定することも検討してください。 |
| 「***情報を追加して転送」を使用しています。*** **AppsFlyerの仕様にないキーと値のペアを追加してもよいですか？**<br /><br />はい、追加できます。アトリビューション署名が有効であれば、ポストバックは処理され、追加された情報は無視されます。 |
| **SKANポストバックと既存のポストバックでは、テンプレートは異なりますか？**<br /><br />はい。処理の流れと構造が異なります。 |
| **同じインストールについて、SKANポストバックと、確率論的モデリング／決定論的モデリングによるポストバックの両方を受信し、重複して報告されることはありますか？**<br /><br />はい。計測手法にかかわらず、インストールが自社にアトリビューションされて記録されるたびに、ポストバックが送信されます。<br /><br />*attribution\_source*を使用して、SKANポストバックを区別してください。 |
| **AppsFlyerからのポストバックを処理する必要はありますか？**<br /><br />いいえ。ただし、ポストバックで報告されるユーザーの質に基づいて、キャンペーンを最適化することを推奨します。 |
| **AppsFlyerのアトリビューションリンクを呼び出す必要がありますか？それとも、SKANペイロードと追加情報を含むポストバックを送信するだけで十分ですか？**<br /><br />SKANペイロードと追加情報を送信するだけで十分です。 |
| **AppsFlyer管理画面でSKAN連携パートナーとして認定されるには、何が必要ですか？**<ul><li>この記事に記載されているいずれかの方法で連携を完了する</li><li>アトリビューションパートナーとしてAppsFlyerを利用しているアプリのポストバックを送信する</li></ul> |
| **SKANキャンペーンIDの上限が100件であることは、どのような影響がありますか**？<br /><br />1-100の制限は、Apple側でキャンペーンに署名し、番号を割り当てる方法に関するものです。同時に使用できる一意のキャンペーンは、100件までという意味です。 AppsFlyerに送信するポストバックには、実際のキャンペーン名とIDを追加できます。つまり、ポストバックを受信した時点で使用している実際のキャンペーンIDに、SKANキャンペーンIDを対応付けられます。そのため、1つのアプリで同時に実施するキャンペーンが100件を超えなければ、AppsFlyerで計測するキャンペーン数が100件に制限されることはありません。 |

</Accordion>

<div data-zendesk-anchors="appsflyer-offering-for-ad-networks=appsflyer%E3%81%8C%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E3%81%AB%E6%8F%90%E4%BE%9B%E3%81%99%E3%82%8B%E6%A9%9F%E8%83%BD%E3%81%A8%E3%83%A1%E3%83%AA%E3%83%83%E3%83%88 h_01HDG8991Y6EWWN9KYBR9FEAJZ=appsflyer%E3%81%8C%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E3%81%AB%E6%8F%90%E4%BE%9B%E3%81%99%E3%82%8B%E6%A9%9F%E8%83%BD%E3%81%A8%E3%83%A1%E3%83%AA%E3%83%83%E3%83%88 skan-data-flow=skan%E3%83%87%E3%83%BC%E3%82%BF%E3%81%AE%E6%B5%81%E3%82%8C h_01HDG8991Y5DW0BVD674RS88F2=skan%E3%83%87%E3%83%BC%E3%82%BF%E3%81%AE%E6%B5%81%E3%82%8C main-integration-parts=%E9%80%A3%E6%90%BA%E3%81%AE%E4%B8%BB%E3%81%AA%E6%A7%8B%E6%88%90 h_01HDG8991YDTY85NK7TQ26B2Z1=%E9%80%A3%E6%90%BA%E3%81%AE%E4%B8%BB%E3%81%AA%E6%A7%8B%E6%88%90 send-data-to-appsflyer=appsflyer%E3%81%AB%E3%83%87%E3%83%BC%E3%82%BF%E3%82%92%E9%80%81%E4%BF%A1%E3%81%99%E3%82%8B h_01HDG8991YTFP2HE0Y8P8X0C20=appsflyer%E3%81%AB%E3%83%87%E3%83%BC%E3%82%BF%E3%82%92%E9%80%81%E4%BF%A1%E3%81%99%E3%82%8B h_01HDG8991YRW3TWSDARFM58FA8=enrich-and-forward skan-enriched-postback-protocol=%E6%83%85%E5%A0%B1%E3%82%92%E8%BF%BD%E5%8A%A0%E3%81%97%E3%81%9Fskan%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AE%E3%83%97%E3%83%AD%E3%83%88%E3%82%B3%E3%83%AB h_01HDG8991YAKZMSA4MAY0YTFPB=%E6%83%85%E5%A0%B1%E3%82%92%E8%BF%BD%E5%8A%A0%E3%81%97%E3%81%9Fskan%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AE%E3%83%97%E3%83%AD%E3%83%88%E3%82%B3%E3%83%AB skan-enriched-postback-json-parameters=%E6%83%85%E5%A0%B1%E3%82%92%E8%BF%BD%E5%8A%A0%E3%81%97%E3%81%9Fskan%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AEjson%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF h_01HDG8991YS91CWESZH0M7CA00=%E6%83%85%E5%A0%B1%E3%82%92%E8%BF%BD%E5%8A%A0%E3%81%97%E3%81%9Fskan%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AEjson%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF curl-example%E2%80%94enriched-skan-3-postback=curl%E3%81%AE%E4%BE%8B--%E6%83%85%E5%A0%B1%E3%82%92%E8%BF%BD%E5%8A%A0%E3%81%97%E3%81%9Fskan-3%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF h_01HDG8991YFHBQDRG4K0XA3JQ8=curl%E3%81%AE%E4%BE%8B--%E6%83%85%E5%A0%B1%E3%82%92%E8%BF%BD%E5%8A%A0%E3%81%97%E3%81%9Fskan-3%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF curl-example%E2%80%94enriched-skan-4-postback-with-fine-conversion-values=curl%E3%81%AE%E4%BE%8B--%E7%B4%B0%E3%81%8B%E3%81%84%E3%82%B3%E3%83%B3%E3%83%90%E3%83%BC%E3%82%B8%E3%83%A7%E3%83%B3%E5%80%A4%E3%82%92%E5%90%AB%E3%82%80%E6%83%85%E5%A0%B1%E3%82%92%E8%BF%BD%E5%8A%A0%E3%81%97%E3%81%9Fskan-4%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF h_01HDG8991YNVCK92TVNJHGKNG5=curl%E3%81%AE%E4%BE%8B--%E7%B4%B0%E3%81%8B%E3%81%84%E3%82%B3%E3%83%B3%E3%83%90%E3%83%BC%E3%82%B8%E3%83%A7%E3%83%B3%E5%80%A4%E3%82%92%E5%90%AB%E3%82%80%E6%83%85%E5%A0%B1%E3%82%92%E8%BF%BD%E5%8A%A0%E3%81%97%E3%81%9Fskan-4%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF curl-example%E2%80%94enriched-skan-4-postback-with-coarse-conversion-values=curl%E3%81%AE%E4%BE%8B--%E7%B2%97%E3%81%84%E3%82%B3%E3%83%B3%E3%83%90%E3%83%BC%E3%82%B8%E3%83%A7%E3%83%B3%E5%80%A4%E3%82%92%E5%90%AB%E3%82%80%E6%83%85%E5%A0%B1%E3%82%92%E8%BF%BD%E5%8A%A0%E3%81%97%E3%81%9Fskan-4%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF h_01HDG8991YXTS27V0NJ4ZXQ53T=curl%E3%81%AE%E4%BE%8B--%E7%B2%97%E3%81%84%E3%82%B3%E3%83%B3%E3%83%90%E3%83%BC%E3%82%B8%E3%83%A7%E3%83%B3%E5%80%A4%E3%82%92%E5%90%AB%E3%82%80%E6%83%85%E5%A0%B1%E3%82%92%E8%BF%BD%E5%8A%A0%E3%81%97%E3%81%9Fskan-4%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF h_01HDG8991YGHWJ9R1ZKTCFJZCA=redirect implementation=%E5%AE%9F%E8%A3%85%E6%96%B9%E6%B3%95 h_01HDG8991YBR7VWRH9079GT695=%E5%AE%9F%E8%A3%85%E6%96%B9%E6%B3%95 query-params-for-campaign-details-not-mandatory=%E3%82%AD%E3%83%A3%E3%83%B3%E3%83%9A%E3%83%BC%E3%83%B3%E3%81%AE%E8%A9%B3%E7%B4%B0%E3%82%92%E6%8C%87%E5%AE%9A%E3%81%99%E3%82%8B%E3%82%AF%E3%82%A8%E3%83%AA%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF%E4%BB%BB%E6%84%8F h_01HDG8991YQB77MMF906PCAWC2=%E3%82%AD%E3%83%A3%E3%83%B3%E3%83%9A%E3%83%BC%E3%83%B3%E3%81%AE%E8%A9%B3%E7%B4%B0%E3%82%92%E6%8C%87%E5%AE%9A%E3%81%99%E3%82%8B%E3%82%AF%E3%82%A8%E3%83%AA%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF%E4%BB%BB%E6%84%8F receive-data-from-appsflyer=appsflyer%E3%81%8B%E3%82%89%E3%83%87%E3%83%BC%E3%82%BF%E3%82%92%E5%8F%97%E4%BF%A1%E3%81%99%E3%82%8B h_01HDG8991ZNF2PKKJN3FPN6QXA=appsflyer%E3%81%8B%E3%82%89%E3%83%87%E3%83%BC%E3%82%BF%E3%82%92%E5%8F%97%E4%BF%A1%E3%81%99%E3%82%8B h_01HDG8991ZKR35WHWVX0DHC612=principles h_01HDG8991ZG9GMMY57XYZF1Q3S=postback-macros-available-to-ad-network-partners h_01HDG8991ZD6ARRK6Z83NQBGRR=skan-postback-examples integration-testing=%E9%80%A3%E6%90%BA%E3%83%86%E3%82%B9%E3%83%88 h_01HDG8991ZS10MJJ3ZN31YDPTK=%E9%80%A3%E6%90%BA%E3%83%86%E3%82%B9%E3%83%88 h_01HDG8991ZPR41S5T9HZ9N1ZWF=real-environment testing-integration=%E9%80%A3%E6%90%BA%E3%83%86%E3%82%B9%E3%83%88%E3%81%AE%E6%89%8B%E9%A0%86 h_01HDG8991ZJ1KTHX6FE9R0QJNP=%E9%80%A3%E6%90%BA%E3%83%86%E3%82%B9%E3%83%88%E3%81%AE%E6%89%8B%E9%A0%86 test-criteria=%E3%83%86%E3%82%B9%E3%83%88%E3%81%AE%E7%A2%BA%E8%AA%8D%E9%A0%85%E7%9B%AE h_01HDG8991ZP59K8RQQ7G1GGMPG=%E3%83%86%E3%82%B9%E3%83%88%E3%81%AE%E7%A2%BA%E8%AA%8D%E9%A0%85%E7%9B%AE h_01HDG8991Z7DX65Y3E6RPHB2M3=simulated-postbacks integration-steps=%E9%80%A3%E6%90%BA%E6%89%8B%E9%A0%86 h_01HDG8991ZZPYH7H329EY8TNV9=%E9%80%A3%E6%90%BA%E6%89%8B%E9%A0%86 test-criteria::26c15d59=%E3%83%86%E3%82%B9%E3%83%88%E3%81%AE%E7%A2%BA%E8%AA%8D%E9%A0%85%E7%9B%AE-1 h_01HDG8991ZR4F21KVYF0MQ9GZA=%E3%83%86%E3%82%B9%E3%83%88%E3%81%AE%E7%A2%BA%E8%AA%8D%E9%A0%85%E7%9B%AE-1 clarifications=%E8%A3%9C%E8%B6%B3%E4%BA%8B%E9%A0%85 h_01HDG8991Z8C0K0SMBT9VSX12Y=%E8%A3%9C%E8%B6%B3%E4%BA%8B%E9%A0%85 h_01HDG8991ZDAGFV8GGC1RH73KQ=faq" />
