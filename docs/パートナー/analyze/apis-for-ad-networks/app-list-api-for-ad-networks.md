---
title: アドネットワーク向けアプリ一覧API
metadata:
  keywords:
    - API
    - Ad Networks
    - Partners
    - Developers
    - Mobile Attribution
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-ravid-naori
    - Mobile Attribution
    - Ad Networks
  created_at: '2020-08-06T20:11:15Z'
  edited_at: '2026-11-12T12:01:44Z'
  id: 360011700857
  locale: ja
  section: APIs for ad networks
  section_id: 6551618728209
  url: https://support.appsflyer.com/hc/ja/articles/360011700857
---
> **概要：** アドネットワークは、自社の連携パートナーアカウントに紐づくアプリのメタデータ（アプリに関する情報）を取得できます。

<div id="get-app-list-api" />

## アプリ一覧取得API

以下では、このAPIを使用するために必要な情報を説明します。

<div id="get-app-list-basics" />

<Accordion title="アプリ一覧取得APIの基本仕様">

<table><thead><tr><th>区分</th><th>項目</th><th><span>説明</span></th></tr></thead><tbody><tr><td rowspan="3">リクエスト</td><td>HTTPメソッド</td><td><code>GET</code></td></tr><tr><td>パス</td><td><span>https://hq1.appsflyer.com/api/mng/apps</span></td></tr><tr><td>Authorizationヘッダー </td><td><ul><li>Authorizationヘッダーは必須で、Bearerトークンを指定します。 </li><li>管理者は、管理画面で次の手順によりトークンを取得できます。<a href="/marketers/ja/docs/managing-appsflyer-tokens" target="_blank">メールアドレスのドロップダウンメニュー &gt; ［APIトークン］を開き、V2.0トークンを取得します。</a> </li></ul></td></tr><tr><td rowspan="3"> レスポンス</td><td>取得結果</td><td>JSON形式で返されます。</td></tr><tr><td>リクエスト数の上限</td><td><ul><li>1分あたり20リクエスト</li><li>1日あたり100リクエスト</li></ul></td></tr><tr><td>取得レコード数の上限</td><td>1リクエストあたり1,000件。取得対象が1,000件を超える場合は、本記事で説明するページネーションを使用して、後続のページを取得してください。</td></tr></tbody></table>

</Accordion>

<div id="api-request" />

<Accordion title="APIリクエスト">

APIリクエストには、メソッド、パス、必須のcapabilitiesパラメータ、および任意のページネーション用パラメータを指定します。トークンはAuthorizationヘッダーに指定します。

**メソッド**

```http
GET https://hq1.appsflyer.com/api/mng/apps?capabilities={capabilities} 
```

<div id="get-app-list-mandatory-parameters" />

#### アプリ一覧の取得に必要なパラメータ

<Table>
  <thead>
    <tr>
      <th>
        クエリパラメータ
      </th>
      <th>
        説明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td>
        capabilities
      </td>
      <td>
        対象の権限または連携設定が有効なアプリの一覧と件数を取得するには、capabilitiesパラメータに以下のいずれかの値を指定します。

        | 指定する値 | 種類 | 説明 |
        | --- | --- | --- |
        | `protect_360` | レポートのアクセス権限 | <Anchor target="_blank" href="/partners/ja/docs/protect360-for-integrated-partners">アドネットワーク向けProtect360ローデータレポート</Anchor>を取得できます。 |
        | `cost` | 連携 | <Anchor target="_blank" href="/partners/ja/docs/incost-api-for-ad-networks">InCost API経由</Anchor>でコストデータを取得できるよう、アプリの設定が有効になっています。 |

        **例**：Protect360レポートAPIのアクセス権限があるアプリの一覧を取得する場合は、`capabilities=protect_360`を指定します。
      </td>
    </tr>
  </tbody>
</Table>

<div id="pagination-mechanism" />

#### **ページネーションの仕組み**

このAPIでは、データを複数のページに分けて取得するページネーションが常に適用されます。

**ページネーションの基本仕様：**

