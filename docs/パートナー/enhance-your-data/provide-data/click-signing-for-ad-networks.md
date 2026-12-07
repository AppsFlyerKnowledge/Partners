---
title: アドネットワーク向けクリック署名
metadata:
  keywords:
    - Ad Network
    - Advertisers
    - Protect360
    - Ad Networks
    - Partners
    - Marketers
    - Data Management
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-yael-sharabi
    - Marketers
    - Ad Networks
    - Data Management
  created_at: '2021-02-22T09:33:52Z'
  edited_at: '2026-11-12T12:04:10Z'
  id: 360017831497
  locale: ja
  section: Provide data
  section_id: 6551209900817
  url: https://support.appsflyer.com/hc/ja/articles/360017831497
---
> **概要：** クリックに署名検証を導入することで、不正による損失や負担を防ぎ、不正なクリックが自社のアドネットワークのものとして扱われないようにします。

<div id="about-click-signing" />

## クリック署名について

不正行為者は、ごく簡単な技術でアドネットワークを装い、数千件から数百万件もの偽のクリックをAppsFlyerに送信できます。アドネットワーク自身が、この問題に気付いていない場合もあります。

アドネットワークは、クリックに<Anchor target="_blank" href="https://en.wikipedia.org/wiki/HMAC">HMAC-SHA256</Anchor>署名を付ける必要があります。これにより、AppsFlyerが自社にアトリビューションしたクリックが、不正行為者による偽のクリックではなく、実際に自社から発生したものであることを確認できます。

クリック署名は、クリック洪水によってアドネットワークのトラフィックがブロックされるのを防ぐことにも役立ちます。極端なクリック洪水によってクリックのブロック基準値に達すると、AppsFlyerはその日の残りの時間、当該アドネットワークのクリックの記録とアトリビューションを停止します。

AppsFlyerは署名を使ってクリックを検証し、クリック情報が不正行為者によって改ざんされていないことを確認します。

* 検証に成功したクリックは記録され、アドネットワークがアトリビューション先となります。
* 検証に失敗したクリックは拒否され、以下のように扱われます。
  * 広告主向けではなく、アドネットワーク向けのProtect360レポートで確認できます。<Anchor target="_blank" href="/partners/ja/docs/protect360-reports-for-ad-networks#failed-click-signatures">詳細はこちら</Anchor>
  * アドネットワークのコンバージョン率や、クリックのブロック基準値には影響しません。

<div id="click-signature-integration" />

## クリック署名の実装

<div id="flow" />

### 実装の流れ

以下の図は、初期開発と基本テストから、本番環境でのテスト、本番運用の開始までの流れを示しています。

<Image align="center" alt="Click_signing_integration_flow.png" src="https://files.readme.io/3bc0103090535c22db027fb09f72ad89d88210bba8f2b6f43d1166c2911d71cd-360017572558.png" />

<div id="note" />

<div id="procedure" />

<div id="building-a-signature-example" />

<div id="signature-example" />

### 実装手順

**事前準備：** <Anchor target="_blank" href="/marketers/ja/docs/managing-appsflyer-tokens">API V2.0トークン</Anchor>を管理者から取得します。クリック署名APIの認証に使用します。

**クリックに署名する手順**：

1. シークレットキー生成APIで、シークレットキーを生成します。  
   推奨：有効期限を36時間に設定した新しいシークレットキーを、24時間ごとに生成して使用します。
2. コードを開発し、自社サーバーからシークレットキー生成APIを呼び出して、取得したキーでHMAC-SHA256署名を生成できるようにします。コードサンプルを参照してください。  
   以下の表で説明するその他のAPIも使用できます。
3. コードで、以下の情報をクリックURLに追加します。
   * クリックの有効期限を示すUNIXタイムスタンプ（UTC）を含む**expires**パラメータ。この時刻以降、アドネットワークはそのクリックを有効とは認めません。
   * HMAC-SHA256署名。  
     例：

     ```http
     https://app.appsflyer.com/com.app.id?pid=adnetwork_int&c=my_campaign&clickid=sdkfjasksjskdfj9845weh&af_siteid=12345&expires=1597657118&signature_v2=8fnDVzZP_WRZnv3KNJaREOEfvB5p9oRc_XlKEvUo8gk
     ```

<div id="note" />

> 📘 **注意**
>
> リンク内の特殊文字やスペースのURLエンコードは、必ずクリック署名の生成前に行ってください。 先に署名を生成すると、検証に失敗します。

<div id="creating-a-click-signature" />

## クリック署名の生成

クリック署名は、以下の手順で生成します。

1. 後述の属性の一覧とJSONのルールに従って、JSONを作成します。
2. このJSONから、HMAC56を使用して署名を生成します。

<div id="list-of-attributes" />

### 属性の一覧

クリックとエンゲージメントの署名では、以下の属性を使用できます。

| 順序 | パラメータ | 必須 | 説明 |
| --- | --- | --- | --- |
| 1 | link\_domain | はい | クリックURLのドメイン。例：<ul><li>app.appsflyer.com</li><li>myapp.onelink.me</li><li>click.mycustomdomain.com</li></ul> |
| 2 | link\_path | はい | 先頭のバックスラッシュを除いたクリックURLのパス。  <br />単一プラットフォームのリンクの場合は**app-id**、OneLinkの場合は**template-id**です。 |
| 3 | pid | はい |  |
| 4 | af\_prt | いいえ |  |
| 5 | af\_siteid | はい |  |
| 6 | clickid | はい | クリックごとに1回限り使用する、一意の識別子。 |
| 7 | expires | はい | クリックの有効期限 |
| 8 | af\_engagement\_type | いいえ |  |
| 9 | af\_click\_lookback | いいえ |  |
| 10 | af\_viewthrough\_lookback | いいえ |  |
| 11 | af\_reengagement\_window | いいえ |  |
| 12 | is\_retargeting | いいえ |  |
| 13 | af\_ip | いいえ |  |
| 14 | advertising\_id | いいえ |  |
| 15 | oaid | いいえ |  |
| 16 | fire\_advertising\_id | いいえ |  |
| 17 | idfa | いいえ |  |
| 18 | idfv | いいえ |  |

<div id="attribute-and-json-rules" />

### 属性とJSONのルール

<div id="order-and-appearance-of-attributes" />

#### 属性の指定と順序

* エンゲージメントURLに含まれる対応パラメータのうち、値が設定されているものは、JSONにも必ず含めてください。
* JSON内の属性は、上の表に記載された順序で指定してください。

<div id="empty-attributes" />

#### 空の属性値

* JSONに含める属性の値は、空文字列やスペースのみにはできません。

<div id="json-data-structure" />

#### JSONのデータ構造

* JSONは、属性の配列として構成する必要があります。
  * 各属性は["key", "value"]形式で指定します。  
    例：  
    `[["key-1","value-1"],["key-2","value-2"]...["key-n","value-n"]]`

<div id="attribute-value-escaping" />

#### 属性値のエスケープ処理

* JSON内の値は、**小文字の文字列**で記述する必要があります。<Anchor target="_blank" href="https://www.w3docs.com/snippets/java/how-should-i-escape-strings-in-json.html">JSON標準</Anchor>の定義に従ってください。

<div id="json-spaces" />

#### JSON内の空白

* JSONは、余分な空白を除去した形式にしてください。値と値の間に、スペース、タブ、改行を含めないでください。

<div id="signature-algorithm" />

#### 署名アルゴリズム

* シークレットキーとHmacSHA256を使用して、JSONの署名を生成します。
* 署名をBase64でエンコードします。パディングは**付けないでください**。
* signature\_v2パラメータで、署名をクリックURLに追加します。

```json
//generate a signature from the click url and encode it with base64 without padding String generatedSignature = Base64.getUrlEncoder().withoutPadding().encodeToString(mac.doFinal(jsonString.getBytes()));
```

<div id="signature-example" />

### 署名の例

<div id="building-a-signature-example" />

<Accordion title="署名の作成例">

OneLink（複数プラットフォーム対応）のクリックURLの例：

```http
https://yourbrand.onelink.me/qsWL?pid=mediasource_int&advertising_id=12345678-1234-1234-1234-123456789012  
&af_ad_type=video&af_adset=MMP&clickid=sdkfjasksjskdfj9845weh&af_siteid=my_site&af_viewthrough_lookback=2h&c=my_campaign  
&expires=1689695615
```

署名用のJSONオブジェクトの例（空白の除去前）：

```json
[
	["link_domain","yourbrand.onelink.me"],
	["link_path","qswl"],
	["pid","mediasource_int"],
	["af_siteid","my_site"],
	["clickid","12345"],
	["expires","1689695615"]
]
```

