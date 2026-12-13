---
title: アドネットワーク向けポストバックマクロ
metadata:
  keywords:
    - postbacks
    - Advertisers
    - Ad Networks
    - macros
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
  created_at: '2016-01-11T14:41:40Z'
  edited_at: '2026-11-12T12:04:18Z'
  id: 207273946
  locale: ja
  section: Receive data
  section_id: 6551235995281
  url: https://support.appsflyer.com/hc/ja/articles/207273946
---
> **概要：** アドネットワークは、AppsFlyerとの連携において、自社が受け取るポストバックの内容と送信先のエンドポイントを設定できます。ポストバックには、インストール、アプリ内イベント、リエンゲージメントなど、ユーザーのアプリ利用に関する情報が含まれます。

連携済みパートナー向けの関連ポストバックガイド：

* <Anchor target="_blank" href="/partners/ja/docs/advanced-privacy-guide-postback-macros-for-ad-networks">高プライバシーモード（AP）</Anchor>
* <Anchor target="_blank" href="/partners/ja/docs/skan-integration-guide-for-ad-networks">SKAdNetwork</Anchor>
* <Anchor target="_blank" href="/partners/ja/docs/rejected-attribution-postbacks-to-integrated-partners">拒否されたアトリビューションのポストバック</Anchor>

<div id="postbacks-for-ad-networks" />

## アドネットワーク向けポストバック

* **ポストバックの設定：** 設定の変更を希望する場合は、<Anchor target="_blank" href="https://af-static-content.s3.eu-west-1.amazonaws.com/marketplace/static/logo/Help_GIF_Final-min.gif">Partner Assistantウィジェット</Anchor>を利用するか、AppsFlyerの担当者（PDM）にお問い合わせください。
* **ポストバックの種類**：インストール、アプリ内イベント、およびブロックされたインストール・アプリ内イベントのポストバックを利用できます。ブロックの対象は、Protect360で不正と判定されたものや、ターゲティングの検証ルールに違反したものです。

<div id="postback-data-sources" />

### ポストバックのデータソース

| データソース | 説明 |
| --- | --- |
| <Anchor target="_blank" href="/marketers/ja/docs/about-link-structure-and-parameters">アトリビューションリンクのパラメータ</Anchor> | パートナーがクリックURLやインプレッションURLに指定するパラメータ。<br /><br />例：アトリビューションリンクのクリックIDパラメータ「&click\_id=CLICK\_ID」 |
| AppsFlyerに設定されたパートナーID | パートナーが広告主に提供する一意のID。<br /><br />例：アプリID、アカウントID、ユーザーID、ネットワークID |
| SDKから取得する情報 | AppsFlyer SDKがデバイスから取得する情報。<br /><br />例：ポストバックに「&IDFA=(idfa)」を含めると、iOSのデバイスIDを取得できます。 |
| AppsFlyerプラットフォームで生成される情報 | AppsFlyerプラットフォームで生成される情報。 |
| Protect360と検証ルール | 不正と判定されたインストールや、キャンペーンのターゲティングルールに違反したインストール、およびそれらに紐づくアプリ内イベントに関する情報。 |

<div id="postback-macros" />

## ポストバックマクロ

ポストバックに含めたマクロは、対象ユーザーのデータに置き換えられます。たとえば、アプリをインストールしたユーザーのIPアドレスを取得するには、ポストバックの構成に`country_code=(ip)`を含めます。対応するマクロは、以下の表のとおりです。

以下の表の各列は、次の内容を表します。

* **データソース：** データの取得元。
  * Link：アトリビューションリンク
  * SDK：アプリに実装されたAppsFlyer SDK、またはサーバー間通信（S2S）API
  * AF：AppsFlyerで処理した後のデータ
* **すべて送信**：「はい」の場合、ほかのアドネットワークがアトリビューション先となるインストールやイベント、オーガニックのデータも受信できます。つまり、自社がアトリビューション先ではないデータも含まれます。
* **［基本］すべてのポストバックに使用するマクロ**：インストール、アプリ内イベント、拒否されたイベントのポストバックに使用するマクロです。
* **［任意］**：列内の記載（拒否されたイベント、アプリ内イベント）に応じて、それぞれのポストバックで使用するマクロです。

<div id="macrosinstalls-in-app-events-and-rejected-events" />

### インストール・アプリ内イベント・拒否されたイベントのマクロ