* 1回のリクエスト（1ページ）で、最大1,000件のレコードが返されます。
* JSONレスポンスには、ページネーションに関する以下のキーが含まれます。
  * **meta.total\_items**：すべてのページを合わせた、取得対象のレコード数です。指定したcapabilitiesに該当する権限または連携設定が有効なアプリの数を表します。
  * ページネーション用のリンクには、以下のキーが含まれます。後述のJSON例も参照してください。
    * **links.prev**：前のページがある場合に、そのページの取得に使用したリクエストを示します。
    * **links.self**：現在のJSON（ページ）の取得に使用したリクエストを示します。
    * **links.next**：次のページを取得するためのリクエストを示します。 nextキーがない場合は、最後のページです。

**ページネーションは、以下のいずれかの方法で制御します。**

* ［推奨］JSON内のリンクを使用する：links.nextキーがある場合は、その値を使用して次のページを取得するリクエストを作成します。 links.nextキーを含まないJSONが返されるまで、この処理を繰り返します。
* limitパラメータとoffsetパラメータをtotal\_itemsキーと組み合わせて使用し、プログラム側でページネーションを制御します。

**ページネーション用リンクのJSON例**

* 以下の例は、最初のリクエストの結果を示したものです。2回目のリクエストに対応し、dataセクションには2件のレコードが含まれています（dataセクションの表示は省略）。
* 取得対象のレコード数は、全部で6件です。
* **links.next**キーには、次のページの5件目と6件目のレコードを取得するためのリクエストが含まれています。

```json
{                                                                                         
    "data": {[...]},   
    "meta": {
        "total_items": 6
    },
    "links": {
        "prev": "https://hq1.appsflyer.com/api/mng/apps?capabilities=protect_360&offset=0&limit=2",
        "self": "https://hq1.appsflyer.com/api/mng/apps?capabilities=protect_360&offset=2&limit=2",
        "next": "https://hq1.appsflyer.com/api/mng/apps?capabilities=protect_360&offset=4&limit=2"
    }
}
```

<div id="pagination-mechanism-parameters-optional" />

#### ページネーション用のパラメータ（任意）

<table><thead><tr><th>クエリパラメータ</th><th>説明</th></tr></thead><tbody><tr><td>limit</td><td><p>1回の呼び出しで返されるレコード数。</p><ul><li>最大：1,000件</li><li> <code>limit</code>を指定しない場合、自動的に1,000が設定されます。</li><li>例：<code>limit=2</code> </li><li>必須：いいえ</li></ul></td></tr><tr><td>offset</td><td><p>取得を開始するレコードの位置。レコードの位置は0から数えます。 </p><ul><li> <code>offset</code>を指定しない場合、自動的に0が設定されます。</li><li>例：<code>offset=2</code> </li><li>必須：いいえ</li></ul></td></tr><tr><td colspan="2"> </td></tr></tbody></table>

</Accordion>

<div id="json-response" />

<Accordion title="JSONレスポンス">

| **キー** | **説明** |
| --- | --- |
| id | アプリID。例：`id123456789`、`com.myapp.com` |
| type | 常に`app`が返されます。 |
| name | アプリ名 |
| platform | iOSまたはAndroid |
| currency | 広告主が設定したアプリごとの通貨コード。 |
| time\_zone | 広告主が設定したアプリごとのタイムゾーン。 |
| total\_items | 指定したcapabilitiesに該当する、アドネットワークが利用可能なアプリの数。 |
| links | ページネーション用の情報（パラメータのセクションで説明）。<ul><li>prev：前のページの取得に使用したリクエスト</li><li>self：現在のページの取得に使用したリクエスト</li><li>next：次のページを取得するためのリクエスト</li></ul> |

</Accordion>

<div id="get-app-list-curl-example-and-response" />

<Accordion title="アプリ一覧取得のcurlリクエスト例とレスポンス">

**curlリクエスト**

以下は、任意のページネーション用パラメータも含めた、リクエスト全体の例です。

```bash
curl --location --request GET 'https://hq1.appsflyer.com/api/mng/apps?capabilities=protect_360&limit=1000&offset=0' \
-H 'Authorization: Bearer {API V2.0 token available to the admin in the dashboard.}' \
```

**JSONレスポンス**