署名用のJSONオブジェクトの例（空白の除去後）：

```json
[["link_domain","yourbrand.onelink.me"],["link_path","qswl"],["pid","mediasource_int"],["template-id","qswl"],["af_siteid","my_site"],["clickid","12345"],["expires","1689695615"]]
```

署名を追加した最終的なクリックURL：

```http
https://yourbrand.onelink.me/qsWL?pid=mediasource_int&advertising_id=12345678-1234-1234-1234-123456789012  
&af_ad_type=video&af_adset=MMP&af_siteid=my_site&af_viewthrough_lookback=2h&c=my_campaign  
&expires=1689695615  
&signature_v2=WIfCmfLAPSsVrBTqCqfihMeLCnbE4dIAlhHF84WsiWA
```

</Accordion>

<div id="code-examples" />

### コード例

<div id="signingsupportedparamsjson" />

<Accordion title="signing-supported-params.json">

```json
[
  {"index":1, "name":"pid", "mandatory":true},
  {"index":2, "name":"af_prt", "mandatory":false},
  {"index":3, "name":"af_siteid", "mandatory":true},
  {"index":4, "name":"clickid", "mandatory":true},
  {"index":5, "name":"expires", "mandatory":true},
  {"index":6, "name":"af_engagement_type", "mandatory":false},
  {"index":7, "name":"af_click_lookback", "mandatory":false},
  {"index":8, "name":"af_viewthrough_lookback", "mandatory":false},
  {"index":9, "name":"af_reengagement_window", "mandatory":false},
  {"index":10, "name":"is_retargeting", "mandatory":false},
  {"index":11, "name":"af_ip", "mandatory":false},
  {"index":12, "name":"advertising_id", "mandatory":false},
  {"index":13, "name":"oaid", "mandatory":false},
  {"index":14, "name":"fire_advertising_id", "mandatory":false},
  {"index":15, "name":"idfa", "mandatory":false},
  {"index":16, "name":"idfv", "mandatory":false}
]
```

</Accordion>

<div id="signatureexamplego" />

<Accordion title="signature-example.go">

```json
package main

import (
	"crypto/hmac"
	"crypto/sha256"
	"encoding/base64"
	"encoding/json"
	"errors"
	"fmt"
	"io"
	"net/url"
	"os"
	"strings"
	"time"
)

type Param struct {
	Name      string
	Mandatory bool
}

func LoadSupportedParams() ([]Param, error) {
	path := "./signing-supported-params.json"
	jsonFile, _ := os.Open(path)
	defer jsonFile.Close()
	byteValue, err := io.ReadAll(jsonFile)
	if err != nil {
		return nil, errors.New("failed loading " + path)
	}
	var params []Param
	_ = json.Unmarshal(byteValue, &params)
	return params, nil
}

func computeHmac256(message, secret string) (res string, errResult error) {
	defer func() {
		if r := recover(); r != nil {
			errResult = r.(error)
			fmt.Println("failed to invoke ComputeHmac256. err: %+v", errResult)
			res = ""
			return
		}
	}()

	key := []byte(secret)
	h := hmac.New(sha256.New, key)
	h.Write([]byte(message))
	return base64.URLEncoding.WithPadding(base64.NoPadding).EncodeToString(h.Sum(nil)), nil
}

// this function accepts a click url, a ttl for the click in seconds, and the list of supported params
// the function:
// 1. adds the expiration to the click based on the provided ttl
// 2. builds a json for the signature
// 3. create an HMAC256 signature
// 4. adds the signature to the click url
func signURLV2(originalURL string, secret string, clickTtlSeconds int64, supportedParams []Param) (signedURL string, err error) {

	//add an expiration to the click
	expires := time.Now().UTC().Unix() + clickTtlSeconds
	urlWithExpired := fmt.Sprintf("%s%s%d", originalURL, "&expires=", expires)

	//parse the url
	parsedURL, err := url.Parse(urlWithExpired)
	if err != nil {
		return "", errors.New("failed parsing URL")
	}

	//build a json from the url
	jsonStr, err := buildJSONFromURLV2(parsedURL, supportedParams)
	if err != nil {
		return "", err
	}

	//create a signature
	signatureV2, err := computeHmac256(jsonStr, secret)
	if err != nil {
		fmt.Println("Failed to computeHMAC256 for url %s. err: %+v", jsonStr, err)
		return "", errors.New("fail to computeHMAC256 for url")
	}

	//add the signature to the url
	signedURL = fmt.Sprintf("%s%s%s", urlWithExpired, "&signature_v2=", signatureV2)

	return signedURL, nil

}

// this function builds a json from a given click url.
// It returns a string representation of the json ready to be signed.
func buildJSONFromURLV2(parsedURL *url.URL, supportedParams []Param) (string, error) {
	//initiate an empty json in the structure [[key-1,val-1],[key-2,val-2]...[key-n,val-n]]
	var jsonData [][2]string

	//add the url host domain to the json
	domain := parsedURL.Host
	param := [2]string{"link_domain", domain}
	jsonData = append(jsonData, param)

	//add the path (app-id or template-id) to the json
	path := parsedURL.Path
	if len(path) > 1 {
		param := [2]string{"link_path", path[1:]}
		jsonData = append(jsonData, param)
	}

	//loop over the ordered list of supported parameters and add them to the json
	for i := 0; i <len(supportedParams); i++ {name := supportedParams[i].Name val := parsedURL.Query().Get(name) if len(val) > 0 {
			param := [2]string{name, val}
			jsonData = append(jsonData, param)
		} else if supportedParams[i].Mandatory {
			return "", errors.New("missing mandatory param: " + name)
		}
	}

	//generate string representation of the json object
	jsonObj, _ := json.Marshal(jsonData)
	return strings.ToLower(string(jsonObj)), nil
}

func main() {

	supportedParams, err := LoadSupportedParams()
	if err != nil {
		fmt.Println("Error: ", err)
		os.Exit(1)
	}

	var secretKey = "tqJU4Qd/eFTEWfqW7KCG9asDO0bmZoFzv8GY3VPSPAM="
	var clickTtlSeconds int64 = 60
	var originalUrl = "https://yourbrand.onelink.me/qsWL?pid=mediasource_int&advertising_id=12345678-1234-1234-1234-123456789012&clickid=1234&af_ad_type=video&af_adset=MMP&af_siteid=my_site&af_viewthrough_lookback=2h&c=my_campaign"

	fmt.Println("Original URL: ", originalUrl)

	signedUrl, err := signURLV2(originalUrl, secretKey, clickTtlSeconds, supportedParams)
	if err != nil {
		fmt.Println("Error: ", err)
		os.Exit(1)
	} else {
		fmt.Println("Signed URL: ", signedUrl)
	}
}
```

</Accordion>

<div id="click-signature-apis" />

## クリック署名API

AppsFlyerは、アドネットワークがクリック署名の処理を管理・テストするためのAPIを提供しています。以下のAPI一覧と、各APIの使用に必要な情報を説明する後続のセクションを参照してください。 

<div id="click-signature-apis-1" />

#### クリック署名API

