---
title: アドネットワーク向けアトリビューションリンクの仕様
metadata:
  keywords:
    - Ad Networks
    - Partners
    - Data Management
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-yael-sharabi
    - Ad Networks
    - Data Management
  created_at: '2021-12-06T10:31:00Z'
  edited_at: '2026-11-12T12:04:07Z'
  id: 4412938154513
  locale: ja
  section: Provide data
  section_id: 6551209900817
  url: https://support.appsflyer.com/hc/ja/articles/4412938154513
---
> **概要：** AppsFlyerと連携するアドネットワークは、本記事の仕様に従ってアトリビューションリンクを設定します。

<div id="attribution-links-for-ad-networks" />

## アドネットワーク向けアトリビューションリンク

アトリビューションリンクは、ユーザーが広告をクリックしたことをAppsFlyerに通知するために使用します。最も基本的な構成では、広告のリンク先にアトリビューションリンクを設定します。これにより、ユーザーが広告をクリックすると、アトリビューションリンクにアクセスするようになります。

<div id="attribution-model" />

### アトリビューションモデル

最初のクリックやインプレッションから、インストールやイベントのアトリビューション、さらにその後までの流れを説明します。

<Image align="center" alt="appsflyer-attribution-model-for-partners.png" src="https://files.readme.io/3f7536b15513a38dde0cdd82c889fc299a094a99339901cafcd6cd06c323b005-17990516210449.png" />

1. ユーザーがバナーまたはオファーのリンクをクリックします。
2. そのバナーまたはリンクから、AppsFlyerのアトリビューションリンクにリダイレクトされます。アトリビューションリンクには、クリック時に収集された情報が入力されます。
3. AppsFlyerは、アトリビューションリンクから情報を取得し、データベースに保存します。
4. アプリがインストールされ、初めて起動されます。アプリ内のAppsFlyer SDKが、インストール先のデバイス情報をAppsFlyerのサーバーに送信します。
5. AppsFlyerは、以下の**アトリビューション手法**を使用して、このデータをクリックのデータベースと照合します。
   * **リファラマッチング**  
     Androidデバイスに固有のアトリビューション手法です。ユーザーがリンクをクリックしてGoogle Playにリダイレクトされると、Google Playが一意のリファラIDを付与します。インストール時に、AppsFlyerはデバイスからこのIDを取得します。その後、Google Playの記録と照合します。
   * **デバイスIDマッチング**  
     クリック時に取得したデバイスID（iOSはIDFA、AndroidはGAID）を、インストールしたデバイスのIDと照合します。
   * <Anchor target="_blank" href="/marketers/ja/docs/appsflyer-attribution-model#probabilistic-modeling">**確率論的モデリング**</Anchor>

   <Anchor target="_blank" href="/marketers/ja/docs/appsflyer-attribution-model">アトリビューション手法</Anchor>の詳細を参照してください。

   クリックのデータベースで、リファラ、デバイスID、確率論的モデリングに使用するデータの順に、一致する情報を探します。一致するデータが見つかった場合、そのクリックをインストールのアトリビューション先とします。一致するデータが見つからなかった場合、オーガニックのインストールとして扱います。
6. インストールのアトリビューション先が決まると、コンバージョンの詳細を含むポストバックがアドネットワークに送信されます。

このように、AppsFlyerはアトリビューションリンクでアドネットワークから情報を受け取り、ポストバックで計測結果を返します。

<div id="note" />

> 📘 **注意**
>
> TUNE、CAKE、Affiseなどの外部のパフォーマンスマーケティングツールを利用している場合は、<Anchor target="_blank" href="/partners/ja/docs/platforms-for-ad-networks">各プラットフォームの手順</Anchor>を参照してください。

<div id="attribution-link-template" />

### アトリビューションリンクのテンプレート

アトリビューションリンク（バナーやオファーに設定するリンク）の例は、以下のとおりです。

```http
https://app.appsflyer.com/com.yourapp?pid=mediaName_int&clickid={clickid}&advertising_id={gaid}&af_siteid={affiliate_id}&af_cost_model=CPI&af_cost_value={cost_value}&af_cost_currency={currency}&c={Campaign}&af_ad_type={AdType}&af_adset={Adset}&af_ad={Ad}&is_incentivized={true\false}&expires={timestamp}&signature={signature}
```

`https://app.appsflyer.com/`はAppsFlyerのエンドポイント、`com.yourapp`はアプリIDです。`pid=mediaName_int`は、AppsFlyerがアドネットワークに割り当てる一意の媒体名です。

この部分は固定されているため、アドネットワーク側で変更する必要はありません。

リンクの構成：