| ポストバックマクロ（名前） | データソース | すべて送信 | 説明 | ［基本］すべてのポストバックに使用するマクロ | ［任意］アプリ内イベント・拒否されたイベント |
| --- | --- | --- | --- | --- | --- |
| <span id="advertising_id"></span>advertising\_id | SDK | はい | ユーザーがリセットできるデバイスID。GAIDとも呼ばれます。 (sha1-advertiserId)としても取得できます。 | はい |  |
| <span id="af_ad"></span>af\_ad | LINK | いいえ | 広告主またはパブリッシャーが指定した広告名（<Anchor target="_blank" href="/marketers/ja/docs/about-link-structure-and-parameters#データの詳細度の階層">詳細はこちら</Anchor>）。 | はい | はい |
| <span id="af_ad_id"></span>af\_ad\_id | LINK | いいえ | 広告主またはパブリッシャーが指定します。 | はい | はい |
| <span id="af_ad_type"></span>af\_ad\_type | Link | いいえ | 以下の値を使用します。<ul><li>**text：** 検索結果など、テキストのみを含む広告ユニット。</li><li>**banner：** デバイスの画面の上部または下部に表示される基本的な広告フォーマット。</li><li>**interstitial：** コンテンツの切り替わりなどに表示される全画面広告。</li><li>**video：** リワード型ではない通常の動画広告。</li><li>**rewarded\_video：** 動画の視聴と引き換えにアプリ内報酬を提供する広告ユニット。</li><li>**playable：** アプリの操作を試せるインタラクティブなプレビューを含む広告ユニット。</li><li>**sponsored\_content：** タイアップ記事などのスポンサーコンテンツ内に含まれるリンク。</li><li>**audio：** 音声広告。</li></ul> | はい | はい |
| <span id="af_adset"></span>af\_adset | Link | いいえ | <ul><li>広告主またはパブリッシャーが指定します。</li><li>広告セットは、キャンペーンと広告の間に位置する階層です。<Anchor target="_blank" href="/marketers/ja/docs/about-link-structure-and-parameters#データの詳細度の階層">詳細はこちら</Anchor></li></ul> | はい | はい |
| <span id="af_adset_id"></span>af\_adset\_id | Link | いいえ | 広告主またはパブリッシャーが指定します。 | はい | はい |
| <span id="af_c_id"></span>af\_c\_id | Link | いいえ | 広告主またはパブリッシャーが指定します。 | はい | はい |
| <span id="af_siteid"></span>af\_siteid | Link | いいえ | <ul><li>広告を表示したパブリッシャーを識別する一意のID。<Anchor target="_blank" href="/marketers/ja/docs/about-link-structure-and-parameters#site-id-parameter">詳細はこちら</Anchor></li></ul> | はい | はい |
| <span id="af_subsite_id"></span>af\_subsite\_id | Link | いいえ | <ul><li>アドネットワークの下位ネットワーク／パブリッシャーのID。</li><li>メインのパブリッシャー（サイトID）に加えてサブパブリッシャーが存在する場合や、バナー、インタースティシャル、動画など、アプリ内の広告の種類や掲載位置に関する追加情報を含める場合は、af\_sub\_siteidを使用します。例：af\_sub\_siteid =ABCD\_4567</li></ul> | はい | はい |
| <span id="af_validated"></span>af\_validated | AF | はい | 購入の検証に成功したかどうかを示します。設定される値：trueまたはfalse。 | はい |  |
| <span id="af_validation_type"></span>af\_validation\_type | AF | はい | 実施された検証の種類を示します。設定される値：roi360\_purchase、roi360\_subscription、receipt\_validation。 | はい |  |
| <span id="app_id"></span>app\_id | SDK | はい | アプリから送信されたアプリID。 | はい |  |
| <span id="app_name"></span>app\_name | SDK | はい | 広告主が設定したアプリ名。 | はい |  |
| <span id="app_version"></span>app\_version | SDK | はい | 開発者がアプリのコード内に設定した、アプリのバージョン名。 | はい |  |
| <span id="appsflyer_id"></span>appsflyer\_id | SDK | はい | コンバージョン時に記録されるAppsFlyerの一意の識別子。 | はい |  |
| <span id="att01"></span>att-0-1 | SDK | はい | 設定される値：<ul><li>1：ATTステータスがauthorizedまたはaf\_authorizedの場合。</li><li>0：それ以外のATTステータスの場合。</li></ul> | はい |  |
| <span id="attstatus"></span>att-status | SDK | はい | iOSから報告される<Anchor target="_blank" href="/marketers/ja/docs/att-implications-ios-14-and-deprecation-of-lat#attの値">ATTステータス</Anchor>。例：authorized、not\_determined。<br /><br />値がなく、空文字列「""」が返される場合もあります。 | はい |  |
| <span id="attributed_touch_type"></span>attributed\_touch\_type | SDK | いいえ | 設定される値：click、impression、TV、pre-install。 | はい |  |
| <span id="blocked_reason"></span>blocked\_reason | AF | いいえ | 不正または検証ルールによるブロックの理由。 | いいえ | 拒否されたイベント |
| <span id="blocked_reason_value"></span>blocked\_reason\_value | AF | いいえ | 不正または検証ルールによるブロックの理由を示す値（サイトIDなど）。 | いいえ | 拒否されたイベント |
| <span id="blocked_sub_reason"></span>blocked\_sub\_reason | AF | いいえ | 不正または検証ルールによるブロックの詳細理由。 | いいえ | 拒否されたイベント |
| <span id="bundle_id"></span>bundle\_id | SDK | はい | iOS：単一のアプリ、またはアプリのグループを識別するID（Apple DeveloperのバンドルIDを参照）。Android：アプリ名。 | はい |  |
| <span id="c"></span>c | Link | いいえ | 広告主またはパブリッシャーが指定します。 100文字を超えるキャンペーン名は、管理画面で「c\_name\_exceeded\_max\_length」と表示されます。 | はい | はい |
| <span id="country_code"></span>country\_code | AF | はい | ISO 3166（alpha-2）に準拠した国コード。例：US、CN。 | はい |  |
| <span id="event_name"></span>event\_name | SDK | はい | イベントに付けられた名前。 | いいえ | アプリ内イベント |
| <span id="event_revenue_currency"></span>event\_revenue | SDK | はい | SDKから報告されたイベント収益。通貨はevent\_revenue\_currency、またはパートナーが選択した通貨です。 | いいえ | アプリ内イベント |
| {"event_revenue"}  <br />{"_currency"} | SDK | はい | イベントで報告された収益の通貨コード、またはパートナーが選択した通貨。 | いいえ | アプリ内イベント |
| <span id="event_revenue_usd"></span>event\_revenue\_USD | AF | はい | 米ドルでのイベント収益。 | いいえ | アプリ内イベント |
| <span id="event_time"></span>event\_time | SDK | はい | イベントの発生日時。 | いいえ | アプリ内イベント |
| <span id="event_value"></span>event\_value | SDK | はい | アプリ内イベントには、値を持つ属性が含まれます。これらはまとめてJSON形式でポストバックに含められます。 (encode)マクロを使用してURLエンコードされます。 | いいえ | アプリ内イベント |
| <span id="idfa"></span>idfa | SDK | はい | iOSデバイスの、ユーザーがリセットできる広告ID。(sha1-idfa)としても取得できます。 | はい |  |
| <span id="idfv"></span>idfv | SDK | はい | iOSデバイスにおける、ベンダーごとの一意のユーザー識別子。 | はい |  |
| <span id="imei"></span>imei | SDK | はい | 携帯電話を識別するための一意の番号。 | はい |  |
| <span id="install_time"></span>install\_time | SDK | はい | インストールのタイムスタンプ。 | はい |  |
| <span id="install_unix_ts"></span>install\_unix\_ts | SDK | はい | UNIX形式のインストールのタイムスタンプ。 | はい |  |
| <span id="is_attributed"></span>is\_attributed | AF | はい | インストールやイベントのアトリビューション先が当該媒体であるかどうかを示すフラグ。 | はい |  |
| <span id="is_contrib"></span>is\_contrib | AF | はい | そのアドネットワークが、インストールに貢献した上位3媒体に含まれるかどうかを示します。<ul><li>アトリビューション先には選ばれなかったものの、貢献した上位3媒体に含まれる場合は、`is_contrib=1`です。</li><li>アトリビューション先に選ばれた場合は、`is_contrib=0`です。</li><li>貢献した上位3媒体に含まれない場合は、`is_contrib=0`です。</li></ul> | はい |  |
| <span id="is_lat"></span>is\_lat | SDK | はい | 広告トラッキングの制限（LAT）：iOSでは、AppleがiOS 14以降でLATを廃止しています。ユーザーのプライバシーに関する同意状況は、ATTで判定してください。この場合、is\_latは使用しないでください。 iOS 14より前のバージョンでは、値がtrueの場合、IDFAは取得できず、0に設定されます。 Androidでは、値がtrueの場合、ユーザーがインタレストベース広告をオプトアウトしていることを示します。ただし、GAIDの取得ができなくなるわけではありません。 | はい |  |
| <span id="is_organic"></span>is\_organic | AF | はい | オーガニックを含むすべての媒体についてインストールポストバックを送信する設定の場合、アドネットワークは、そのインストールがオーガニックか非オーガニックかを確認できます。 | インストールのみ |  |
| <span id="is_primary_attribution"></span>is\_primary\_attribution | AF | はい | falseの場合は、is\_retargetingを参照してください。 | いいえ | アプリ内イベント |
| <span id="is-reinstall"></span>is\_reinstall | AF | はい | trueの場合、イベントは<Anchor target="_blank" href="/marketers/ja/docs/measure-reinstalls">再インストール</Anchor>として報告されます。 |  |  |
| <span id="is_retargeting"></span>is\_retargeting | Link | いいえ | is\_primary\_attributionと組み合わせて使用します。<Anchor target="_blank" href="/marketers/ja/docs/resolve-retargeting-double-attribution">リターゲティングイベントのダブルアトリビューション</Anchor>の詳細を参照してください。<br /><br />true（1）の場合、そのイベントはリターゲティングキャンペーンのデータとして報告され、媒体はリターゲティング媒体を示します。<br /><br />false（0）で、かつis\_primary\_attributionもfalseの場合、そのイベントはリターゲティングキャンペーンのデータですが、記載される媒体はユーザーのアトリビューション先の媒体です。 | いいえ |  |
| <span id="language"></span>language | SDK | はい | デバイスOSで設定され、デバイスから報告される言語（ロケール）。 | はい |  |
| <span id="oaid"></span>oaid | SDK | はい | 一部のAndroidデバイスで、通常GAIDの代わりに使用される、ユーザーがリセットできるID。 | はい |  |
| <span id="partner_event_id"></span>partner\_event\_id | AF | はい | パートナー側のイベント名／ID。 | いいえ | アプリ内イベント |
| <span id="platform"></span>platform | SDK | はい | デバイスのプラットフォーム：iOS、Android、Windows Mobile。 | はい |  |
| <span id="retargeting-conversion-type"></span>retargeting\_conversion\_type | AF | いいえ | リアトリビューションかリエンゲージメントかを示すフラグ。 | リターゲティングのみ |  |