| APIメソッド | 説明 |
| --- | --- |
| <Anchor target="_blank" href="https://dev.appsflyer.com/hc/reference/click-signing-secret-post">シークレットキーの生成</Anchor> | 署名に使用するシークレットキーを生成します。 |
| <Anchor target="_blank" href="https://dev.appsflyer.com/hc/reference/click-signing-secret-delete">シークレットキーの無効化</Anchor> | 漏えいなどによって安全性が損なわれたシークレットキーを無効にします。 |
| <Anchor target="_blank" href="https://dev.appsflyer.com/hc/reference/click-signing-test-post">テスト</Anchor> | クリックを1件ずつ送信し、署名をテストします。 |
| <Anchor target="_blank" href="https://dev.appsflyer.com/hc/reference/click-signing-config-update-put">モードの設定</Anchor> | クリック署名のモードを設定します。<ul><li>**disabled**（無効、デフォルト）：クリック署名の検証を行いません。</li><li>**report-only**（レポートのみ、テスト用）：AppsFlyerはクリック署名を検証しますが、署名が無効でもクリックをブロックしません。アドネットワークは、**レポートAPI**で、検証に成功・失敗したクリックの統計を取得できます。本番環境や実際のトラフィックに影響を与えずにクリック署名をテストする場合に使用します。</li><li>**enabled：** AppsFlyerは、署名が無効または付いていないクリックをブロックします。</li></ul> |
| <Anchor target="_blank" href="https://dev.appsflyer.com/hc/reference/click-signing-config-circuit-breaker-put">サーキットブレーカーの設定</Anchor> | クリックが大量にブロックされることからアドネットワークを保護する、サーキットブレーカーのモードを設定します。<ul><li>**enabled**（有効、デフォルト）：Protect360が大量のクリックを無効と判定した場合、誤ってブロックされている可能性を考慮し、アドネットワークを保護するために以下の処理を行います。<ul><li>モード設定APIで設定する動作モードが、レポートのみモードに切り替わります。</li><li>アドネットワークにメール通知が送られ、クリック署名APIが正しく設定されているか確認を促します。</li></ul></li><li>**disabled**：ブロックの割合が異常に高くても、Protect360は無効と判定したすべてのクリックのブロックを継続します。</li></ul> |
| <Anchor target="_blank" href="https://dev.appsflyer.com/hc/reference/click-signing-config-get">設定の取得</Anchor> | 現在のモードと、有効なシークレットキーのIDを取得します。 |
| <Anchor target="_blank" href="https://dev.appsflyer.com/hc/reference/click-signing-report-get">レポート</Anchor> | **report-only**（レポートのみ）または**enabled**（有効）モードで、直近3日間の検証に成功・失敗したクリックの統計を取得します。本番環境や実際のトラフィックに影響を与えずにクリック署名をテストする場合に使用します。 |
| <Anchor target="_blank" href="https://dev.appsflyer.com/hc/reference/click-signing-config-excluded-apps-add">アプリの除外</Anchor> | クリック署名の対象から除外するアプリIDを設定します。 |
| <Anchor target="_blank" href="https://dev.appsflyer.com/hc/reference/click-signing-config-excluded-apps-delete">除外したアプリの復帰</Anchor> | クリック署名の対象から除外したアプリIDを、再び対象に戻します。 |

<div id="legacy-versions" />

## 旧バージョン

以下は参考情報として掲載している旧バージョンです。使用しないでください。

<div id="v1-legacy" />

<Accordion title="V1 ｜ 旧バージョン">

<div id="generate-secret-key-method" />

### シークレットキー生成API

<div id="generate-secret-key-basics" />

<Accordion title="シークレットキー生成APIの基本仕様">

<table><thead><tr><th>区分</th><th>項目</th><th><span>説明</span></th></tr></thead><tbody><tr><td rowspan="3">リクエスト</td><td>HTTPメソッド</td><td><code>POST</code></td></tr><tr><td>パス</td><td><span><code>{"https://hq1.appsflyer.com/api/p360-click-signing/secret?ttlHours=<ttlHours>"}</code></span></td></tr><tr><td>Authorizationヘッダー </td><td><ul><li>Authorizationヘッダーは必須で、Bearerトークンを指定します。 </li><li>管理者は、管理画面で次の手順によりトークンを取得できます。<a href="/marketers/ja/docs/managing-appsflyer-tokens" target="_blank">メールアドレスのドロップダウンメニュー &gt; ［APIトークン］を開き、V2.0トークンを取得します。</a> </li></ul></td></tr><tr><td>レスポンス</td><td>取得結果</td><td>シークレットキーがJSON形式で返されます。</td></tr><tr><td> </td><td>利用上限</td><td>同時に有効にできるシークレットキーは、最大2つです。</td></tr></tbody></table>

</Accordion>

<div id="api-request" />

<Accordion title="APIリクエスト">

**メソッド**

```http
POST https://hq1.appsflyer.com/api/p360-click-signing/secret?ttlHours=<ttlHours>
```

<div id="parameters" />

#### パラメータ

| パラメータ | 説明 |
| --- | --- |
| ttlHours | <ul><li>シークレットキーの有効期間。時間単位で、1～1440時間を指定できます。</li><li>デフォルトは36時間です。</li></ul> |

</Accordion>

<div id="json-response" />

<Accordion title="JSONレスポンス">

| **キー** | **説明** |
| --- | --- |
| secret-key-id | シークレットキーのID。 |
| secret key | クリック署名に使用するシークレットキー。 |
| expiration | ミリ秒単位のエポック時刻。 |

</Accordion>

<div id="generate-secret-key-curl-example-and-response" />

<Accordion title="シークレットキー生成のcurl例とレスポンス">

**curlリクエスト**

```bash
curl --location --request POST 'https://hq1.appsflyer.com/api/p360-click-signing/secret?ttlHours=36' \
-H 'Authorization: Bearer {API V2.0 token available to the admin in the dashboard.}'
```

**JSONレスポンス**

```json
{
	"secret-key-id": "59ad6547-affc-45eb-a6c9-9805f88ee755",
	"secret-key": "zGW6Rhrmb8+vuhHtL/Kp6rW5Ci9PNsjH1J5MGO9SIeg=",
	"expiration": 1610533263
}
```

</Accordion>

<div id="http-response-codes" />

<Accordion title="HTTPレスポンスコード">

<div id="response-codes" />

#### レスポンスコード

| コード | メッセージ | 説明 |
| --- | --- | --- |
| 200 | OK |  |
| 401 | Not authorized | Authorizationヘッダーが無効、または指定されていません。 |

</Accordion>

<div id="revoke-secret-key-method" />

### シークレットキー無効化API

<div id="revoke-secrete-key-basics" />

<Accordion title="シークレットキー無効化APIの基本仕様">

<table><thead><tr><th>区分</th><th>項目</th><th><span>説明</span></th></tr></thead><tbody><tr><td rowspan="3">リクエスト</td><td>HTTPメソッド</td><td><code>DELETE</code></td></tr><tr><td>パス</td><td><span><code>{"https://hq1.appsflyer.com/api/p360-click-signing/secret/<secret-id>"}</code></span></td></tr><tr><td>Authorizationヘッダー </td><td><ul><li>Authorizationヘッダーは必須で、Bearerトークンを指定します。 </li><li>管理者は、管理画面で次の手順によりトークンを取得できます。<a href="/marketers/ja/docs/managing-appsflyer-tokens" target="_blank">メールアドレスのドロップダウンメニュー &gt; ［APIトークン］を開き、V2.0トークンを取得します。</a> </li></ul></td></tr><tr><td>レスポンス</td><td>取得結果</td><td>空のレスポンス</td></tr></tbody></table>

</Accordion>

<Accordion title="APIリクエスト">

**メソッド**

```http
DELETE https://hq1.appsflyer.com/api/p360-click-signing/secret/<secret-id>
```

<div id="parameters-1" />

#### パラメータ

| パラメータ | 説明 |
| --- | --- |
| secret-id | 無効にするシークレットキーのID。 |

</Accordion>

<div id="generate-secret-key-curl-example-and-response::5a4174fc" />

<Accordion title="シークレットキー生成のcurl例とレスポンス">

**curlリクエスト**

```bash
curl --location --request DELETE 'https://hq1.appsflyer.com/api/p360-click-signing/secret/59ad6547-affc-45eb-a6c9-9805f88ee755' \
-H 'Authorization: Bearer {API V2.0 token available to the admin in the dashboard.}'
```

</Accordion>

<div id="http-response-codes::7dc4ee64" />

<Accordion title="HTTPレスポンスコード">

<div id="response-codes-1" />

#### レスポンスコード

| コード | メッセージ | 説明 |
| --- | --- | --- |
| 200 | OK |  |
| 401 | Not authorized | Authorizationヘッダーが無効、または指定されていません。 |

</Accordion>

<div id="test-method" />

### テストAPI

<div id="test-basics" />

<Accordion title="テストAPIの基本仕様">

<table><thead><tr><th>区分</th><th>項目</th><th><span>説明</span></th></tr></thead><tbody><tr><td rowspan="3">リクエスト</td><td>HTTPメソッド</td><td><code>POST</code></td></tr><tr><td>パス</td><td><span>https://hq1.appsflyer.com/api/p360-click-signing/test</span></td></tr><tr><td>Authorizationヘッダー </td><td><ul><li>Authorizationヘッダーは必須で、Bearerトークンを指定します。 </li><li>管理者は、管理画面で次の手順によりトークンを取得できます。<a href="/marketers/ja/docs/managing-appsflyer-tokens" target="_blank">メールアドレスのドロップダウンメニュー &gt; ［APIトークン］を開き、V2.0トークンを取得します。</a> </li></ul></td></tr><tr><td>レスポンス</td><td>取得結果</td><td>JSON形式で返されます。</td></tr></tbody></table>

</Accordion>

<div id="api-request::b2432cce" />

<Accordion title="APIリクエスト">

**メソッド**

```http
POST https://hq1.appsflyer.com/api/p360-click-signing/test
```

