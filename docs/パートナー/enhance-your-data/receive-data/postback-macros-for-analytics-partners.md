---
title: 分析パートナー向けポストバックマクロ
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
  created_at: '2021-01-04T04:44:40Z'
  edited_at: '2026-11-12T12:04:21Z'
  id: 360016751637
  locale: ja
  section: Receive data
  section_id: 6551235995281
  url: https://support.appsflyer.com/hc/ja/articles/360016751637
---
> **At a glance:** 分析パートナーに送信されるポストバックにマクロを含めることで、必要なアトリビューションデータを取得できます。

<div id="postbacks-for-analytics-partners" />

## 分析パートナー向けポストバック

分析パートナーは、AppsFlyerとの連携において、自社が受け取るポストバックの内容と送信先のエンドポイントを設定できます。ポストバックには、インストール、アプリ内イベント、リエンゲージメントなど、ユーザーのアプリ利用に関する情報が含まれます。

* **ポストバックの設定：** 設定の変更を希望する場合は、<Anchor target="_blank" href="https://af-static-content.s3.eu-west-1.amazonaws.com/marketplace/static/logo/Help_GIF_Final-min.gif">Partner Assistantウィジェット</Anchor>でチケットを作成するか、AppsFlyerの担当者（PDM）にお問い合わせください。
* **ポストバックの種類**：インストールとアプリ内イベントのポストバックを利用できます。

<div id="postback-macros" />

## ポストバックマクロ

ポストバックに含めたマクロは、対象ユーザーのデータに置き換えられます。たとえば、アプリをインストールしたユーザーのIPアドレスを取得するには、ポストバックの構成にcountry\_code=(ip)を含めます。対応するマクロは、以下の表のとおりです。

* データソース：データの取得元。
  * SDK：アプリに実装されたAppsFlyer SDK、またはサーバー間通信（S2S）API
  * AF：AppsFlyerで処理した後のデータ
* **［基本］すべてのポストバックに使用するマクロ**：インストールとアプリ内イベントのポストバックに使用するマクロです。
* **［任意］**：列内の記載に応じて、アプリ内イベントのポストバックに使用するマクロです。

<div id="macrosinstalls-and-in-app-events" />

#### インストール・アプリ内イベントのマクロ