<div id="in-app-event-only-macros" />

### アプリ内イベント専用のマクロ

以下は、パートナーが利用できるアプリ内イベントポストバックの例です。

<div id="example" />

> 📄 **例**
>
> 特定のaf\_purchaseイベントについて、イベントポストバックのテンプレート「&event=(event)&json=(encode)」は、次のポストバックに置き換わります。
>
> ```http
> &event=af_purchase&json=%7B%22af_quantity%22%3A1%2C%22
> af_revenue%22%3A%2212000%22%2C%22af_currency%22%3A%
> 22USD%22%2C%22af_content_id%22%3A%221107%22%2C%22
> af_content_type%22%3A%22default_type%22%7D%0A
> ```
>
> このポストバックのJSONをデコードすると、以下のようになります。
>
> ```json
> {"af_quantity":1,"af_revenue":"12000","af_currency":"USD","af_content_id":"1107","af_content_type":"default_type"}
> ```

<div id="encoded-values" />

#### **エンコードされた値**

ポストバックには、英数字以外の特殊文字が含まれる場合があります。これらの値をポストバックで正しく送信できるよう、AppsFlyerは英数字以外の値をURLエンコードします。

ポストバックをデコードまたはエンコードするには、<Anchor target="_blank" href="https://www.urldecoder.org/">エンコード用のWebサービスを使用してください。</Anchor>