<div id="parameters-2" />

#### パラメータ

| パラメータ | 説明 |
| --- | --- |
| url | テストするクリックURL（署名を含む）。 |

</Accordion>

<div id="json-response::cd966b82" />

<Accordion title="JSONレスポンス">

| **キー** | **説明** |
| --- | --- |
| test-status | PassedまたはFailed。 |
| message | テストが失敗した理由。例：<ul><li>Missing signature（署名なし）</li><li>Invalid signature（無効な署名）</li><li>Expired（有効期限切れ）</li></ul> |

</Accordion>

<div id="test-curl-example-and-response" />

<Accordion title="テストのcurl例とレスポンス">

**curlリクエスト**

```bash
curl --location --request POST 'https://hq1.appsflyer.com/api/p360-click-signing/test' \
-H 'Authorization: Bearer {API V2.0 token available to the admin in the dashboard.}' \
--header 'Content-Type: application/json' \
--data-raw '{
   "url": "https://app.appsflyer.com/com.app.id?pid=adnetwork_int&c=my_campaign&clickid=sdkfjasksjskdfj9845weh&af_site_id=12345&expires=1597657118&signature=8fnDVzZP_WRZnv3KNJaREOEfvB5p9oRc_XlKEvUo8gk"
}'
```

**JSONレスポンス**

```json
{
	"test-status":"Passed / Failed",
	"message": "Invalid signature"
}
```

</Accordion>

<div id="http-response-codes::22d1011c" />

<Accordion title="HTTPレスポンスコード">

<div id="response-codes-2" />

#### レスポンスコード

| コード | メッセージ | 説明 |
| --- | --- | --- |
| 200 | OK |  |
| 401 | Not authorized | Authorizationヘッダーが無効、または指定されていません。 |

</Accordion>

<div id="configure-mode-method" />

### モード設定API

<div id="configure-mode-basics" />

<Accordion title="モード設定APIの基本仕様">

<table><thead><tr><th>区分</th><th>項目</th><th><span>説明</span></th></tr></thead><tbody><tr><td rowspan="3">リクエスト</td><td>HTTPメソッド</td><td><code>POST</code></td></tr><tr><td>パス</td><td> <span>https://hq1.appsflyer.com/api/p360-click-signing/config/</span><span><span><strong>mode/&lt;mode&gt;</strong></span></span> </td></tr><tr><td>Authorizationヘッダー </td><td><ul><li>Authorizationヘッダーは必須で、Bearerトークンを指定します。 </li><li>管理者は、管理画面で次の手順によりトークンを取得できます。<a href="/marketers/ja/docs/managing-appsflyer-tokens" target="_blank">メールアドレスのドロップダウンメニュー &gt; ［APIトークン］を開き、V2.0トークンを取得します。</a> </li></ul></td></tr><tr><td>レスポンス</td><td>取得結果</td><td>JSON形式で返されます。</td></tr></tbody></table>

</Accordion>

<Accordion title="APIリクエスト">

**メソッド**

```http
POST https://hq1.appsflyer.com/api/p360-click-signing/config/mode/<mode>
```

<div id="parameters-3" />

#### パラメータ

| パラメータ | 説明 |
| --- | --- |
| mode | 指定できる値：<ul><li>enabled<br />**注意：** レポートのみモードで数時間動作させ、レポートで設定が正しいことと、すべてのクリックが署名検証に成功していることを確認してから、モードをenabledに設定してください。</li><li>disabled</li><li>report-only</li></ul> |

</Accordion>

<div id="configure-mode-curl-example" />

<Accordion title="モード設定のcurl例">

**curlリクエスト**

```bash
curl --location --request POST 'https://hq1.appsflyer.com/api/p360-click-signing/config/mode/report-only' \
-H 'Authorization: Bearer {API V2.0 token available to the admin in the dashboard.}'
```

</Accordion>

<div id="http-response-codes::b3328f8b" />

<Accordion title="HTTPレスポンスコード">

<div id="response-codes-3" />

#### レスポンスコード

| コード | メッセージ | 説明 |
| --- | --- | --- |
| 200 | OK |  |
| 400 | Bad request | 無効なモードが指定されています。 |
| 401 | Not authorized | Authorizationヘッダーが無効、または指定されていません。 |

</Accordion>

<div id="configure-circuit-breaker-method" />

### サーキットブレーカー設定API

<div id="configure-circuit-breaker-basics" />

<Accordion title="サーキットブレーカー設定APIの基本仕様">

<table><thead><tr><th>区分</th><th>項目</th><th><span>説明</span></th></tr></thead><tbody><tr><td rowspan="3">リクエスト</td><td>HTTPメソッド</td><td><code>POST</code></td></tr><tr><td>パス</td><td><span>https://hq1.appsflyer.com/p360-click-signing/config/circuit-breaker</span></td></tr><tr><td>Authorizationヘッダー </td><td><ul><li>Authorizationヘッダーは必須で、Bearerトークンを指定します。 </li><li>管理者は、管理画面で次の手順によりトークンを取得できます。<a href="/marketers/ja/docs/managing-appsflyer-tokens" target="_blank">メールアドレスのドロップダウンメニュー &gt; ［APIトークン］を開き、V2.0トークンを取得します。</a> </li></ul></td></tr><tr><td>レスポンス</td><td>取得結果</td><td><span>HTTPステータス</span></td></tr></tbody></table>

</Accordion>

<div id="api-request::ef73eae0" />

<Accordion title="APIリクエスト">

**メソッド**

```http
POST https://hq1.appsflyer.com/p360-click-signing/config/circuit-breaker
```

<div id="request-body-json" />

#### リクエストボディのJSON

| パラメータ | 説明 |
| --- | --- |
| status | <ul><li>enabled</li><li>disabled</li></ul> |

</Accordion>

<div id="configure-circuit-breaker-curl-example-and-response" />

<Accordion title="サーキットブレーカー設定のcurl例とレスポンス">

**curlリクエスト**

```bash
curl --location --request POST 'https://hq1.appsflyer.com/api/p360-click-signing/config/circuit-breaker' \
-H 'Authorization: Bearer {API V2.0 token available to the admin in the dashboard.}'
--data-raw '{
"status":"enabled"
}'
```

</Accordion>

<div id="http-response-codes::d35e3a62" />

<Accordion title="HTTPレスポンスコード">

<div id="response-codes-4" />

#### レスポンスコード

| コード | メッセージ | 説明 |
| --- | --- | --- |
| 200 | OK |  |
| 400 | Bad request | 無効なステータスが指定されています。 |
| 401 | Not authorized | Authorizationヘッダーが無効、または指定されていません。 |

</Accordion>

<div id="get-configuration-method" />

### 設定取得API

<div id="get-configuration-basics" />

<Accordion title="設定取得APIの基本仕様">

<table><thead><tr><th>区分</th><th>項目</th><th><span>説明</span></th></tr></thead><tbody><tr><td rowspan="3">リクエスト</td><td>HTTPメソッド</td><td><code>GET</code></td></tr><tr><td>パス</td><td><span>https://hq1.appsflyer.com/api/p360-click-signing/config</span></td></tr><tr><td>Authorizationヘッダー </td><td><ul><li>Authorizationヘッダーは必須で、Bearerトークンを指定します。 </li><li>管理者は、管理画面で次の手順によりトークンを取得できます。<a href="/marketers/ja/docs/managing-appsflyer-tokens" target="_blank">メールアドレスのドロップダウンメニュー &gt; ［APIトークン］を開き、V2.0トークンを取得します。</a> </li></ul></td></tr><tr><td>レスポンス</td><td>取得結果</td><td>JSON形式で返されます。</td></tr></tbody></table>

</Accordion>

<div id="api-request::a2a93b39" />

<Accordion title="APIリクエスト">

**メソッド**

```http
GET https://hq1.appsflyer.com/api/p360-click-signing/config
```

</Accordion>

<div id="json-response::fee92c" />

<Accordion title="JSONレスポンス">

| **キー** | **説明** |
| --- | --- |
| mode | 以下のいずれか：<ul><li>enabled</li><li>disabled</li><li>report-only</li></ul> |
| circuit-breaker-config | **status**を含むJSONオブジェクト。値は以下のいずれかです。<ul><li>enabled</li><li>disabled</li></ul> |
| active-key-ids | 有効なキーを含むJSON配列：<ul><li>**secret-key-id**：ランダムに生成されたシークレットキーのID。</li><li>**expiration**：シークレットキーの有効期限を示す、ミリ秒単位のエポック時刻。</li></ul> |
| excluded-app-ids | 除外対象のapp-idsを含むJSON配列。 |

