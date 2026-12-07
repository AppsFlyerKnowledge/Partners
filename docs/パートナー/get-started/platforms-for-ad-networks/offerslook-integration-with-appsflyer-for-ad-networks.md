---
title: アドネットワーク向け ｜ OfferslookとAppsFlyerの連携
metadata:
  keywords:
    - Offerslook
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
  created_at: '2016-05-31T08:47:36Z'
  edited_at: '2026-11-12T12:08:14Z'
  id: 209074606
  locale: ja
  section: Platforms for ad networks
  section_id: 6551055575185
  url: https://support.appsflyer.com/hc/ja/articles/209074606
---
> **概要：** Offerslookを利用するアドネットワークが、AppsFlyerと連携してインストールのアトリビューションデータを受信する方法を紹介します。

連携を開始するには、以下をAppsFlyerに送付してください。

1. アトリビューションリンク

   ```http
   https://networkname.offerstrack.net/index.php?offer_id={offer_id}&aff_id={aff_id}
   ```
2. インストール用ポストバック  

   ```http
   https://networkname.offerstrack.net/advBack.php?click_id={click_id}&adv_id={adv_id}
   ```

<div id="creating-your-attribution-link" />

## アトリビューションリンクの作成

アトリビューションリンクは、以下のAppsFlyerの基本リンクに、アドネットワークが追加するマクロを組み合わせて作成します。

AppsFlyerの基本のアトリビューションリンクと、各マクロの詳細を以下に示します。

| AppsFlyerのベースURL | 説明 | Offerslook |
| --- | --- | --- |
| http://app.appsflyer.com | AppsFlyerのエンドポイント |  |
| app\_id | アプリ固有のID。プロモーションするアプリごとに値が異なります。 |  |
| pid= | メディアソース名に\_intを付けます。これは、連携済みのネットワークを識別するために使用されます。 |  |
| c= | キャンペーン名 | `{offer_id}` |

Offerslookの追加マクロを設定したアトリビューションリンクの完成例を以下に示します。

```http
  https://app.appsflyer.com/com.
  
  appsflyer?pid=mediaName_int&
  
  clickid={click_id}&af_siteid={
  
  aff_id}&advertising_id={ga_id}
  
  &idfa={idfa}
```

AppsFlyerのパラメータの全一覧は、<Anchor target="_blank" href="/marketers/ja/docs/about-link-structure-and-parameters">こちら</Anchor>をご覧ください。

AppsFlyerのアトリビューションリンクで使用できるマクロ

生成したリンクでは、以下のマクロを使用できます。

| **マクロ名** | **説明** | **Offerslook** |
| --- | --- | --- |
| pid | メディアソース名。AppsFlyerが指定する値です。変更しないでください。 |  |
| c | キャンペーン名 |  |
| clickid | アドネットワークが発行する一意のクリック識別子 | `{click_id}` |
| af\_siteid | アドネットワークのパブリッシャーID | `{aff_id}` |

<div id="new-macros" />

#### 新しいマクロ

新しいマクロ群では、追加のパラメータを、わかりやすく標準化された構造で指定できます。 af\_sub1-5のマクロを使用する前に、まずこれらのマクロの使用を強くおすすめします。

| **マクロ名** | **説明** | **Offerslook** |
| --- | --- | --- |
| af\_c\_id | キャンペーンID。広告主が指定します。 | `{adv_sub1}`<br /><br />`{adv_sub2}`<br /><br />`{adv_sub3}` |
| af\_adset | 広告セット名。広告主が指定します。広告セットは、**キャンペーン**と**広告**の間に位置する中間の階層です。 |  |
| af\_adset\_id | 広告セットID |  |
| af\_ad | 広告名 |  |
| af\_ad\_id | 広告ID |  |
| af\_ad\_type | 広告タイプ。広告フォーマットを表す値を使用します（例：動画 / バナー、中サイズ / 大サイズ）。 |  |
| af\_channel | 広告の配信チャネル（例：YouTube / Google検索） |  |
| af\_keywords | テキストターゲティングキャンペーンのキーワードリスト |  |
| af\_cost\_model | コストモデル。現在はCPIに対応しており、デフォルトのモデルとして使用されます。 CPCおよびCPAの値も有効です。 | `{pricing_type}` |
| af\_cost\_currency | 通貨コード（例：USD） | `{currency}` |
| af\_cost\_value | コスト値 | `{revenue}` |