```json
{
    "data": [
        {
            "id": "com.appsflyer.xpend_qa1",
            "type": "app",
            "attributes": {
                "name": "com.appsflyer.xpend_qa1",
                "platform": "android",
                "currency": "USD",
                "time_zone": "UTC"
            }
        },
        {
            "id": "com.abc.app",
            "type": "app",
            "attributes": {
                "name": "com.abc.app",
                "platform": "android",
                "currency": "USD",
                "time_zone": "UTC",
                "enable_retargetting": true
            }
        },
        {
            "id": "com.xyz.app",
            "type": "app",
            "attributes": {
                "name": "com.xyz.app",
                "platform": "android",
                "currency": "JPY",
                "time_zone": "UTC"
            }
        }
    ],
    "meta": {
        "total_items": 3
    },
    "links": {
        "self": "https://hq1.appsflyer.com/api/mng/apps?capabilities=protect_360&offset=0&limit=1000"
           }
}
```

</Accordion>

<div id="http-response-codes" />

<Accordion title="HTTPレスポンスコード">

| コード | メッセージ | 説明とトラブルシューティング |
| --- | --- | --- |
| 200 | OK | 正常なデータが返されました。 |
| 200 | OK | **症状**：データが返されない。<br /><br />**対処方法**：認証トークンがBearer認証のヘッダーに含まれていることを確認してください。 |
| 400 | Bad request | <ul><li>JSONに含まれるメッセージを確認してください。</li><li>空のJSONが返される場合：無効な権限または連携の種類が指定されています。</li></ul> |
| 401 | Unauthorized | **メッセージ**：認証トークンの形式が正しくありません。<br /><br />正しいトークンを使用していることを確認してください。トークンは700文字以上である必要があります。 |
| 404 | Not found | <ul><li>ネットワークやファイアウォールに関する問題に対処してください。</li><li>AppsFlyerの<Anchor target="_blank" href="/marketers/ja/docs/appsflyer-server-ip-address-ranges-allowlisting">IPアドレスが許可リストに登録されている</Anchor>ことを確認してください。</li><li>最新のトークンを使用していることを確認してください。</li><li>データが見つからない場合：指定した権限または連携の種類（capabilities）は有効ですが、その権限が付与されたアプリが見つかりませんでした。</li></ul> |
| 429 | Too many requests | リクエスト数の上限を超えています。 |

</Accordion>

<div data-zendesk-anchors="get-app-list-api=%E3%82%A2%E3%83%97%E3%83%AA%E4%B8%80%E8%A6%A7%E5%8F%96%E5%BE%97api h_01KQS54YXJ2XBV5BAT3TGJ9SBT=%E3%82%A2%E3%83%97%E3%83%AA%E4%B8%80%E8%A6%A7%E5%8F%96%E5%BE%97api h_01KQS54YXJHYS9KC2Y7BEP87MZ=get-app-list-basics h_01KQS54YXJJ9SE7DSRTA2X2A9M=api-request get-app-list-mandatory-parameters=%E3%82%A2%E3%83%97%E3%83%AA%E4%B8%80%E8%A6%A7%E3%81%AE%E5%8F%96%E5%BE%97%E3%81%AB%E5%BF%85%E8%A6%81%E3%81%AA%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF h_01KQS54YXJPDZGJB7K6KH1D2W1=%E3%82%A2%E3%83%97%E3%83%AA%E4%B8%80%E8%A6%A7%E3%81%AE%E5%8F%96%E5%BE%97%E3%81%AB%E5%BF%85%E8%A6%81%E3%81%AA%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF pagination-mechanism=%E3%83%9A%E3%83%BC%E3%82%B8%E3%83%8D%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%81%AE%E4%BB%95%E7%B5%84%E3%81%BF h_01KQS54YXJ9X0XBJQ01K6WK2RB=%E3%83%9A%E3%83%BC%E3%82%B8%E3%83%8D%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%81%AE%E4%BB%95%E7%B5%84%E3%81%BF pagination-mechanism-parameters-optional=%E3%83%9A%E3%83%BC%E3%82%B8%E3%83%8D%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E7%94%A8%E3%81%AE%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF%E4%BB%BB%E6%84%8F h_01KQS54YXJX943PMF5JWV67THW=%E3%83%9A%E3%83%BC%E3%82%B8%E3%83%8D%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E7%94%A8%E3%81%AE%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF%E4%BB%BB%E6%84%8F h_01KQS54YXJS43JYQQHCWCAED6Q=json-response h_01KQS54YXJJK7Y23TSSF1BB58R=get-app-list-curl-example-and-response h_01KQS54YXJ2638DBZWDSN4J9G4=http-response-codes" />
