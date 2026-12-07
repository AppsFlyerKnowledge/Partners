---
title: 高プライバシーモード（AP）のガイドとポストバックマクロ ｜ アドネットワーク向け
metadata:
  keywords:
    - Ad Networks
    - Partners
    - ios14
    - SKAD
    - Advanced Privacy
    - Mobile Attribution
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-ravid-naori
    - Mobile Attribution
    - Ad Networks
  created_at: '2020-07-27T07:09:37Z'
  edited_at: '2026-11-12T12:03:55Z'
  id: 360011316197
  locale: ja
  section: End-user privacy
  section_id: 6551186412689
  url: https://support.appsflyer.com/hc/ja/articles/360011316197
---
> **概要：** 高プライバシーモード（AP）が有効な場合の、パートナーへのデータ共有について説明します。アドネットワーク向けに、APのポストバックを設定する手順を紹介します。注意：この記事はSKAdNetworkのポストバックを扱うものではありません。また、広告主向けの設定手順でもありません。

<div id="advanced-privacy-for-ad-networks-news" />

> 📄 **アドネットワーク向けAPの最新情報**
>
> この記事で説明するAPのポストバックの仕組みは、以下の条件をすべて満たす場合に適用されます。
>
> * ユーザーのデバイスがiOS 14.5以降である
> * APが有効になっている

<Image align="center" alt="AdvancedPrivacy.png" src="https://files.readme.io/2a80740637c1003e03bc169df274bf0fa6240ee850c7fd6e967c4abea234e0d1-360018213598.png" />

この記事で説明する内容：