<div id="sample-postbacks" />

## ポストバックの例

<div id="general-install-postback-examples" />

### インストールポストバックの基本的な例

<Tabs>
<Tab title="Android">

```http
http://YourCompanyDomain.com?site_id=(publisher_id)
&advertising_id=(advertiser_id)&android_id=(android_id)
&install_time=(install_unix_ts)
```

</Tab>

<Tab title="iOS">

```http
http://YourCompanyDomain.com?&site_id=(publisher_id)&
device_ip=(ip)&;idfa=(idfa)&install_time=(install_unix_ts)
```

</Tab>
</Tabs>

<div id="general-in-app-event-postback-examples" />

### アプリ内イベントポストバックの基本的な例

<Tabs>
<Tab title="Android">

```http
http://YourCompanyDomain.com?site_id=(publisher_id)&
device_ip=(ip)&advertising_id=(advertiserId)&android_id=(android_id)&
install_time=(install_unix_ts)&event_name=(event_name)&currency=(currency)&
json=(event_value)
```

</Tab>

<Tab title="iOS">

```http
http://YourCompanyDomain.com?clickid=(clickid)&site_id=(publisher_id)&
device_ip=(ip)&idfa=(idfa)&install_time=(install_unix_ts)
&event_name=(event_name)&currency=(currency)&json=(event_value)
```