| ポストバックマクロ（名前） | データソース | 説明 | ［基本］すべてのポストバックに使用するマクロ | ［任意］アプリ内イベント |
| --- | --- | --- | --- | --- |
| advertising\_id | SDK | ユーザーがリセットできるデバイスID。GAIDとも呼ばれます。 (sha1-advertiserId)としても取得できます。 | はい |  |
| event\_name | SDK | イベントに付けられた名前。 |  | はい |
| event\_revenue\_USD | AF | 米ドルでのイベント収益。 |  | はい |
| event\_revenue | SDK | SDKから報告されたイベント収益。通貨はevent\_revenue\_currency、またはパートナーが選択した通貨です。 |  | はい |
| event\_revenue\_currency | SDK | イベントで報告された収益の通貨コード、またはパートナーが選択した通貨。 |  | はい |
| event\_time | SDK | イベントの発生日時。 |  | はい |
| event\_value | SDK | アプリ内イベントには、値を持つ属性が含まれます。これらはまとめてJSON形式でポストバックに含められます。 (encode)マクロを使用してURLエンコードされます。 |  | はい |
| partner\_event\_id | AF | パートナー側のイベント名／ID。 |  | はい |
| app\_name | SDK | 広告主が設定したアプリ名。 | はい |  |
| appsflyer\_id | SDK | コンバージョン時に記録されるAppsFlyerの一意の識別子。 | はい |  |
| attributed\_touch\_type | AF | ビュースルーによるアトリビューションかどうかを示すフラグ（1＝インプレッション、0＝クリック）。 | はい |  |
| country\_code | AF | ISO 3166（alpha-2）に準拠した国コード。例：US、CN。 | はい |  |
| idfa | SDK | iOSデバイスの、ユーザーがリセットできる広告ID。(sha1-idfa)としても取得できます。 | はい |  |
| idfv | SDK | iOSデバイスにおける、ベンダーごとの一意のユーザー識別子。 | はい |  |
| install\_time | SDK | インストールのタイムスタンプ。 | はい |  |
| install\_unix\_ts | SDK | UNIX形式のインストールのタイムスタンプ。 | はい |  |
| is\_lat | SDK | 広告トラッキングの制限（LAT）：iOSでは、AppleがiOS 14以降でLATを廃止しています。ユーザーのプライバシーに関する同意状況は、ATTで判定してください。この場合、is\_latは使用しないでください。 iOS 14より前のバージョンでは、値がtrueの場合、IDFAは取得できず、0に設定されます。 Androidでは、値がtrueの場合、ユーザーがインタレストベース広告をオプトアウトしていることを示します。ただし、GAIDの取得ができなくなるわけではありません。 | はい |  |
| language | SDK | デバイスOSで設定され、デバイスから報告される言語（ロケール）。 | はい |  |
| app\_id | SDK | AppsFlyer内でアプリを識別する一意のID。 | はい |  |
| app-version-name | SDK | 開発者がアプリのコード内に設定した、アプリのバージョン。 | はい |  |
| attributed\_touch time | AF | AppsFlyerがアトリビューション先と判定した接触の時刻。 | はい |  |
| device\_type | SDK | デバイスの市販モデル名。例：SM-GM284、iPhone7 | はい |  |
| ip | AF | イベントを報告したユーザーデバイスのIPアドレス。 | はい |  |
| match\_type | AF | アトリビューション手法の種類。例：srn、id\_matching、probabilistic。 | はい |  |
| os\_version | SDK | デバイスのOSバージョン。 | はい |  |
| user\_agent | SDK | URLのユーザーエージェント。 | はい |  |
| wifi | SDK | trueの場合、コンバージョン時にWi-Fi接続が使用されていたことを示します。 | はい |  |
| oaid | SDK | 一部のAndroidデバイスで、通常GAIDの代わりに使用される、ユーザーがリセットできるID。 | はい |  |
| platform | SDK | デバイスのプラットフォーム：iOS、Android、Windows Mobile。 | はい |  |
| retargeting\_conversion\_type | SDK | リアトリビューションかリエンゲージメントかを示すフラグ。 | はい |  |
| pid | AF | インストールまたはアプリ内イベントのアトリビューション先となるアドネットワーク。 | はい |  |
| af\_ad | Link | 広告主またはパブリッシャーが指定した広告名（<Anchor target="_blank" href="/marketers/ja/docs/about-link-structure-and-parameters#データの詳細度の階層">詳細はこちら</Anchor>）。 | はい | はい |
| af\_ad\_id | Link | 広告主またはパブリッシャーが指定します。 | はい | はい |
| af\_adset | Link | <ul><li>広告主またはパブリッシャーが指定します。</li><li>広告セットは、キャンペーンと広告の間に位置する階層です。<Anchor target="_blank" href="/marketers/ja/docs/about-link-structure-and-parameters#データの詳細度の階層">詳細はこちら</Anchor></li></ul> | はい | はい |
| af\_adset\_id | Link | 広告主またはパブリッシャーが指定します。 | はい | はい |
| c | Link | 広告主またはパブリッシャーが指定します。 100文字を超えるキャンペーン名は、管理画面で「c\_name\_exceeded\_max\_length」と表示されます。 | はい | はい |
| af\_c\_id | Link | 広告主またはパブリッシャーが指定します。 | はい | はい |
| af\_siteid | Link | <ul><li>広告を表示したパブリッシャーを識別する一意のID。<Anchor target="_blank" href="/marketers/ja/docs/about-link-structure-and-parameters#site-id-parameter">詳細はこちら</Anchor></li></ul> | はい | はい |
| af\_subsite\_id | Link | <ul><li>アドネットワークの下位ネットワーク／パブリッシャーのID。</li><li>メインのパブリッシャー（サイトID）に加えてサブパブリッシャーが存在する場合や、バナー、インタースティシャル、動画など、アプリ内の広告の種類や掲載位置に関する追加情報を含める場合は、af\_sub\_siteidを使用します。例：af\_sub\_siteid =ABCD\_4567</li></ul> | はい | はい |
| af\_ad\_type | Link | 以下の値を使用します。<ul><li>**text：** 検索結果など、テキストのみを含む広告ユニット。</li><li>**banner：** デバイスの画面の上部または下部に表示される基本的な広告フォーマット。</li><li>**interstitial：** コンテンツの切り替わりなどに表示される全画面広告。</li><li>**video：** リワード型ではない通常の動画広告。</li><li>**rewarded\_video：** 動画の視聴と引き換えにアプリ内報酬を提供する広告ユニット。</li><li>**playable：** アプリの操作を試せるインタラクティブなプレビューを含む広告ユニット。</li><li>**sponsored\_content：** タイアップ記事などのスポンサーコンテンツ内に含まれるリンク。</li><li>**audio：** 音声広告。</li></ul> | はい | はい |

<div id="in-app-event-only-macros" />

## アプリ内イベント専用のマクロ

以下は、パートナーが利用できるアプリ内イベントポストバックの例です。

> 📘 **Note**
>
> **例**
>
> 特定のaf\_purchaseイベントについて、イベントポストバックのテンプレート`&event=(event)&json=(encode)`は、次のポストバックに置き換わります。
>
> ```http
> &event=af_purchase&json=%7B%22af_quantity%22%3A1%2C%22
> af_revenue%22%3A%2212000%22%2C%22af_currency%22%3A%22USD%22%2C%22af_content_id%22%3A%221107%22%2C%22af_content_type%22%3A%22default_type%22%7D%0A
> ```
>
> このポストバックのJSONをデコードすると、`{"af_quantity":1,"af_revenue":"12000","af_currency":"USD","af_content_id":"1107","af_content_type":"default_type"}`となります。

<div id="encoded-values" />

### エンコードされた値