* APによるデータ共有がパートナーに与える影響
* アトリビューションの対象となるための[クリックURL](/docs/advanced-privacy-guide-postback-macros-for-ad-networks#click-url-requirements)の要件
* AppsFlyer管理画面でのAPの[ポストバック](/docs/advanced-privacy-guide-postback-macros-for-ad-networks#advanced-privacy-postback-specification)の設定
* [APとSKAdNetworkの違い](/docs/advanced-privacy-guide-postback-macros-for-ad-networks#ap-vs-skadnetwork)

<div id="ad-network-advanced-privacy-data-sharing-principles" />

## アドネットワークへのデータ共有に関するAPの基本方針

iOS 14.5以降では、AppsFlyerの<Anchor target="_blank" href="/marketers/ja/docs/apply-aggregated-advanced-privacy-framework">高プライバシー一括設定</Anchor>（AAP）により、AppsFlyerプラットフォームを通じて共有するユーザーレベルのアトリビューションデータを広告主が管理できます。

アドネットワークとのデータ共有では、このAAPの仕組みが高プライバシーモード（AP）として実装されています。この記事では、読みやすさを考慮し、「高プライバシーモード」と「AP」を同じ意味で使用します。

APを有効にしても、広告主はパートナーやアドネットワークに集計データを共有できます。

**APの影響を受けるデータ**

APが有効な場合、広告主がポストバックなどのレポート手段を通じて共有できるのは集計データのみです。 Protect360の不正関連レポートを含め、ユーザーレベルのデータは共有されません。

ポストバックでは、広告IDを取得できるかどうかなどの条件に応じて、異なる種類のポストバックが使用されます。

APの設定はアプリごとに確認できます。AppsFlyerのサイドメニューで<strong>［連携（Collaborate）］</strong> > <strong>［有効な連携（Active Integrations）］</strong>を選択し、対象のアドネットワークを開いて**連携タブ**を確認してください。 デフォルトでは有効になっています。

<Image align="center" alt="APforPartners2.png" src="https://files.readme.io/e4fb5617a47635f24dc83881c2be3d18b770200a576cb67bd3312e6fc2c123e1-360018154777.png" />

<div id="types-of-templates-for-sending-postbacks" />

#### ポストバックの送信に使用するテンプレートの種類

* **通常のテンプレート：** ユーザー識別子とアトリビューションデータのマクロを含む、AppsFlyerとの既存の連携テンプレートです。ユーザーレベルのアトリビューションデータを含むポストバックの送信に使用されます。
* **AP用テンプレート**：ユーザー識別子のマクロを含まないテンプレートです。集計されたアトリビューションデータを含むポストバックの送信に使用されます。   
  **注意：** APのポストバックが必要な場合でも、AP連携が完了していなければポストバックは送信されません。 AP連携は、セルフサービスの[ポストバック管理（Postback Management）](/docs/advanced-privacy-guide-postback-macros-for-ad-networks#setting-up-your-advanced-privacy-postback)ツールで設定できます。

<div id="note" />

> 📘 **注意**
>
> * ユーザーが広告主とパブリッシャーの両方のアプリでATTに同意している場合、アトリビューション先のアドネットワークにも、それ以外のアドネットワークにも、通常のポストバックが送信されます。
> * **例外：** Apple Search Ads（ASA）にアトリビューションされたインストールでは、以下の条件を満たす場合、広告主がAPを有効にしていても、ASAからアドネットワークにインストールポストバックが送信されます。
>   * 広告IDを取得できない
>   * アドネットワークのインストールポストバックが**オーガニックを含むすべてのメディアソース**に設定されている
>   * アドネットワークがAPに対応していない

<div id="type-of-postback-used" />

### 使用されるポストバックの種類

以下の表に、広告IDを取得できるかどうかとAPの設定に応じて使用されるポストバックの種類を示します。

<div id="postback-type-for-ios-145" />

#### iOS 14.5以降でのポストバックの種類

<table><thead><tr><th rowspan="2">APの設定</th><th colspan="2">広告IDの取得可否</th><th rowspan="2">APに対応しているアトリビューション先のパートナー\*へのポストバックテンプレート </th><th rowspan="2">APに対応していないアトリビューション先のパートナー\*へのポストバックテンプレート </th><th rowspan="2">アトリビューション先以外のポストバック受信パートナー\*</th></tr><tr><th>パブリッシャーのアプリ</th><th>広告主のアプリ</th></tr></thead><tbody><tr><td>有効</td><td>取得可能</td><td>取得不可</td><td> <a href="./advanced-privacy-guide-postback-macros-for-ad-networks#ポストバックの送信に使用するテンプレートの種類">AP用テンプレート</a>（集計データ）</td><td>送信なし</td><td>送信なし</td></tr><tr><td>有効</td><td>取得不可</td><td>取得可能</td><td> <a href="./advanced-privacy-guide-postback-macros-for-ad-networks#ポストバックの送信に使用するテンプレートの種類">AP用テンプレート</a>（集計データ）</td><td>送信なし</td><td><p><a href="./advanced-privacy-guide-postback-macros-for-ad-networks#ポストバックの送信に使用するテンプレートの種類">通常のテンプレート</a></p><p><a href="/marketers/ja/docs/about-raw-data-identifier-restrictions#unavailable-attribution-fields" target="_blank">アトリビューション関連のフィールド</a>は含まれません。\*</p></td></tr><tr><td>有効</td><td>取得可能</td><td>取得可能</td><td> <a href="./advanced-privacy-guide-postback-macros-for-ad-networks#ポストバックの送信に使用するテンプレートの種類">通常のテンプレート</a>。 IDFA、IDFV、CUID、クリックIDなど、取得可能なIDとアトリビューション関連のフィールドが含まれます。 </td><td> <a href="./advanced-privacy-guide-postback-macros-for-ad-networks#ポストバックの送信に使用するテンプレートの種類">通常のテンプレート</a>。 IDFA、IDFV、CUID、クリックIDなど、取得可能なIDとアトリビューション関連のフィールドが含まれます。 </td><td> 取得可能なIDを含む<a href="./advanced-privacy-guide-postback-macros-for-ad-networks#ポストバックの送信に使用するテンプレートの種類">通常のテンプレート</a>。<a href="/marketers/ja/docs/about-raw-data-identifier-restrictions#unavailable-attribution-fields" target="_blank">アトリビューション関連のフィールド</a>は含まれません。\*</td></tr><tr><td>有効</td><td>取得不可</td><td>取得不可</td><td> <a href="./advanced-privacy-guide-postback-macros-for-ad-networks#使用されるポストバックの種類">AP用テンプレート</a>（集計データ）</td><td>送信なし</td><td>送信なし</td></tr><tr><td>無効</td><td>判定対象外</td><td>判定対象外</td><td><a href="./advanced-privacy-guide-postback-macros-for-ad-networks#ポストバックの送信に使用するテンプレートの種類">通常のテンプレート</a></td><td><a href="./advanced-privacy-guide-postback-macros-for-ad-networks#ポストバックの送信に使用するテンプレートの種類">通常のテンプレート</a></td><td><p><a href="./advanced-privacy-guide-postback-macros-for-ad-networks#ポストバックの送信に使用するテンプレートの種類">通常のテンプレート</a>。</p><p><a href="/marketers/ja/docs/about-raw-data-identifier-restrictions#unavailable-attribution-fields" target="_blank">アトリビューション関連のフィールド</a>は含まれません。\*</p></td></tr></tbody></table>

**（\*）パートナーへのデータ共有に関する基本方針**

1つのイベントについて、複数のアドネットワークパートナーがポストバックの受信対象となる場合があります。送信されるポストバックは、以下のとおりです。

* アトリビューション先のパートナー：イベントがアトリビューションされたアドネットワーク。
* アトリビューション先以外のパートナー：イベントがアトリビューションされていない連携パートナー。**アプリ内イベントポストバック** > **送信オプション**が**オーガニックを含むすべてのメディアソース**に設定されている場合に送信されます。広告主のアプリでATTの同意を得ている場合、ポストバックにはユーザーIDが含まれますが、アトリビューションデータは含まれません。（このオプションに対応していないアドネットワークもあります。）

  <Image align="center" alt="InAppEventAll.png" src="https://files.readme.io/e24037f75b2b82797031eb13d5e063b8c2006812491e69674ff066ac830919f7-35847850644881.png" />

<div id="web-campaigns" />

### Webキャンペーン

アドネットワークがWeb上に広告を配信する場合、APの動作は異なります。

クリックの発生元がWebかアプリかを示すため、クリックURLに`af_media_type=web`または`af_media_type=app`を含めて送信する必要があります。

`af_media_type`を送信しない場合、デフォルト値は`app`です。

<div id="postback-type-used-for-ios-145-when-ap-is-on" />

#### APが有効な場合のiOS 14.5以降でのポストバックの種類

<table><thead><tr><th colspan="2">ATTステータス</th><th rowspan="2">アトリビューション先のパートナー\*へのポストバックの種類</th><th rowspan="2">アトリビューション先以外のパートナー\*へのポストバックの種類</th></tr><tr><th>パブリッシャーのアプリ</th><th>広告主のアプリ</th></tr></thead><tbody><tr><td>該当なし</td><td>同意なし</td><td>高プライバシーモード（AP）</td><td>送信なし</td></tr><tr><td>該当なし</td><td>同意あり</td><td>通常のポストバック。次のIDを含むユーザーレベルのデータ：IDFA、IDFV、CUID、クリックID。</td><td>通常のポストバック。ユーザーレベルのIDのみ。</td></tr></tbody></table>

<div id="integration" />

## 連携

クリックURLを更新し、AP連携を完了してください。

<div id="click-url-requirements" />

<Accordion title="クリックURLの要件">

パブリッシャーのアプリ、広告主のアプリ、またはその両方で、広告IDを取得できないケースは少なくありません。このような場合は、<Anchor target="_blank" href="/marketers/ja/docs/appsflyer-attribution-model#aggregated-advanced-privacy-aap">高プライバシー一括設定</Anchor>（AAP）の仕組みや、プライバシーを保護するその他のキャンペーン計測手法を使用してアトリビューションを行います。

<strong>［推奨］</strong>アトリビューションの機会を最大限に確保するため、以下に挙げるパラメータをすべて送信してください。

1. クリックURLに次のパラメータを追加してください。

<table><thead><tr><th>識別項目</th><th>クリックパラメータ</th><th>例</th></tr></thead><tbody><tr><td>キャンペーン</td><td>c</td><td>US_20_30</td></tr><tr><td>キャンペーンID</td><td>af_c_id</td><td>12345</td></tr><tr><td>広告セット</td><td>af_adset</td><td>ADSET_1</td></tr><tr><td>広告セットID</td><td>af_adset_id</td><td>56789</td></tr><tr><td>広告 </td><td>af_ad</td><td>creative_name</td></tr><tr><td>広告ID</td><td>af_ad_id</td><td>34567</td></tr><tr><td>サイトID</td><td>af_siteid</td><td>abcdefgh12345678</td></tr><tr><td>サブサイトID</td><td>af_sub_siteid</td><td>abcdefgh12345678</td></tr><tr><td>チャネル</td><td>af_channel</td><td>channel_name</td></tr><tr><td>広告タイプ</td><td>af_ad_type</td><td>video</td></tr><tr><td>iOSデバイスのモデル\*</td><td>af_model</td><td><p>デバイスのモデル。使用できる値：</p><ul><li>iphone（すべて小文字）</li><li>ipad（すべて小文字）</li></ul></td></tr><tr><td>OS\*</td><td>af_os</td><td>OSのバージョン。</td></tr><tr><td colspan="3">\* 一部の情報はユーザーエージェントからも取得できます。その場合、専用の識別パラメータで送信された値が優先されます。</td></tr></tbody></table>

   **クリックURLにキャンペーンの詳細を追加する**

   以下は、クリックURLにキャンペーンの詳細を追加する例です。

| `https://app.appsflyer.com/id123456789?pid=YOUR_NETWORK_ID&c={CampaignName}&af_c_id={CampaignID}&af_adset={adset name}&af_adset_id={adset ID}&af_ad={ad name}&af_ad_id={ad ID}&af_ad_type={Ad type}&af_siteid={PublisherId}` |
| --- |

2. クリックURLに次の必須パラメータを追加してください*。

   <div id="caution" />

   > ❗️ **注意**
   >
   > クリックURLで必須パラメータを送信しないと、自社が獲得に貢献したインストールの大半が自社にアトリビューションされなくなります。


   * IPアドレス
   * ユーザーエージェント

   * AppsFlyerにリダイレクトする単純なHTTPリファラでクリックを送信する場合、追加の対応は不要です。

   次のいずれかの方法を使用する場合は、以下の取得方法に従ってパラメータをクリックURLに追加してください。

   * アプリ内からのリダイレクト
   * サーバー間クリック（S2S）

   <div id="parameters-for-advanced-privacy-attribution" />

   #### APのアトリビューション用パラメータ

   <Table>
     <thead>
       <tr>
         <th>
           パラメータ
         </th>
         <th>
           必須
         </th>
         <th>
           取得方法
         </th>
       </tr>
     </thead>

     <tbody>
       <tr>
         <td>
           **デバイスの言語とロケール**

           af\_lang
         </td>
         <td>
           いいえ
         </td>
         <td>
           NSString *language = [[NSLocale preferredLanguages] objectAtIndex:0];

           ［推奨］言語とロケールを指定してください。例：en-US。
         </td>
       </tr>
       <tr>
         <td>
           **ユーザーエージェント**

           af\_ua
         </td>
         <td>
           はい
         </td>
         <td>
           次の形式のユーザーエージェントを取得してください。

           ```
           Mozilla%2F5.0+%28iPhone%3B+CPU+iPhone+OS+13_3_1
           +like+Mac+OS+X%29 AppleWebKit%2F605.1.15+%28KHTML%2C
           +like+Gecko%29+Mobile%2F15E148
           ```

           * CFNetworkのユーザーエージェントは**取得せず**、*上記の形式のユーザーエージェント*を取得してください。
           * ユーザーエージェントはURLエンコードする必要があります。
         </td>
       </tr>
       <tr>
         <td>
           **デバイスのIPアドレス**

           af\_ip
         </td>
         <td>
           はい
         </td>
         <td>
           推奨する方法：デバイスのIPアドレスを取得できる場合は、af\_ipパラメータで送信してください。

           代替の方法：X-Forwarded-ForにIPアドレスが含まれている場合は、AppsFlyerがその値を使用します。
         </td>
       </tr>
     </tbody>
   </Table>

   **クリックURLにパラメータを追加する**

   クリックのアトリビューションリンクでこれらの必須パラメータを送信するには、次の例を参照してください。

| `https://app.appsflyer.com/id123456789?pid=YOUR_NETWORK_ID&c={CampaignName}&af_c_id={CampaignID}&af_adset={adset name}&af_adset_id={adset ID}&af_ad={ad name}&af_ad_id={ad ID}&af_ad_type={Ad-type}&af_siteid={PublisherId}&af_ua={USER-AGENT}&af_lang={LANGUAGE}&af_ip={IP}` |
| --- |

   **例**

| `GET https://app.appsflyer.com/id123456789?pid=YOUR_NETWORK_ID&c={CampaignName}&af_c_id={CampaignID}&af_adset={adset name}&af_adset_id={adset ID}&af_ad={ad name}&af_ad_id={ad ID}`  <br />`&af_ad_type={Ad type}&af_siteid={PublisherId}`<br /><br />`&af_ua=Mozilla%2F5.0%20%28iPhone%3B%20CPU%20iPhone%20OS%2012_1_4%20`  <br />`like%20Mac%20OS%20X%29%20AppleWebKit%`<br /><br />`2F605.1.15%20%28KHTML%2C%20like%20Gecko%29%20Mobile%2F16D57&af_lang=en-US&af_ip=11.11.1.11` |
| --- |

   * クエリパラメータはURLエンコードする必要があります。

   **HTTPヘッダーでデータを送信する**

   クリックURLへのリクエストのHTTPヘッダーで各フィールドを送信するには、次の例を参照してください。

| `GET https://app.appsflyer.com/id123456789?pid=YOUR_NETWORK_ID&c={CampaignName}&af_c_id={CampaignID}&af_adset={adset name}&af_adset_id={adset ID}&af_ad={ad name}&af_ad_id={ad ID}&af_ad_type={Ad type}&af_siteid={PublisherId}`<br /><br />`accept-language: en-US,en;q=0.`<br /><br />`User-Agent: Mozilla/5.0 (iPhone; CPU iPhone OS 13_5_1 like Mac OS X)`<br /><br />`AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148`<br /><br />`X-Forwarded-For: 11.11.1.11, 222.222.2.222` |
| --- |

</Accordion>

<div id="advanced-privacy-postback-specification" />

<Accordion title="APのポストバック仕様">

APのポストバックを受信するには、通常のポストバック連携に加えて、AP連携を設定する必要があります。 APの[ポストバック](/docs/advanced-privacy-guide-postback-macros-for-ad-networks#setting-up-your-advanced-privacy-postback)は、AppsFlyer管理画面で設定できます。

**通常のテンプレートとAP用テンプレートの違い**

* ポストバックの送信時刻は、実際のイベント発生時刻とは一致しません。
* タイムスタンプのマクロ：
  * インストールとアプリ内イベントのタイムスタンプは、発生時刻の分・秒を切り捨て、1時間単位で報告されます。たとえば、22:55:30は22:00:00として報告されます。
  * タイムスタンプはUTCで報告されます。タイムスタンプの例：（2020-07-20 20:00:00）
* APのポストバックでは、クリックID、顧客ユーザーID、AppsFlyer ID、IDFA、IDFV、デバイスのモデル、OSのバージョン、通信事業者のパラメータは使用できません。

**連携のためにアドネットワーク側で必要な対応：**

1. [AppsFlyer管理画面でAPのポストバックを設定します。](/docs/advanced-privacy-guide-postback-macros-for-ad-networks#setting-up-your-advanced-privacy-postback)
2. <Anchor target="_blank" href="/partners/ja/docs/ios-integration-testing-for-ad-networks">AP連携をテストします。</Anchor>

<div id="important" />

> 🚧 **重要**
>
> * 正当なイベントのポストバックと拒否されたイベントのポストバックを区別するには、拒否されたイベント用のポストバックマクロを設定する必要があります。
> * 拒否されたインストール／イベントのポストバックを有効にするには、<Anchor target="_blank" href="https://af-static-content.s3.eu-west-1.amazonaws.com/marketplace/static/logo/Help_GIF_Final-min.gif">Partner Assistantウィジェット</Anchor>からお問い合わせください。

<div id="advanced-privacy-postback-endpoint-complete-as-required" />

#### APのポストバックエンドポイント［必要に応じて入力］

| ポストバックの種類 |
| --- |
| インストール |
| アプリ内イベント |

<div id="advanced-privacy-attribution-macros-available" />

#### APのアトリビューションで使用できるマクロ

<table><thead><tr><th>ポストバックマクロ（名前）</th><th>説明</th><th>すべてのポストバックに使用する基本パラメータ</th><th>アプリ内イベントの任意パラメータ </th><th>拒否されたアトリビューションの任意パラメータ</th></tr></thead><tbody><tr><td>af_ad</td><td>クリエイティブ名</td><td>はい</td><td> </td><td> </td></tr><tr><td>af_ad_id</td><td>34567</td><td>はい</td><td> </td><td> </td></tr><tr><td>af_ad_type</td><td>例：banner、footer、video</td><td>はい</td><td> </td><td> </td></tr><tr><td>af_adset</td><td>ADSET_1</td><td>はい</td><td> </td><td> </td></tr><tr><td>af_adset_id</td><td>56789</td><td>はい</td><td> </td><td> </td></tr><tr><td>app_id</td><td>-</td><td>はい</td><td> </td><td> </td></tr><tr><td>app_name</td><td>-</td><td>はい</td><td> </td><td> </td></tr><tr><td>attributed_touch_hour</td><td><p>分・秒を切り捨て、1時間単位で表します。 </p><p>形式は注意事項（1）を参照。</p></td><td>はい</td><td> </td><td> </td></tr><tr><td>attributed_touch_type</td><td>例：click、impression</td><td>はい</td><td> </td><td> </td></tr><tr><td>blocked_reason</td><td>検証ルール／Protect360に関する情報。</td><td> </td><td> </td><td>はい</td></tr><tr><td>blocked_reason_value</td><td>検証ルール／Protect360に関する情報。</td><td> </td><td> </td><td>はい</td></tr><tr><td>blocked_sub_reason</td><td>検証ルール／Protect360に関する情報。</td><td> </td><td> </td><td>はい</td></tr><tr><td>bundle_id</td><td>広告主が設定した値。</td><td>はい</td><td> </td><td> </td></tr><tr><td>c</td><td>キャンペーン名。例：US_20_30</td><td>はい</td><td> </td><td> </td></tr><tr><td>af_c_id</td><td>キャンペーンID。例：12345</td><td>はい</td><td> </td><td> </td></tr><tr><td>af_channel</td><td>チャネル名。</td><td>はい</td><td> </td><td> </td></tr><tr><td>country_code</td><td>コンバージョン時に記録された、ISO規格の国コード。</td><td>はい</td><td> </td><td> </td></tr><tr><td>event_hour</td><td><p>分・秒を切り捨て、1時間単位で表します。 </p><p>形式は注意事項（1）を参照。</p></td><td>はい</td><td> </td><td> </td></tr><tr><td>event_name</td><td>アプリから報告された値。</td><td> </td><td>はい</td><td> </td></tr><tr><td>event_revenue</td><td>イベントの通貨で表した収益額。</td><td> </td><td>はい</td><td> </td></tr><tr><td>event_revenue_<br/>currency</td><td>収益の通貨コード。</td><td> </td><td>はい</td><td> </td></tr><tr><td>event_revenue_usd</td><td>米ドルに換算した収益。</td><td> </td><td>はい</td><td> </td></tr><tr><td>install_hour</td><td><p>分・秒を切り捨て、1時間単位で表します。 </p><p>形式は注意事項（1）を参照。</p></td><td>はい</td><td> </td><td> </td></tr><tr><td>is_first</td><td>特定のユーザーがこのアプリ内イベントを初めて発生させた場合はtrue。</td><td> </td><td>はい</td><td> </td></tr><tr><td>is_primary</td><td><p>重複排除に使用します。</p><p>ブール値：0、1</p></td><td> </td><td>はい</td><td> </td></tr><tr><td>is_retargeting</td><td><p>重複排除に使用します。 </p><p>形式は注意事項（2）を参照。</p></td><td>はい</td><td> </td><td> </td></tr><tr><td>is_reengagement</td><td>形式は注意事項（2）を参照。</td><td> </td><td>はい</td><td> </td></tr><tr><td>is_reattribution</td><td><p>重複排除に使用します。 </p><p>形式は注意事項（2）を参照。</p></td><td>はい</td><td> </td><td> </td></tr><tr><td>match_type</td><td>例：id_matching、probabilistic</td><td>はい</td><td> </td><td> </td></tr><tr><td>event_id</td><td>アドネットワーク側のイベント名／ID。</td><td> </td><td>はい</td><td> </td></tr><tr><td>platform</td><td>例：ios、Android</td><td>はい</td><td> </td><td> </td></tr><tr><td>postback_id</td><td>ポストバックの一意のID。</td><td>はい</td><td> </td><td> </td></tr><tr><td>retargeting_<br/>conversion_type</td><td>例：re-engagement、re-attribution</td><td>はい</td><td> </td><td> </td></tr><tr><td>af_siteid</td><td>abcdefgh12345678</td><td>はい</td><td> </td><td> </td></tr><tr><td>af_sub_siteid</td><td>abcdefgh12345678</td><td>はい</td><td> </td><td> </td></tr><tr><td colspan="5"><p>注意事項：</p><p>（1）使用できるタイムスタンプの形式：</p><ul><li>［デフォルト］文字列：YYYY-MM-DD HH:MM:SS</li><li>エポック時刻：10桁のUNIXタイムスタンプ </li></ul><p>（2）使用できるブール値の形式</p><ul><li>［デフォルト］数値：0、1 </li><li>文字列：<em>false</em>、<em>true</em> </li></ul></td></tr></tbody></table>

</Accordion>

<div id="setting-up-your-advanced-privacy-postback" />

<Accordion title="APのポストバックを設定する">

AppsFlyer管理画面の［ポストバック管理］から、APのポストバックを設定します。

**前提条件**：

* APのポストバックを管理するには、AppsFlyerとの連携が有効になっている必要があります。 <Anchor target="_blank" href="https://af-static-content.s3.eu-west-1.amazonaws.com/marketplace/static/logo/Help_GIF_Final-min.gif">Partner Assistantウィジェット</Anchor>から、<Anchor target="_blank" href="/partners/ja/docs/getting-started-onboarding-guide-for-ad-networks">連携の作成</Anchor>を依頼してください。
* ![AppsFlyerAdmin_us-en.png](https://files.readme.io/d67fdedd94c56e8da776e590b12883503f47d36f0d58b996c4c64cc5d0e9c675-16281491712785.png) ポストバックを管理できるのはアカウント管理者のみです。チームメンバーはアクセスできません。

**ポストバックの設定手順：**

1. 上部バーのアカウントメニュー（メールアドレスのプルダウン）を開き、**ポストバック管理**を選択します。
2. ポストバックの種類で<strong>高プライバシーモード（AP）</strong>を選択します。
3. ポストバックの設定ツール（ビルダー）を有効にします。

   <Image align="center" alt="postback-management-enter-endpoint_en-us.png" src="https://files.readme.io/4ea0ffc61d1ecdb11d3c745876c29a942fde4133b8ebb54a1426a73c1dc63b16-360018215218.png" />
4. **エンドポイントのアドレス**を入力します。AppsFlyerからのポストバックを受信するエンドポイントのURLです。インストール、アプリ内イベント、またはその両方のURLを入力してください。
5. ポストバックに含めるパラメータを入力します。

   * **パラメータ名**：AppsFlyerの画面上でのパラメータ名。
   * **受信側のパラメータ（Your receiving parameter）**：パートナー側で対応する受信パラメータ。
   * **パラメータ値**（一部のパラメータで設定可能）：値の形式を選択します。たとえば、ブール値の場合、true／falseと1／0のどちらで受信するかを選択します。
   * **インストール**：チェックを入れると、インストールポストバックにそのパラメータが含まれます。
   * **アプリ内イベント**：チェックを入れると、アプリ内イベントポストバックにそのパラメータが含まれます。

   <Image align="center" alt="postback-management-parameters_en-us.png" src="https://files.readme.io/818ef31df9c4e349ca26b5421a0ba0582ed5f7f9fae39f1d0e4ec3b7562f4192-360018213698.png" />

   [APのポストバックマクロの一覧](/docs/advanced-privacy-guide-postback-macros-for-ad-networks#advanced-privacy-postback-specification)。
6. <strong>［任意］</strong>AppsFlyerが提供していない独自のパラメータを追加します。

   <Image align="center" alt="postback-management-custom-parameters_en-us.png" src="https://files.readme.io/6bca46e1d39c6822b0e041eb1dcbb1b2d40e42fa062c34877c8cbf0c2d2847d6-16589581250321.png" />
7. 最後にポストバックテンプレートのプレビューを確認し、設定内容に問題がないことを確かめます。

   <Image align="center" alt="postback-management-template_en-us.png" src="https://files.readme.io/b5e41cad37859365c7818c4561620f8a78250c207d8326dae53ed9b522fe3716-360018213718.png" />
8. **保存**をクリックします。ポストバックを保存すると、変更内容はすぐに反映されます。

問題がある場合は、<Anchor target="_blank" href="https://af-static-content.s3.eu-west-1.amazonaws.com/marketplace/static/logo/Help_GIF_Final-min.gif">Partner Assistantウィジェット</Anchor>からお問い合わせください。

</Accordion>

<div id="additional-information" />

## 補足情報

<div id="ap-for-analytics-partners" />

<Accordion title="分析パートナー向けのAP">

分析パートナーには、以下のようにポストバックが送信されます。

* APが無効な場合：広告主は、ユーザーレベルのポストバックデータを制限なく共有できます。
* APが有効な場合：ユーザーの流入元と広告IDの取得可否に応じて、ポストバックの種類が異なります。詳細は以下の表を参照してください。

<div id="analytics-partner-postback-type-according-to-att-status-and-user-source" />

#### ATTステータスとユーザーの流入元に応じた、分析パートナーへのポストバックの種類

<table><thead><tr><th rowspan="2">ユーザーの流入元</th><th colspan="2">広告IDの取得可否</th><th rowspan="2">分析パートナーへのポストバックの種類</th></tr><tr><th>パブリッシャーのアプリ</th><th> 広告主のアプリ</th></tr></thead><tbody><tr><td rowspan="3"><p>非オーガニック </p></td><td>取得可能</td><td>取得可能</td><td>通常のポストバック</td></tr><tr><td>取得不可</td><td>取得可能</td><td>送信なし</td></tr><tr><td>問わない</td><td>取得不可</td><td>送信なし</td></tr><tr><td>オーガニックまたはWeb</td><td>該当なし</td><td>取得可能</td><td>通常のポストバック</td></tr><tr><td>オーガニックまたはWeb</td><td>該当なし</td><td>取得不可</td><td>送信なし</td></tr></tbody></table>

</Accordion>

<div id="ap-vs-skadnetwork" />

<Accordion title="APとSKAdNetworkの比較">

<Anchor target="_blank" href="/partners/ja/docs/skan-integration-guide-for-ad-networks">SKAdNetwork</Anchor>は、Appleが提供するiOSデバイス向けのアトリビューション技術です。高プライバシーモード（AP）は、<Anchor target="_blank" href="/marketers/ja/docs/apply-aggregated-advanced-privacy-framework">AppsFlyerの高プライバシー一括設定</Anchor>（AAP）の一部であり、AppsFlyerのアトリビューションに適用されます。 AAPにより、広告主はAppsFlyerプラットフォームを通じて共有するアトリビューションデータを管理できます。アドネットワークは通常、APとSKAdNetworkの両方の連携に対応しています。

</Accordion>

<div data-zendesk-anchors="h_01HJR7MWPM9XA4BXHDRD2K6D56=%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E5%90%91%E3%81%91ap%E3%81%AE%E6%9C%80%E6%96%B0%E6%83%85%E5%A0%B1 ad-network-advanced-privacy-datasharing-principles=%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E3%81%B8%E3%81%AE%E3%83%87%E3%83%BC%E3%82%BF%E5%85%B1%E6%9C%89%E3%81%AB%E9%96%A2%E3%81%99%E3%82%8Bap%E3%81%AE%E5%9F%BA%E6%9C%AC%E6%96%B9%E9%87%9D h_01HJR7MWPNYNMKZ3R8C3BB5EVG=%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E3%81%B8%E3%81%AE%E3%83%87%E3%83%BC%E3%82%BF%E5%85%B1%E6%9C%89%E3%81%AB%E9%96%A2%E3%81%99%E3%82%8Bap%E3%81%AE%E5%9F%BA%E6%9C%AC%E6%96%B9%E9%87%9D types-of-templates-for-sending-postbacks=%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AE%E9%80%81%E4%BF%A1%E3%81%AB%E4%BD%BF%E7%94%A8%E3%81%99%E3%82%8B%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88%E3%81%AE%E7%A8%AE%E9%A1%9E h_01HJR7MWPN92BDJRK734P6YXSK=%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AE%E9%80%81%E4%BF%A1%E3%81%AB%E4%BD%BF%E7%94%A8%E3%81%99%E3%82%8B%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88%E3%81%AE%E7%A8%AE%E9%A1%9E h_01HJR7MWPN71TP0KWVVBHPC0H2=%E6%B3%A8%E6%84%8F type-of-postback-used=%E4%BD%BF%E7%94%A8%E3%81%95%E3%82%8C%E3%82%8B%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AE%E7%A8%AE%E9%A1%9E h_01HJR7MWPNJEDNDT1ZY7P78HMG=%E4%BD%BF%E7%94%A8%E3%81%95%E3%82%8C%E3%82%8B%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AE%E7%A8%AE%E9%A1%9E postback-type-for-ios-145=ios-145%E4%BB%A5%E9%99%8D%E3%81%A7%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AE%E7%A8%AE%E9%A1%9E h_01HJR7MWPNESP8BDC4D6Y7SBFZ=ios-145%E4%BB%A5%E9%99%8D%E3%81%A7%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AE%E7%A8%AE%E9%A1%9E web-campaigns=web%E3%82%AD%E3%83%A3%E3%83%B3%E3%83%9A%E3%83%BC%E3%83%B3 h_01HJR7MWPNXHHCSQ6BGCNRBHZK=web%E3%82%AD%E3%83%A3%E3%83%B3%E3%83%9A%E3%83%BC%E3%83%B3 postback-type-used-for-ios-145-when-ap-is-on=ap%E3%81%8C%E6%9C%89%E5%8A%B9%E3%81%AA%E5%A0%B4%E5%90%88%E3%81%AEios-145%E4%BB%A5%E9%99%8D%E3%81%A7%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AE%E7%A8%AE%E9%A1%9E h_01HJR7MWPNQCCNGHQY5RQHQ6D1=ap%E3%81%8C%E6%9C%89%E5%8A%B9%E3%81%AA%E5%A0%B4%E5%90%88%E3%81%AEios-145%E4%BB%A5%E9%99%8D%E3%81%A7%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AE%E7%A8%AE%E9%A1%9E integration=%E9%80%A3%E6%90%BA h_01HJR7MWPP7YGRXJQR29F3ERHH=%E9%80%A3%E6%90%BA h_01HJR7MWPPAXK18KER56E30G8R=click-url-requirements h_01HJR7MWPPRN8XYVSS7HX7NQB9=%E6%B3%A8%E6%84%8F-1 parameters-for-advanced-privacy-attribution=ap%E3%81%AE%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E7%94%A8%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF h_01HJR7MWPPK2HET3XYW4WBFAZ1=ap%E3%81%AE%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E7%94%A8%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF h_01HJR7MWPQ60F4CESKRRMTQ7HX=advanced-privacy-postback-specification h_01HJR7MWPQ8K06A1YM4KV4RTN8=%E9%87%8D%E8%A6%81 advanced-privacy-postback-endpoint-%5Bcomplete-as-required%5D=ap%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%82%A8%E3%83%B3%E3%83%89%E3%83%9D%E3%82%A4%E3%83%B3%E3%83%88%E5%BF%85%E8%A6%81%E3%81%AB%E5%BF%9C%E3%81%98%E3%81%A6%E5%85%A5%E5%8A%9B h_01HJR7MWPQX9SXJZMBS6QR07WD=ap%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%82%A8%E3%83%B3%E3%83%89%E3%83%9D%E3%82%A4%E3%83%B3%E3%83%88%E5%BF%85%E8%A6%81%E3%81%AB%E5%BF%9C%E3%81%98%E3%81%A6%E5%85%A5%E5%8A%9B advanced-privacy-attribution-macros-available=ap%E3%81%AE%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%81%A7%E4%BD%BF%E7%94%A8%E3%81%A7%E3%81%8D%E3%82%8B%E3%83%9E%E3%82%AF%E3%83%AD h_01HJR7MWPQKH52XMD6H9TJ0SM3=ap%E3%81%AE%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%81%A7%E4%BD%BF%E7%94%A8%E3%81%A7%E3%81%8D%E3%82%8B%E3%83%9E%E3%82%AF%E3%83%AD h_01HJR7MWPRC44K908A4EAPN9GV=setting-up-your-advanced-privacy-postback additional-information=%E8%A3%9C%E8%B6%B3%E6%83%85%E5%A0%B1 h_01HJR7MWPRVFR6YN56Y0DGBAXH=%E8%A3%9C%E8%B6%B3%E6%83%85%E5%A0%B1 h_01HJR7MWPR6ACNYVZHK7YPHQGP=ap-for-analytics-partners analytics-partner-postback-type-according-to-att-status-and-user-source=att%E3%82%B9%E3%83%86%E3%83%BC%E3%82%BF%E3%82%B9%E3%81%A8%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E3%81%AE%E6%B5%81%E5%85%A5%E5%85%83%E3%81%AB%E5%BF%9C%E3%81%98%E3%81%9F%E5%88%86%E6%9E%90%E3%83%91%E3%83%BC%E3%83%88%E3%83%8A%E3%83%BC%E3%81%B8%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AE%E7%A8%AE%E9%A1%9E h_01HJR7MWPRZDJNSZNB981WB5Z1=att%E3%82%B9%E3%83%86%E3%83%BC%E3%82%BF%E3%82%B9%E3%81%A8%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E3%81%AE%E6%B5%81%E5%85%A5%E5%85%83%E3%81%AB%E5%BF%9C%E3%81%98%E3%81%9F%E5%88%86%E6%9E%90%E3%83%91%E3%83%BC%E3%83%88%E3%83%8A%E3%83%BC%E3%81%B8%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AE%E7%A8%AE%E9%A1%9E h_01HJR7MWPR3YR7E9S49P9ZZ3CT=ap-vs-skadnetwork" />