</Accordion>

<div id="get-configuration-curl-example-and-response" />

<Accordion title="設定取得のcurl例とレスポンス">

**curlリクエスト**

```bash
curl --location --request GET 'https://hq1.appsflyer.com/api/p360-click-signing/config' \
-H 'Authorization: Bearer {API V2.0 token available to the admin in the dashboard.}'
```

**JSONレスポンス**

```json
{
	"mode": "report-only",
	"active-key-ids": [
		{
			"secret-key-id": "59ad6547-affc-45eb-a6c9-9805f88ee755",
			"expiration": 1610533263
		}
	],
	"excluded-app-ids": [
		"app-id-1", 	"app-id-2"
	]

}
```

</Accordion>

<Accordion title="HTTPレスポンスコード">

<div id="response-codes-5" />

#### レスポンスコード

| コード | メッセージ | 説明 |
| --- | --- | --- |
| 200 | OK |  |
| 401 | Not authorized | Authorizationヘッダーが無効、または指定されていません。 |

</Accordion>

<div id="report-method" />

### レポートAPI

<div id="report-basics" />

<Accordion title="レポートAPIの基本仕様">

<table><thead><tr><th>区分</th><th>項目</th><th><span>説明</span></th></tr></thead><tbody><tr><td rowspan="3">リクエスト</td><td>HTTPメソッド</td><td><code>GET</code></td></tr><tr><td>パス</td><td><span>https://hq1.appsflyer.com/api/p360-click-signing/report</span></td></tr><tr><td>Authorizationヘッダー </td><td><ul><li>Authorizationヘッダーは必須で、Bearerトークンを指定します。 </li><li>管理者は、管理画面で次の手順によりトークンを取得できます。<a href="/marketers/ja/docs/managing-appsflyer-tokens" target="_blank">メールアドレスのドロップダウンメニュー &gt; ［APIトークン］を開き、V2.0トークンを取得します。</a> </li></ul></td></tr><tr><td>レスポンス</td><td>取得結果</td><td>CSV形式で返されます。</td></tr></tbody></table>

</Accordion>

<div id="api-request::b28cedb0" />

<Accordion title="APIリクエスト">

**メソッド**

```http
GET https://hq1.appsflyer.com/api/p360-click-signing/report
```

<div id="parameters-4" />

#### パラメータ

<table><thead><tr><th>パラメータ</th><th>説明</th></tr></thead><tbody><tr><td>start-date</td><td>レポートの対象期間の開始日時。形式：yyyy-mm-ddThh</td></tr><tr><td>end-date</td><td><span>レポートの対象期間の終了日時。形式：yyyy-mm-ddThh</span></td></tr><tr><td colspan="2"><span>start-dateとend-dateは、<strong>両方を指定する</strong>か、<strong>どちらも指定しない</strong>かのいずれかにする必要があります。開始日時と終了日時を指定しない場合、過去24時間の結果が表示されます。</span></td></tr></tbody></table>

</Accordion>

<div id="csv-response" />

<Accordion title="CSVレスポンス">

| **列** | **説明** |
| --- | --- |
| time | クリックの発生日時。形式：yyyy-mm-ddThh |
| total\_clicks | 対象期間中のクリックの総数 |
| valid\_clicks | 対象期間中の有効なクリック数 |
| missing\_signature | 対象期間中の署名が付いていないクリック数 |
| expired\_clicks | 対象期間中の有効期限が切れたクリック数 |
| invalid\_signature | 対象期間中の署名が無効なクリック数 |
| no\_active\_secrets | システム内に有効なシークレットキーがないために拒否されたクリック数（通常、レポートのみモードで発生）。 |

</Accordion>

<div id="test-curl-example-and-response::66e922" />

<Accordion title="テストのcurl例とレスポンス">

**curlリクエスト**

```bash
curl --location --request GET 'https://hq1.appsflyer.com/api/p360-click-signing/report?start-date=2021-01-07T07&end-date=2021-01-17T12' \
-H 'Authorization: Bearer {API V2.0 token available to the admin in the dashboard.}' \
```

**CSVレスポンス**

| **time** | **total\_clicks** | **valid\_clicks** | **missing\_signature** | **expired\_clicks** | **invalid\_signature** | **no\_active\_signatures** |
| --- | --- | --- | --- | --- | --- | --- |
| 2021-01-17T07 | 928082156 | 928082156 | 0 | 0 | 0 | 0 |
| 2021-01-17T08 | 923796132 | 923796132 | 0 | 0 | 0 | 0 |
| 2021-01-17T09 | 917541373 | 917541373 | 0 | 0 | 0 | 0 |
| 2021-01-17T10 | 909977064 | 909977064 | 0 | 0 | 0 | 0 |
| 2021-01-17T11 | 965104299 | 965104299 | 0 | 0 | 0 | 0 |
| 2021-01-17T12 | 975134824 | 975134824 | 0 | 0 | 0 | 0 |

</Accordion>

<Accordion title="HTTPレスポンスコード">

<div id="response-codes-6" />

#### レスポンスコード

| コード | メッセージ | 説明 |
| --- | --- | --- |
| 200 | OK |  |
| 401 | Not authorized | Authorizationヘッダーが無効、または指定されていません。 |

</Accordion>

<div id="exclude-app-method" />

### アプリ除外API

<div id="exclude-app-method-basics" />

<Accordion title="アプリ除外APIの基本仕様">

<table><thead><tr><th>区分</th><th>項目</th><th><span>説明</span></th></tr></thead><tbody><tr><td rowspan="3">リクエスト</td><td>HTTPメソッド</td><td><code>POST</code></td></tr><tr><td>パス</td><td> <span>https://hq1.appsflyer.com/api/p360-click-signing/config/</span><span><span><strong>excluded-app/&lt;app-id&gt;</strong></span></span> </td></tr><tr><td>Authorizationヘッダー </td><td><ul><li>Authorizationヘッダーは必須で、Bearerトークンを指定します。 </li><li>管理者は、管理画面で次の手順によりトークンを取得できます。<a href="/marketers/ja/docs/managing-appsflyer-tokens" target="_blank">メールアドレスのドロップダウンメニュー &gt; ［APIトークン］を開き、V2.0トークンを取得します。</a> </li></ul></td></tr><tr><td>レスポンス</td><td>取得結果</td><td>空のレスポンス</td></tr></tbody></table>

</Accordion>

<div id="api-request::1ede8b9c" />

<div id="api-request::1054abca" />

<Accordion title="APIリクエスト">

**メソッド**

```http
POST https://hq1.appsflyer.com/api/p360-click-signing/config/excluded-app/<app-id>
```

<div id="parameters-5" />

#### パラメータ

| パラメータ | 説明 |
| --- | --- |
| app-id | クリック署名の検証対象から除外するアプリのID。 |

</Accordion>

<div id="exclude-app-curl-example" />

<Accordion title="アプリ除外のcurl例">

**curlリクエスト**

```bash
curl --location --request POST 'https://hq1.appsflyer.com/api/p360-click-signing/config/excluded-app/appname.com' \
-H 'Authorization: Bearer {API V2.0 token available to the admin in the dashboard.}'
```

</Accordion>

<div id="http-response-codes::90a409c" />

<Accordion title="HTTPレスポンスコード">

<div id="response-codes-7" />

#### レスポンスコード

| コード | メッセージ | 説明 |
| --- | --- | --- |
| 200 | OK |  |
| 401 | Not authorized | Authorizationヘッダーが無効、または指定されていません。 |

</Accordion>

<div id="remove-excluded-app-method" />

### 除外したアプリの復帰API

<div id="remove-excluded-app-method-basics" />

<Accordion title="除外したアプリの復帰APIの基本仕様">

<table><thead><tr><th>区分</th><th>項目</th><th><span>説明</span></th></tr></thead><tbody><tr><td rowspan="3">リクエスト</td><td>HTTPメソッド</td><td><code>DELETE</code></td></tr><tr><td>パス</td><td> <span>https://hq1.appsflyer.com/api/p360-click-signing/config/</span><span><span><strong>excluded-app/&lt;app-id&gt;</strong></span></span> </td></tr><tr><td>Authorizationヘッダー </td><td><ul><li>Authorizationヘッダーは必須で、Bearerトークンを指定します。 </li><li>管理者は、管理画面で次の手順によりトークンを取得できます。<a href="/marketers/ja/docs/managing-appsflyer-tokens" target="_blank">メールアドレスのドロップダウンメニュー &gt; ［APIトークン］を開き、V2.0トークンを取得します。</a> </li></ul></td></tr><tr><td>レスポンス</td><td>取得結果</td><td>空のレスポンス</td></tr></tbody></table>