ポストバックには、英数字以外の特殊文字が含まれる場合があります。これらの値をポストバックで正しく送信できるよう、AppsFlyerは英数字以外の値をURLエンコードします。  
ポストバックをデコードまたはエンコードするには、[エンコード用のWebサービス](https://www.urldecoder.org/)を使用してください。

<div id="sample-postbacks" />

## ポストバックの例

<div id="general-install-postback-examples" />

### インストールポストバックの基本的な例

<Tabs>
<Tab title="Android">

```http
http://YourCompanyDomain.com?pid=(media_source)&advertising_id=(advertiserId)&android_id=(android-id)&install_time=(install-unix-ts)
```

</Tab>

<Tab title="iOS">

```http
http://YourCompanyDomain.com?pid=(media source)&device_ip=(ip)&idfa=(idfa)&install_time=(install-unix-ts)
```

</Tab>
</Tabs>

<div id="general-in-app-event-postback-examples" />

### アプリ内イベントポストバックの基本的な例

<Tabs>
<Tab title="Android">

```http
http://YourCompanyDomain.com?pid=(media_source)&device_ip=(ip)&advertising_id=(advertiserId)&android_id=(android-id)&install_time=(install-unix-ts)&event_name=(event-name)&currency=(currency)&json=(event-value)
```

</Tab>

<Tab title="iOS">

```http
http://YourCompanyDomain.com?pid=(media_source)&device_ip=(ip)&idfa=(idfa)&install_time=(install-unix-ts)&event_name=(event-name)&currency=(currency)&json=(event-value)
```

</Tab>
</Tabs>

<div id="in-app-event-postback-example" />

## アプリ内イベントポストバックの例

**イベントのパラメータ：**

* イベント名：af\_revenue
* イベント収益：120.00
* イベントの通貨：USD
* イベントの値：`{"af_quantity":1,"af_revenue":"120","af_currency":"USD","af_content_id":"1107","af_content_type":"default_type"}`

**ポストバック：**

```http
http://YourCompanyDomain.com?pid=(media_source)&device_ip=38.166.144.142&advertising_id=121sxxxx-xxxx-xxxx-xxxx-52454bd7500b&android_id=9aaeecc4455xxxxx&install_time=1451923560&event_name=af_purchase&currency=USD&revenue=120.00&json=%7B%22af_quantity%22%3A1%2C%22 />af_revenue%22%3A%22120.10%22%2C%22af_currency%22%3A%22USD%22%2C%22af_content_id%22%3A%221107%22%2C%22af_content_type%22%3A%22default_type%22%7D%0A
```

<div data-zendesk-anchors="postbacks-for-analytics-partners=%E5%88%86%E6%9E%90%E3%83%91%E3%83%BC%E3%83%88%E3%83%8A%E3%83%BC%E5%90%91%E3%81%91%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF 01JH2HWTN05T8S3P4W6CKVA7K4=%E5%88%86%E6%9E%90%E3%83%91%E3%83%BC%E3%83%88%E3%83%8A%E3%83%BC%E5%90%91%E3%81%91%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF postback-macros=%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%83%9E%E3%82%AF%E3%83%AD 01JH2HWTN52E8CVVGTQWK3QXW6=%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%83%9E%E3%82%AF%E3%83%AD macros%E2%80%94installs-and-inapp-events=%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%81%AE%E3%83%9E%E3%82%AF%E3%83%AD 01JH2HWTN7XY6B55TED4NT2KRR=%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%81%AE%E3%83%9E%E3%82%AF%E3%83%AD inapp-event-only-macros=%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E5%B0%82%E7%94%A8%E3%81%AE%E3%83%9E%E3%82%AF%E3%83%AD 01JH2HWTVN8880HZSF6V6XZ7EF=%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E5%B0%82%E7%94%A8%E3%81%AE%E3%83%9E%E3%82%AF%E3%83%AD encoded-values=%E3%82%A8%E3%83%B3%E3%82%B3%E3%83%BC%E3%83%89%E3%81%95%E3%82%8C%E3%81%9F%E5%80%A4 01JH2HWTVNARNYV0M9AKHQ0NDA=%E3%82%A8%E3%83%B3%E3%82%B3%E3%83%BC%E3%83%89%E3%81%95%E3%82%8C%E3%81%9F%E5%80%A4 sample-postbacks=%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AE%E4%BE%8B 01JH2HWTVNQT0NPJ7SG9424MTQ=%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AE%E4%BE%8B general-install-postback-examples=%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AE%E5%9F%BA%E6%9C%AC%E7%9A%84%E3%81%AA%E4%BE%8B 01JH2HWTVN4DDQ6F70WP3XE19D=%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AE%E5%9F%BA%E6%9C%AC%E7%9A%84%E3%81%AA%E4%BE%8B general-inapp-event-postback-examples=%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AE%E5%9F%BA%E6%9C%AC%E7%9A%84%E3%81%AA%E4%BE%8B 01JH2HWTVN2MH2SB6W34DH2MF7=%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AE%E5%9F%BA%E6%9C%AC%E7%9A%84%E3%81%AA%E4%BE%8B inapp-event-postback-example=%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AE%E4%BE%8B 01JH2HWTVP50J5WV11DZR3RSTM=%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AE%E4%BE%8B" />