**Android固有のマクロ**

| **マクロ名** | **説明** | **Offerslook** |
| --- | --- | --- |
| android\_id | デバイスのAndroid\_id。アドネットワーク側の対応が必要です。 | `{android_id}` |
| sha1\_android\_id | SHA1でハッシュ化したデバイスのAndroid\_id。アドネットワーク側の対応が必要です。 |  |
| advertising\_id | Google広告ID。アドネットワーク側の対応が必要です。 | `{ga_id}` |
| sha1\_advertising\_id | SHA1でハッシュ化したGoogle広告ID。アドネットワーク側の対応が必要です。 |  |
| af\_r | リダイレクト先のURL。ストア外での配布にのみ使用します。 |  |
| sha1\_el | SHA1でハッシュ化したメールアドレス。デスクトップからモバイルへのアトリビューションに使用します。アドネットワーク側の対応が必要です。 |  |

**iOS固有のマクロ**

| **マクロ名** | **説明** | **Offerslook** |
| --- | --- | --- |
| idfa | Apple広告ID。大文字で指定してください。アドネットワーク側の対応が必要です。 | `{idfa}` |
| sha1\_idfa | SHA1でハッシュ化したApple広告ID。アドネットワーク側の対応が必要です。 |  |
| mac | デバイスのMACアドレス。アドネットワーク側の対応が必要です。 | `{mac}` |
| sha1\_mac | SHA1でハッシュ化したデバイスのMACアドレス。アドネットワーク側の対応が必要です。 |  |

<div id="creating-your-install-postbacks" />

## インストール用ポストバックの作成

Offerslookでインストール用ポストバックを作成する手順は、以下のとおりです。

1. Postback w/Transaction IDプロトコルを使用するオファー（広告案件）を作成するか、既存のオファーを選択します。
2. オファーのページの詳細セクションで、［tracking］リンクをクリックします。
3. ［postback URL］フィールドに表示されているポストバックURLをコピーします。
4. ポストバックURLからoffer\_idパラメータとその値を削除し、特定のオファー用のポストバックをグローバルポストバックに変更します。

グローバルインストールポストバック

`http://{networkname}.offerstrack.net/advBack.php?click_id={click_id}&adv_id={adv_id}`

`networkname`は、Offerslookから提供されるドメイン名です。

**登録の完了**

* すでにAppsFlyerと連携している場合は、<Anchor target="_blank" href="https://af-static-content.s3.eu-west-1.amazonaws.com/marketplace/static/logo/Help_GIF_Final-min.gif">パートナーアシスタントウィジェット</Anchor>からお問い合わせください。
* まだAppsFlyerと連携していない場合は、<Anchor target="_blank" href="https://www.appsflyer.com/partners-registration/">広告パートナー登録フォーム</Anchor>に必要事項を入力してください。

<div data-zendesk-anchors="creating-your-attribution-link=%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF%E3%81%AE%E4%BD%9C%E6%88%90 01JFT1JFND230EFDBRTWNKXKSH=%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF%E3%81%AE%E4%BD%9C%E6%88%90 new-macros=%E6%96%B0%E3%81%97%E3%81%84%E3%83%9E%E3%82%AF%E3%83%AD 01JFT1JFP8T3HF5GQBR19YHQW5=%E6%96%B0%E3%81%97%E3%81%84%E3%83%9E%E3%82%AF%E3%83%AD creating-your-install-postbacks=%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E7%94%A8%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AE%E4%BD%9C%E6%88%90 01JFT1JFP9BMZM99TKDR58FNZP=%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E7%94%A8%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%81%AE%E4%BD%9C%E6%88%90" />