* 「=」の後にある`{}で囲まれた値はマクロです。クリックが発生した際に、アドネットワーク側で値を設定してAppsFlyerに送信します。テンプレートを作成する際は、{}`内の値を自社のパラメータ名に置き換えてください。
* 自社システムでマクロが実際の正しい値に置き換わるのであれば、マクロの名前自体は問いません。 「=」の前にあるパラメータは、AppsFlyerが受信する値の種類を識別するためのプレースホルダーです。
* AppsFlyerとの連携にあたっては、自社のマクロ名を使用したアトリビューションリンクのテンプレートを、メールでお送りください。

以下の表に記載したパラメータは、最低限の設定として推奨するものです。 AppsFlyerは、これ以外にもさまざまなパラメータに対応しています。クリック時に収集している情報は、できるだけ多く共有してください。<Anchor target="_blank" href="/marketers/ja/docs/about-link-structure-and-parameters#計測リンクのパラメータ">アトリビューションリンクのパラメータ一覧</Anchor>を参照してください。

<div id="recommended-minimum-attribution-link-parameters" />

#### 最低限の設定として推奨するアトリビューションリンクのパラメータ

| パラメータ | 説明 |
| --- | --- |
| `&clickid={clickid}` | クリックID。アドネットワークで発生するクリックごとに付与する、一意の識別子です。 |
| `&advertising_id={gaid}`または  <br />`&idfa={IDFA}` | クリックが発生したデバイスのID。AndroidはGAID、AppleのデバイスはIDFAです。 |
| `&c={campaign}` | 広告主が設定したキャンペーン名。 |
| `&af_siteid={publisher_id}` | クリックの流入元となったパブリッシャーまたはアフィリエイトのID。 |
| `&af_ad_type={search_text}` | 広告の種類。以下のいずれかの値を使用できます。  <br />search\_text  <br />banner  <br />interstitial  <br />video  <br />rewarded\_video  <br />playable  <br />sponsored\_content  <br />audio |
| `&af_adset={adsetid}` | 広告セット名。広告主またはパブリッシャーが指定します。広告セットは、キャンペーンと広告の間に位置する階層です。<Anchor target="_blank" href="/marketers/ja/docs/about-link-structure-and-parameters#データの詳細度の階層">詳細はこちら</Anchor> |
| `&af_ad={ad_id}` | 広告名（<Anchor target="_blank" href="/marketers/ja/docs/about-link-structure-and-parameters#データの詳細度の階層">詳細はこちら</Anchor>）。広告主またはパブリッシャーが指定します。 |
| `&is_incentivized={true}` | インセンティブ付きのキャンペーンかどうか（true / falseを指定）。 |
| `&af_cost_value={cost_value}` | コンバージョンのコスト。小数点以下4桁まで指定できます。  <br />「56」「2.85」など、数値のみを指定してください。必要に応じて小数点も使用できます。 |
| `&af_cost_currency={currency}` | コストの通貨コード（例：USD、EUR）。デフォルトはUSDです。  <br /><Anchor target="_blank" href="https://en.wikipedia.org/wiki/ISO_4217">通貨コードの一覧</Anchor>。 |
| `&expires={timestamp}` | アドネットワークがクリックを有効と認める期限を示すUNIXタイムスタンプ。クリック不正を防ぐためのクリック署名に使用します。<Anchor target="_blank" href="/partners/ja/docs/click-signing-for-ad-networks">詳細はこちら</Anchor> |
| `&signature={signature}` | クリックを検証し、不正を防ぐためのHMAC-SHA256署名。<Anchor target="_blank" href="/partners/ja/docs/click-signing-for-ad-networks">詳細はこちら</Anchor> |

<div data-zendesk-anchors="attribution-links-for-ad-networks=%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E5%90%91%E3%81%91%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF 01H8GPNM9XTR602BWRBQ5JV8DT=%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E5%90%91%E3%81%91%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF attribution-model=%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%A2%E3%83%87%E3%83%AB 01H8GPNM9XSKS66F02GZQKK8E8=%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%A2%E3%83%87%E3%83%AB 01H8GPNM9XBCVVXZ5HFKQZQ79D=%E6%B3%A8%E6%84%8F attribution-link-template=%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF%E3%81%AE%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88 01H8GPNM9XS4JE8B1F6TJGKSBR=%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF%E3%81%AE%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88 recommended-minimum-attribution-link-parameters=%E6%9C%80%E4%BD%8E%E9%99%90%E3%81%AE%E8%A8%AD%E5%AE%9A%E3%81%A8%E3%81%97%E3%81%A6%E6%8E%A8%E5%A5%A8%E3%81%99%E3%82%8B%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF%E3%81%AE%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF 01H8GPNM9XD0GASJ93PNDGMDE8=%E6%9C%80%E4%BD%8E%E9%99%90%E3%81%AE%E8%A8%AD%E5%AE%9A%E3%81%A8%E3%81%97%E3%81%A6%E6%8E%A8%E5%A5%A8%E3%81%99%E3%82%8B%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF%E3%81%AE%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF" />