</Tab>
</Tabs>

<div id="in-app-event-postback-example" />

### アプリ内イベントポストバックの例

イベントのパラメータ：

* イベント名：af\_revenue
* イベント収益：120.00
* イベントの通貨：USD
* イベントの値：`{"af_quantity":1,"af_revenue":"120","af_currency":"USD","af_content_id":"1107","af_content_type":"default_type"}`

ポストバック：

```http
http://YourCompanyDomain.com?clickid=8594845&site_id=click123&device_ip=
38.166.144.142&advertising_id=121sxxxx-xxxx-xxxx-xxxx-52454bd7500b&
android_id=9aaeecc4455xxxxx&;install_time=1451923560&event_name=af_purchase&
currency=USD&revenue=120.00&json=%7B%22af_quantity%22%3A1%2C%22 />af_revenue
%22%3A%22120.10%22%2C%22af_currency%22%3A%22USD%22%2C%22af_content_id
%22%3A%221107%22%2C%22af_content_type%22%3A%22default_type%22%7D%0A
```

<div data-zendesk-anchors="postbacks-for-ad-networks=%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E5%90%91%E3%81%91%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF 01JHFZWJT74GNA6J5MYMQBGDWX=%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E5%90%91%E3%81%91%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF postback-data-sources=%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AE%E3%83%87%E3%83%BC%E3%82%BF%E3%82%BD%E3%83%BC%E3%82%B9 01JHFZWJT978TTXB7FQ6AVG1ZS=%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AE%E3%83%87%E3%83%BC%E3%82%BF%E3%82%BD%E3%83%BC%E3%82%B9 postback-macros=%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%83%9E%E3%82%AF%E3%83%AD 01JHFZWJTTP66NHZRG0RQAY3W8=%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%83%9E%E3%82%AF%E3%83%AD macros%E2%80%94installs-inapp-events-and-rejected-events=%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E6%8B%92%E5%90%A6%E3%81%95%E3%82%8C%E3%81%9F%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%81%AE%E3%83%9E%E3%82%AF%E3%83%AD 01JHFZWJTXD2K4RJ8RDWXKSYDD=%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E6%8B%92%E5%90%A6%E3%81%95%E3%82%8C%E3%81%9F%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%81%AE%E3%83%9E%E3%82%AF%E3%83%AD inapp-event-only-macros=%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E5%B0%82%E7%94%A8%E3%81%AE%E3%83%9E%E3%82%AF%E3%83%AD 01JHFZWK3FQ5HCX9NDEKT6SPT1=%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E5%B0%82%E7%94%A8%E3%81%AE%E3%83%9E%E3%82%AF%E3%83%AD 01JHFZWK3F2E31WE5N1G0T0ZHA=%E4%BE%8B encoded-values=%E3%82%A8%E3%83%B3%E3%82%B3%E3%83%BC%E3%83%89%E3%81%95%E3%82%8C%E3%81%9F%E5%80%A4 01JHFZWK3GM9XRS2GC4SNXFVD7=%E3%82%A8%E3%83%B3%E3%82%B3%E3%83%BC%E3%83%89%E3%81%95%E3%82%8C%E3%81%9F%E5%80%A4 sample-postbacks=%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AE%E4%BE%8B 01JHFZWK3GJSA8RF4AMKVM4XD4=%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AE%E4%BE%8B general-install-postback-examples=%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AE%E5%9F%BA%E6%9C%AC%E7%9A%84%E3%81%AA%E4%BE%8B 01JHFZWK3HD1NFJJW1Y8HGVPX2=%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AE%E5%9F%BA%E6%9C%AC%E7%9A%84%E3%81%AA%E4%BE%8B general-inapp-event-postback-examples=%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AE%E5%9F%BA%E6%9C%AC%E7%9A%84%E3%81%AA%E4%BE%8B 01JHFZWK3JW0D1GZ739FV0EZWG=%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AE%E5%9F%BA%E6%9C%AC%E7%9A%84%E3%81%AA%E4%BE%8B inapp-event-postback-example=%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AE%E4%BE%8B 01JHFZWK3JT8GM7BEM3RXCMXV5=%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AE%E4%BE%8B" />