</Accordion>

<div id="api-request::3f5b6d35" />

<div id="api-request::9504d16f" />

<Accordion title="APIリクエスト">

**メソッド**

```http
DELETE https://hq1.appsflyer.com/api/p360-click-signing/config/excluded-app/<app-id>
```

<div id="parameters-6" />

#### パラメータ

| パラメータ | 説明 |
| --- | --- |
| app-id | クリック署名の検証対象の除外リストから削除するアプリのID。 |

</Accordion>

<div id="remove-excluded-app-curl-example" />

<Accordion title="除外したアプリの復帰のcurl例">

**curlリクエスト**

```bash
curl --location --request DELETE 'https://hq1.appsflyer.com/api/p360-click-signing/config/excluded-app/appname.com' \
-H 'Authorization: Bearer {API V2.0 token available to the admin in the dashboard.}'
```

</Accordion>

<div id="http-response-codes::8454f45d" />

<div id="http-response-codes::7991b66" />

<div id="http-response-codes::b5e059da" />

<Accordion title="HTTPレスポンスコード">

<div id="response-codes-8" />

#### レスポンスコード

| コード | メッセージ | 説明 |
| --- | --- | --- |
| 200 | OK |  |
| 401 | Not authorized | Authorizationヘッダーが無効、または指定されていません。 |

</Accordion>

<div id="code-sample" />

<Accordion title="コードサンプル">

```java
package sign;

import javax.crypto.Mac;
import javax.crypto.spec.SecretKeySpec;
import java.security.InvalidKeyException;
import java.security.NoSuchAlgorithmException;
import java.util.Base64;

.
.
.

String clickUrl = "https://app.appsflyer.com/com.app.id?pid=adnetwork_int&c=my_campaign&clickid=sdkfjasksjskdfj9845weh&af_site_id=12345";
String secretKey = "secret_key"; 
int ttlMinutes = 5;

//add expiration to the click URL
long expiration = System.currentTimeMillis() + (60000L * ttlMinutes);
clickUrl += "&expires="+expiration;

//create a SecretKey object from the given key string
SecretKeySpec signingKey = new SecretKeySpec(secretKey.getBytes(), "HmacSHA256");
Mac mac = Mac.getInstance("HmacSHA256");
mac.init(signingKey);

//generate a signature from the click url and encode it with base64 without padding
String generatedSignature =     
Base64.getUrlEncoder().withoutPadding().encodeToString(mac.doFinal(clickUrl.getBytes()));

//add the signature to the click URL
String signedClickUrl = clickUrl + "&signature=" + generatedSignature;
```

</Accordion>

</Accordion>

<div id="additional-information" />

## 補足情報

<div id="troubleshooting" />

<Accordion title="トラブルシューティング">

1時間のクリックの90%超が署名検証に失敗すると、AppsFlyerはクリック署名の検証を停止し、レポートのみモードに戻ります。

これは、技術的な問題によってビジネスに影響が及ぶのを防ぎ、異常の原因を調査できるようにするためです。

* 署名が想定どおりに動作し、クリックが正しくブロックされている場合は、[サーキットブレーカー設定APIでサーキットブレーカーを無効にしてください。](/docs/click-signing-for-ad-networks#サーキットブレーカー設定api)
* クリックが誤ってブロックされている場合：
  1. [設定取得API](/docs/click-signing-for-ad-networks#設定取得api)でクリック署名の設定を確認し、有効なシークレットキーがあることを確認してください。
  2. [クリック署名レポート](/docs/click-signing-for-ad-networks#レポートapi)でブロックされたクリックの詳細を取得し、無効なクリックの流入元（代理店IDやアプリID）と理由を調査してください。
* 標準とは異なる連携方法が原因で、特定のアプリに問題がある場合は、[アプリ除外APIでそのアプリをクリック署名の検証対象から除外してください。](/docs/click-signing-for-ad-networks#アプリ除外api)
* 設定に問題がある場合：
  1. レポートのみモードでの動作を継続します。
  2. 自社側のクリック署名の処理を修正します。
  3. [クリック署名レポート](/docs/click-signing-for-ad-networks#レポートapi)で結果を確認し、クリックが想定どおりに検証されるようになったら、署名検証を再び有効にします。

</Accordion>

<div id="faq" />

<Accordion title="よくある質問">

| **Q：本番環境に影響を与えずにクリック署名をテストする方法はありますか？**<br /><br />**A**：以下の2つの方法があります。<ol><li>[テストAPI](/docs/click-signing-for-ad-networks#テストapi)を使用します。開発段階で、クリックの署名を1件ずつテストする場合に適しています。</li><li>レポートのみモードを使用します。レポートのみモードでは、本番環境のクリックの署名を検証し、ブロックの対象となるクリックを確認できますが、無効なクリックを実際にブロックすることはありません。そのため、実際のトラフィックに影響を与えずに、クリック署名が正しく動作するかテストできます。</li></ol> |
| --- |
| **Q：APIトークンとシークレットキーの違いは何ですか？**<br /><br />**A**：**APIトークン**：クリック署名APIの認証と実行に使用します。アドネットワークごとに1つだけ存在します。 <Anchor target="_blank" href="/marketers/ja/docs/managing-appsflyer-tokens">AppsFlyer API V2.0トークン</Anchor>は、管理者から取得する必要があります。<br /><br />**シークレットキー**：署名の生成に使用します。[シークレットキー生成API](/docs/click-signing-for-ad-networks#シークレットキー生成api)で生成できます。新しいシークレットキーの生成は、アドネットワーク自身が行う必要があります。詳しくは、[仕様のセクション](/docs/click-signing-for-ad-networks#traits)を参照してください。 |
| **Q：特定のキャンペーンにだけクリック署名を適用できますか？**<br /><br />**A**：いいえ。クリック署名は、そのアドネットワークのすべてのクリックに適用されます。特定のアプリを対象から除外することはできますが、特定のキャンペーンだけを除外することはできません。 |

</Accordion>

<div id="traits" />

<Accordion title="仕様">

| 項目 | 説明 |
| --- | --- |
| クリック署名 | 署名の生成は、アドネットワークのサーバーで行う必要があります。 |
| シークレットキー | <ul><li>アドネットワークが同時に有効にできるシークレットキーは、最大2つです。</li><li>シークレットキーには、それぞれ有効期限があります。</li><li>有効期限が切れたシークレットキーで署名されたクリックは拒否されます。</li></ul> |
| レポートAPI | クリックの有効性に関する最新の統計が、1時間単位で集計されます。 |

</Accordion>

<div data-zendesk-anchors="about-click-signing=%E3%82%AF%E3%83%AA%E3%83%83%E3%82%AF%E7%BD%B2%E5%90%8D%E3%81%AB%E3%81%A4%E3%81%84%E3%81%A6 h_01HNWC70BPGDJAG3X8M5Z2RHQ4=%E3%82%AF%E3%83%AA%E3%83%83%E3%82%AF%E7%BD%B2%E5%90%8D%E3%81%AB%E3%81%A4%E3%81%84%E3%81%A6 click-signature-integration=%E3%82%AF%E3%83%AA%E3%83%83%E3%82%AF%E7%BD%B2%E5%90%8D%E3%81%AE%E5%AE%9F%E8%A3%85 h_01HNWC70BPFYMZ56GTPV3W6DXA=%E3%82%AF%E3%83%AA%E3%83%83%E3%82%AF%E7%BD%B2%E5%90%8D%E3%81%AE%E5%AE%9F%E8%A3%85 flow=%E5%AE%9F%E8%A3%85%E3%81%AE%E6%B5%81%E3%82%8C h_01HNWC70BPMXTKF9NZBYGCB874=%E5%AE%9F%E8%A3%85%E3%81%AE%E6%B5%81%E3%82%8C procedure=%E5%AE%9F%E8%A3%85%E6%89%8B%E9%A0%86 h_01HNWC70BPHCAGD1ECA56CC1Q6=%E5%AE%9F%E8%A3%85%E6%89%8B%E9%A0%86 h_01HNWC70BPAR4QNTNSFE1JZM2J=%E6%B3%A8%E6%84%8F list-of-attributes=%E3%82%AF%E3%83%AA%E3%83%83%E3%82%AF%E7%BD%B2%E5%90%8D%E3%81%AE%E7%94%9F%E6%88%90 h_01HP4A42YYFFF6M4VEH84KRTTK=%E3%82%AF%E3%83%AA%E3%83%83%E3%82%AF%E7%BD%B2%E5%90%8D%E3%81%AE%E7%94%9F%E6%88%90 h_01HNWD3XYWFRY262HZZVAVWACR=%E5%B1%9E%E6%80%A7%E3%81%AE%E4%B8%80%E8%A6%A7 attribute-rules=%E5%B1%9E%E6%80%A7%E3%81%A8json%E3%81%AE%E3%83%AB%E3%83%BC%E3%83%AB h_01HNWE3A19RM7757B707TWZ6G0=%E5%B1%9E%E6%80%A7%E3%81%A8json%E3%81%AE%E3%83%AB%E3%83%BC%E3%83%AB order-and-appearance-of-attributes=%E5%B1%9E%E6%80%A7%E3%81%AE%E6%8C%87%E5%AE%9A%E3%81%A8%E9%A0%86%E5%BA%8F h_01HNWE3A1920YQGZX2VG4X3M4B=%E5%B1%9E%E6%80%A7%E3%81%AE%E6%8C%87%E5%AE%9A%E3%81%A8%E9%A0%86%E5%BA%8F empty-attributes=%E7%A9%BA%E3%81%AE%E5%B1%9E%E6%80%A7%E5%80%A4 h_01HNYRZ1DPDDQ5H8RFYKAQWVKP=%E7%A9%BA%E3%81%AE%E5%B1%9E%E6%80%A7%E5%80%A4 json-data-structure=json%E3%81%AE%E3%83%87%E3%83%BC%E3%82%BF%E6%A7%8B%E9%80%A0 h_01HNYS6R7F0MNPBN08TXKQS5DV=json%E3%81%AE%E3%83%87%E3%83%BC%E3%82%BF%E6%A7%8B%E9%80%A0 attribute-value-escaping=%E5%B1%9E%E6%80%A7%E5%80%A4%E3%81%AE%E3%82%A8%E3%82%B9%E3%82%B1%E3%83%BC%E3%83%97%E5%87%A6%E7%90%86 h_01HNYSEBGD1DBSV2MHS7DZ75HS=%E5%B1%9E%E6%80%A7%E5%80%A4%E3%81%AE%E3%82%A8%E3%82%B9%E3%82%B1%E3%83%BC%E3%83%97%E5%87%A6%E7%90%86 json-spaces=json%E5%86%85%E3%81%AE%E7%A9%BA%E7%99%BD h_01HNYSY42HS1RXFG7T7QS9B0TK=json%E5%86%85%E3%81%AE%E7%A9%BA%E7%99%BD signature-algorithm=%E7%BD%B2%E5%90%8D%E3%82%A2%E3%83%AB%E3%82%B4%E3%83%AA%E3%82%BA%E3%83%A0 h_01HNYSJDFWAM9RREYH4M8DZQJA=%E7%BD%B2%E5%90%8D%E3%82%A2%E3%83%AB%E3%82%B4%E3%83%AA%E3%82%BA%E3%83%A0 signature-example=%E7%BD%B2%E5%90%8D%E3%81%AE%E4%BE%8B h_01HP3YAN03BWVA30JP1JAFZYAG=%E7%BD%B2%E5%90%8D%E3%81%AE%E4%BE%8B h_01HP3Y2Z65BN0SZ56XSHD52MSY=building-a-signature-example code-example=%E3%82%B3%E3%83%BC%E3%83%89%E4%BE%8B h_01HNYT8Z33M69JAS72MQ03YX0M=%E3%82%B3%E3%83%BC%E3%83%89%E4%BE%8B h_01HP3XVEJTBBVKZYEBZT62PR20=signingsupportedparamsjson h_01HP3XVEJTWWJVDBK5PGQH7DJY=signatureexamplego click-signature-apis=%E3%82%AF%E3%83%AA%E3%83%83%E3%82%AF%E7%BD%B2%E5%90%8Dapi h_01HNWC70BPNEVT00S040TQ9KVD=%E3%82%AF%E3%83%AA%E3%83%83%E3%82%AF%E7%BD%B2%E5%90%8Dapi click-signature-apis::58bf03c7=%E3%82%AF%E3%83%AA%E3%83%83%E3%82%AF%E7%BD%B2%E5%90%8Dapi-1 h_01HNWC70BPR8XXC3TQCAZSGFZS=%E3%82%AF%E3%83%AA%E3%83%83%E3%82%AF%E7%BD%B2%E5%90%8Dapi-1 legacy-versions=%E6%97%A7%E3%83%90%E3%83%BC%E3%82%B8%E3%83%A7%E3%83%B3 h_01HNZ3YMFRWFDY751EBA58V6Q0=%E6%97%A7%E3%83%90%E3%83%BC%E3%82%B8%E3%83%A7%E3%83%B3 h_01HNWCYB2YXCVGCP38GRBAJYQ4=v1-legacy generate-secret-key-method=%E3%82%B7%E3%83%BC%E3%82%AF%E3%83%AC%E3%83%83%E3%83%88%E3%82%AD%E3%83%BC%E7%94%9F%E6%88%90api h_01HNWC70BPBPSX1WKJJC2W6H69=%E3%82%B7%E3%83%BC%E3%82%AF%E3%83%AC%E3%83%83%E3%83%88%E3%82%AD%E3%83%BC%E7%94%9F%E6%88%90api h_01HNWC70BPPBK2S38KA6RQSTCN=generate-secret-key-basics h_01HNWC70BP40D5XN8DZQHSDZ5K=api-request parameters=%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF h_01HNWC70BPS83JD78JWQYK1NX9=%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF h_01HNWC70BPQC37602GV8GQPSEQ=json-response h_01HNWC70BP7V8KRW4861PXC2PX=generate-secret-key-curl-example-and-response h_01HNWC70BPKTPZEKFD37B6YQMH=http-response-codes response-codes=%E3%83%AC%E3%82%B9%E3%83%9D%E3%83%B3%E3%82%B9%E3%82%B3%E3%83%BC%E3%83%89 h_01HNWC70BPMQ8Q94JD5CBT5RHZ=%E3%83%AC%E3%82%B9%E3%83%9D%E3%83%B3%E3%82%B9%E3%82%B3%E3%83%BC%E3%83%89 revoke-secret-key-method=%E3%82%B7%E3%83%BC%E3%82%AF%E3%83%AC%E3%83%83%E3%83%88%E3%82%AD%E3%83%BC%E7%84%A1%E5%8A%B9%E5%8C%96api h_01HNWC70BP8V05Q04J6EVGAS9T=%E3%82%B7%E3%83%BC%E3%82%AF%E3%83%AC%E3%83%83%E3%83%88%E3%82%AD%E3%83%BC%E7%84%A1%E5%8A%B9%E5%8C%96api h_01HNWC70BP69ZJERY1Z03A5V4C=revoke-secrete-key-basics h_01HNWC70BPN01BNKKC7T9QMF44=api-request::3f5b6d35 parameters::f8e4d5cf=%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF-1 h_01HNWC70BPQ5S06E210RTE7E6R=%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF-1 h_01HNWC70BPBQA0ME8D6TZEM2EB=generate-secret-key-curl-example-and-response::5a4174fc h_01HNWC70BP9AV6PPEZNPQWJN85=http-response-codes::7dc4ee64 response-codes::d802debd=%E3%83%AC%E3%82%B9%E3%83%9D%E3%83%B3%E3%82%B9%E3%82%B3%E3%83%BC%E3%83%89-1 h_01HNWC70BPN18MB98KWND886QN=%E3%83%AC%E3%82%B9%E3%83%9D%E3%83%B3%E3%82%B9%E3%82%B3%E3%83%BC%E3%83%89-1 test-method=%E3%83%86%E3%82%B9%E3%83%88api h_01HNWC70BPKEVRDMT8N4HMC98W=%E3%83%86%E3%82%B9%E3%83%88api h_01HNWC70BPX4TH2MNE4GJBGHRG=test-basics h_01HNWC70BP5X2MZ3AC8BF69XYK=api-request::b2432cce parameters::7d3f0c33=%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF-2 h_01HNWC70BPKQFVEGWR9QT566YX=%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF-2 h_01HNWC70BPM50T2JEGJF41GGX4=json-response::cd966b82 h_01HNWC70BPSQYQ5R7PJE4CAKYG=test-curl-example-and-response h_01HNWC70BP8SSK2E5DFAD2Q6NP=http-response-codes::22d1011c response-codes::a79c47f4=%E3%83%AC%E3%82%B9%E3%83%9D%E3%83%B3%E3%82%B9%E3%82%B3%E3%83%BC%E3%83%89-2 h_01HNWC70BPC43F5H85F56DDSQR=%E3%83%AC%E3%82%B9%E3%83%9D%E3%83%B3%E3%82%B9%E3%82%B3%E3%83%BC%E3%83%89-2 configure-mode-method=%E3%83%A2%E3%83%BC%E3%83%89%E8%A8%AD%E5%AE%9Aapi h_01HNWC70BP6NPF7NSF0MGA4BJ3=%E3%83%A2%E3%83%BC%E3%83%89%E8%A8%AD%E5%AE%9Aapi h_01HNWC70BPKNAVCD57D2E7FX8F=configure-mode-basics h_01HNWC70BQFCJCHHVQHKWB57GF=api-request::1ede8b9c parameters::2fff2a1b=%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF-3 h_01HNWC70BQSQ7YWZVQB9A4DZQW=%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF-3 h_01HNWC70BQF0J2TZF181BW0MKT=configure-mode-curl-example h_01HNWC70BQ9HNQV7HA45ZXA2Z3=http-response-codes::b3328f8b response-codes::fe5a5b10=%E3%83%AC%E3%82%B9%E3%83%9D%E3%83%B3%E3%82%B9%E3%82%B3%E3%83%BC%E3%83%89-3 h_01HNWC70BQZ657X25N8JGM57A1=%E3%83%AC%E3%82%B9%E3%83%9D%E3%83%B3%E3%82%B9%E3%82%B3%E3%83%BC%E3%83%89-3 configure-circuit-breaker-method=%E3%82%B5%E3%83%BC%E3%82%AD%E3%83%83%E3%83%88%E3%83%96%E3%83%AC%E3%83%BC%E3%82%AB%E3%83%BC%E8%A8%AD%E5%AE%9Aapi h_01HNWC70BQVSFS7G330NF4XHEP=%E3%82%B5%E3%83%BC%E3%82%AD%E3%83%83%E3%83%88%E3%83%96%E3%83%AC%E3%83%BC%E3%82%AB%E3%83%BC%E8%A8%AD%E5%AE%9Aapi h_01HNWC70BQ097J2VXW0XKSH3M9=configure-circuit-breaker-basics h_01HNWC70BQJWZYZEDJJ5J7JX6X=api-request::ef73eae0 request-body-json=%E3%83%AA%E3%82%AF%E3%82%A8%E3%82%B9%E3%83%88%E3%83%9C%E3%83%87%E3%82%A3%E3%81%AEjson h_01HNWC70BQ6R955776Y6H4EZRG=%E3%83%AA%E3%82%AF%E3%82%A8%E3%82%B9%E3%83%88%E3%83%9C%E3%83%87%E3%82%A3%E3%81%AEjson h_01HNWC70BQRZEZ4PTV59FGYS4Z=configure-circuit-breaker-curl-example-and-response h_01HNWC70BQPP5X9JH1HJ1K58H4=http-response-codes::d35e3a62 response-codes::b056f2a3=%E3%83%AC%E3%82%B9%E3%83%9D%E3%83%B3%E3%82%B9%E3%82%B3%E3%83%BC%E3%83%89-4 h_01HNWC70BQWQ5KWZX8BM0A7BC5=%E3%83%AC%E3%82%B9%E3%83%9D%E3%83%B3%E3%82%B9%E3%82%B3%E3%83%BC%E3%83%89-4 get-configuration-method=%E8%A8%AD%E5%AE%9A%E5%8F%96%E5%BE%97api h_01HNWC70BQZY6TYSQBWZ17S0W5=%E8%A8%AD%E5%AE%9A%E5%8F%96%E5%BE%97api h_01HNWC70BQY6CPZA5A56J3TET0=get-configuration-basics h_01HNWC70BQ444XNRRCZZH2GFJH=api-request::a2a93b39 h_01HNWC70BQJ8J2WGXE2QF144FK=json-response::fee92c h_01HNWC70BQ701HZR6PYC0CW88T=get-configuration-curl-example-and-response h_01HNWC70BQ8R5GR906Y9W79E81=http-response-codes::90a409c response-codes::ebf1292a=%E3%83%AC%E3%82%B9%E3%83%9D%E3%83%B3%E3%82%B9%E3%82%B3%E3%83%BC%E3%83%89-7 h_01HNWC70BQDGVBZ94F0N49FF40=%E3%83%AC%E3%82%B9%E3%83%9D%E3%83%B3%E3%82%B9%E3%82%B3%E3%83%BC%E3%83%89-7 report-method=%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88api h_01HNWC70BQTBMNKHV4RH4ZQ0AE=%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88api h_01HNWC70BQ4K7T3FXZWV5KW3FM=report-basics h_01HNWC70BQMBD2WNVQH69FMSPR=api-request::b28cedb0 parameters::e6795217=%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF-4 h_01HNWC70BQ0FDT4T2RAJEPAHNC=%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF-4 h_01HNWC70BQRZTXMKD30V7QQPE4=csv-response h_01HNWC70BQV61TVE65TQ3WWGCP=test-curl-example-and-response::66e922 h_01HNWC70BQQ3MP256QK0JT2K78=http-response-codes::8454f45d response-codes::a8a9822d=%E3%83%AC%E3%82%B9%E3%83%9D%E3%83%B3%E3%82%B9%E3%82%B3%E3%83%BC%E3%83%89-8 h_01HNWC70BQTPPWA4SNG25E8FFB=%E3%83%AC%E3%82%B9%E3%83%9D%E3%83%B3%E3%82%B9%E3%82%B3%E3%83%BC%E3%83%89-8 exclude-app-method=%E3%82%A2%E3%83%97%E3%83%AA%E9%99%A4%E5%A4%96api h_01HNWC70BQ9SK2XCBGGHXVMRDV=%E3%82%A2%E3%83%97%E3%83%AA%E9%99%A4%E5%A4%96api h_01HNWC70BQ8GGRTQ1RW1KCY0SQ=exclude-app-method-basics h_01HNWC70BQ4D62SZCHKGEP6RMJ=api-request::1054abca parameters::f5e3c6ce=%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF-5 h_01HNWC70BREG4XQJV3X9518FC5=%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF-5 h_01HNWC70BR2PVDHTG64WZ36KPV=exclude-app-curl-example h_01HNWC70BR7XCTW6N69GEB4ARF=http-response-codes::7991b66 response-codes::addfcfd8=%E3%83%AC%E3%82%B9%E3%83%9D%E3%83%B3%E3%82%B9%E3%82%B3%E3%83%BC%E3%83%89-8 h_01HNWC70BRN8BHWF6WGY2RH45X=%E3%83%AC%E3%82%B9%E3%83%9D%E3%83%B3%E3%82%B9%E3%82%B3%E3%83%BC%E3%83%89-8 remove-excluded-app-method=%E9%99%A4%E5%A4%96%E3%81%97%E3%81%9F%E3%82%A2%E3%83%97%E3%83%AA%E3%81%AE%E5%BE%A9%E5%B8%B0api h_01HNWC70BR18P0H96VN64RS05G=%E9%99%A4%E5%A4%96%E3%81%97%E3%81%9F%E3%82%A2%E3%83%97%E3%83%AA%E3%81%AE%E5%BE%A9%E5%B8%B0api h_01HNWC70BRAWBGC5EE0Q8XBTW1=remove-excluded-app-method-basics h_01HNWC70BRD885KN6YDXQ9GXS2=api-request::9504d16f parameters::34936c8f=%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF-6 h_01HNWC70BR4ADH7T3AFG58FZH6=%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF-6 h_01HNWC70BRK7DM7MW150AFVKG2=remove-excluded-app-curl-example h_01HNWC70BRMFN4RM65YV2NWR29=http-response-codes::b5e059da response-codes::e8de940a=%E3%83%AC%E3%82%B9%E3%83%9D%E3%83%B3%E3%82%B9%E3%82%B3%E3%83%BC%E3%83%89-8 h_01HNWC70BRHA8AA7ZV1R4EBYJH=%E3%83%AC%E3%82%B9%E3%83%9D%E3%83%B3%E3%82%B9%E3%82%B3%E3%83%BC%E3%83%89-8 h_01HNWC70BRTZZWME7QCP8HV9AY=code-sample additional-information=%E8%A3%9C%E8%B6%B3%E6%83%85%E5%A0%B1 h_01HNWC70BRN0NGTQVWED6VG81Y=%E8%A3%9C%E8%B6%B3%E6%83%85%E5%A0%B1 h_01HNWC70BRS884G8RCMAPFPV1N=troubleshooting h_01HNWC70BRP3BVJSHSD1CPCB9S=faq h_01HNWC70BRDN37MBTEKT0DH8CT=traits" />
