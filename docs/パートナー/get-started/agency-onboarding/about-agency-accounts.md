---
title: 代理店アカウントについて
metadata:
  keywords:
    - In-App Events
    - Agency Account
    - ROI
    - Agency
    - FMP
    - Advertisers
    - Agencies
    - Listed Agency
    - all installs
    - all launches
    - Partners
    - agency sign up
    - Marketers
    - Platform essentials
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-roy-negri
    - Marketers
    - Platform essentials
    - Agencies
  created_at: '2013-12-08T10:02:42Z'
  edited_at: '2026-11-12T12:07:23Z'
  id: 207034106
  locale: ja
  section: Agency onboarding
  section_id: 6551110223889
  url: https://support.appsflyer.com/hc/ja/articles/207034106
---
> **概要：** 詳細な設定を行い、AppsFlyerの代理店アカウントを最大限に活用しましょう。

<div id="about-agency-accounts" />

## 代理店アカウントについて

代理店アカウントは、代理店のチームがクライアントである広告主（アプリ所有者）に代わって運用するアプリマーケティングキャンペーンを計測するためのアカウントです。

* インストール前後の主要な指標を確認し、各クライアントの施策で最適な成果を上げられているかを把握できます。
* 代理店アカウントのダッシュボードには、広告主向けのダッシュボードと同様の機能やデータが用意されています。利用できるダッシュボードは以下のとおりです。
  * LTVの概要
  * アプリ内イベント
  * リターゲティング
* インプレッション、クリック、インストール、ユーザーロイヤルティ、コスト、ROIなどのKPIを確認できます。詳しくは、<Anchor target="_blank" href="/marketers/ja/docs/getting-started-with-appsflyer-dashboards">ダッシュボードの概要</Anchor>をご覧ください。

<div id="agency-access-to-marketer-data" />

### 代理店による広告主データへのアクセス

代理店は、自社にアトリビューションされたトラフィックのデータに常にアクセスできます。広告主は、オーガニックの集計データなど、追加のデータへの<Anchor target="_blank" href="/marketers/ja/docs/set-up-an-integrated-partner#代理店の権限">アクセス権限を代理店に付与できます</Anchor>。詳しくは、<Anchor target="_blank" href="/marketers/ja/docs/manage-data-access-permissions">ユーザーの種類別のデータアクセス権限</Anchor>をご覧ください。

<div id="agency-access-to-ad-network-integrations" />

### 代理店によるアドネットワーク連携へのアクセス

アドネットワーク連携にアクセスしてキャンペーンを計測するには、あらかじめアドネットワークから代理店として承認を受ける必要があります。承認を受けるには、アドネットワークの承認済み代理店リストに、自社の代理店ID（af\_prt）を追加してもらいます。リストに自社が登録されていることを、パートナーに確認してください。代理店IDの確認方法は、[こちら](/docs/about-agency-accounts#af_prtパラメータ)をご覧ください。

<div id="note" />

> 📘 **注意**
>
> * アトリビューションリンクのaf\_prtパラメータが空の場合にも適用されます。
> * <Anchor target="_blank" href="/marketers/ja/docs/self-reporting-networks-srns">SRN</Anchor>を利用する代理店には適用されません。

<div id="agency-transparency" />

### 運用媒体の開示設定

代理店が運用するトラフィックの媒体情報は、デフォルトで広告主に開示されます。<Anchor target="_blank" href="/partners/ja/docs/getting-started-agency-onboarding#transparency">詳細はこちら</Anchor>

<div id="comparing-different-types-of-accounts" />

## アカウントの種類による違い

<div id="agency-versus-marketer-accounts" />

<Accordion title="代理店アカウントと広告主アカウントの比較">

* **広告主アカウント**は、アプリとデータの所有者向けに設計されています。広告主はアカウントにアプリを追加し、データへのアクセス権限を設定します。
* **代理店アカウント**は、代理店のチーム向けに設計されています。各クライアントのマーケティングキャンペーンを効率よく計測・分析するためのツールが用意されています。

このアカウント構成により、世界各地の代理店チーム間でノウハウを共有し、グループ全体でROIの計測・算出・レポート作成・最適化を行えます。

<div id="differences-between-marketer-and-agency-accounts" />

#### 広告主アカウントと代理店アカウントの違い

|  | 広告主 | **代理店** |
| --- | --- | --- |
| コードの実装 | 対応 | 非対応。アプリのプロモーションのみ |
| アカウント単位の設定 | チームメンバー、メンバーの権限、各種設定、支払い設定 | 代理店のチームメンバーとその権限 |
| アプリ単位の設定 | リアトリビューション期間、OneLinkの設定、タイムゾーン、通貨 | 広告主が設定した内容に従う |
| 連携済みパートナー単位の設定 | <ul><li>代理店の権限</li><li>すべての非SRN（アトリビューションリンクを使用するアドネットワーク）の設定</li><li>SRNの設定</li><li>リンク管理</li></ul> | <ul><li>すべての非SRNの設定</li><li>広告主側の対応が最小限で済む、一部のSRNの設定：</li></ul><ul><li>Google Doubleclick<ul><li>Snapchat</li><li>Tencent</li></ul></li></ul>その他のSRNを代理店が利用するには、広告主による設定が必要です。<ul><li>リンク管理（広告主が定義したテンプレートを使用）</li></ul> |
| 追加機能 | 利用可能（契約プランに含まれる一部の機能） | 広告主の契約内容と、代理店に付与された<Anchor target="_blank" href="/marketers/ja/docs/set-up-an-integrated-partner#代理店の権限">権限</Anchor>に応じて利用可能（下表参照） |

<div id="features-available-to-agencies" />

### 代理店が利用できる機能

| デフォルトで利用可能 | 利用不可 | 広告主による権限付与が必要 |
| --- | --- | --- |
| <ul><li>LTVのオーバービューダッシュボード</li><li>アプリ内イベントダッシュボード</li><li>リターゲティングダッシュボード</li><li>連携済みパートナー</li><li><Anchor target="_blank" href="/partners/ja/docs/getting-started-agency-onboarding#代理店向けssotsingle-source-of-truth">SSOTダッシュボード</Anchor>\*\*</li></ul>\*\* 広告主がこのオプションを有効にした場合にのみ利用できます。 | <ul><li>アクティビティダッシュボード</li><li>カスタムダッシュボード</li><li>People-based analytics</li><li>Audiences</li><li>ピボットレポート</li><li>Push API</li><li>Data Locker</li></ul>*コホートレポートのみ、広告主の許可を得て利用できます。 | <ul><li>リテンションレポート</li><li>コホートダッシュボードのレポート</li><li><Anchor target="_blank" href="/partners/ja/docs/data-locker-reports-for-agencies">Data Lockerのコホートレポート</Anchor></li><li>Protect360</li><li>ローデータのエクスポート</li><li>オーガニックの集計データ</li><li>Pull API</li></ul> |

</Accordion>

<div id="agency-vs-ad-network-account" />

<Accordion title="代理店アカウントとアドネットワークアカウントの比較">

<div id="differences-between-ad-network-and-agency-accounts" />

#### アドネットワークアカウントと代理店アカウントの違い

<table><thead><tr><th>アドネットワーク</th><th>代理店</th></tr></thead><tbody><tr><td>識別に使用するアトリビューションリンクのパラメータ：<code>pid</code> </td><td>識別に使用するアトリビューションリンクのパラメータ：<code>af_prt</code> </td></tr><tr><td>自社のプラットフォームにアプリ広告を掲載</td><td>複数のメディアソースを通じてアプリをプロモーション</td></tr><tr><td>自社のプラットフォームに掲載した広告のトラフィックのみ閲覧可能</td><td>広告を配信しているメディアソースのトラフィックのみ閲覧可能</td></tr><tr><td>ポストバックを通じて、インストールとアプリ内イベントの情報をリアルタイムで受信可能</td><td>ポストバックを通じて、インストールとアプリ内イベントの情報をリアルタイムで受信することは不可</td></tr><tr><td>自社のすべてのトラフィックについて、アプリ内イベントポストバックを設定可能\*</td><td>自社がトラフィックを獲得している一部のパートナーへのアプリ内イベントポストバックを設定可能\*</td></tr><tr><td colspan="2">\* 広告主による権限付与が必要</td></tr></tbody></table>

</Accordion>

<div id="agency-accountscampaigns-and-reporting" />

## 代理店アカウント ｜ キャンペーンとレポート

<div id="agency-setting-up-campaigns" />

<Accordion title="代理店によるキャンペーンの設定">

代理店は、主に以下の種類のトラフィックを計測できます。

* [セルフレポーティングネットワーク（SRN）](/docs/about-agency-accounts#セルフレポーティングネットワーク)
* [非SRN（アトリビューションリンクを使用するアドネットワーク）](/docs/about-agency-accounts#非srn)

<div id="important" />

> 🚧 **重要！**
>
> 代理店を利用している場合、連携済みパートナーを無効にしても、そのパートナーに紐づく代理店の一部のアトリビューション機能は自動的には無効になりません。
>
> 代理店のこれらの機能を完全に無効にするには、広告主がパートナーを無効にする前に、以下の設定を手動でオフにする必要があります。
>
> 1. インストールのビュースルーアトリビューション
> 2. クロスプラットフォームでのアトリビューション優先度を同等にする
>
> 広告主は、これらのトグルをオフにしてから、パートナーを無効にしてください。
>
> **注意：** これらの設定を先にオフにせずにパートナーを無効にすると、代理店が引き続きこれらのアトリビューション機能を利用できる場合があります。

<div id="self-reporting-ad-networks" />

### セルフレポーティングネットワーク

Meta ads、Google Ads、X Adsなどのセルフレポーティングネットワークでは、外部のアトリビューションリンクを使用しません。各ネットワークが独自の方式とAPIを提供しており、AppsFlyerはそれらを使用して新規インストールやアプリ内イベントなどの情報をやり取りします。

<div id="srn-configurations" />

#### SRNの設定

| SRN | 広告主によるSRNの初期設定 | 詳細 |
| --- | --- | --- |
| Apple Search Ads | 必要 | Apple Search Adsキャンペーンの代理店向け設定については、<Anchor target="_blank" href="/marketers/ja/docs/apple-ads-integration-setup#configuring-agencies-and-marketing-partners">こちら</Anchor>をご覧ください。 |
| Google Ads | 必要 | Google Adsキャンペーンの代理店向け設定については、<Anchor target="_blank" href="/marketers/ja/docs/google-ads-adwords-integration-setup-for-agencies">こちら</Anchor>をご覧ください。 |
| Google Marketing Platform（GMP） | 不要 | GMPには2種類のAPIがあります。 <Anchor target="_blank" href="/marketers/ja/docs/google-marketing-platform-display-video-360-dv360-integration#comparing-the-legacy-and-new-integrations">2つのAPIの違い</Anchor>を確認し、用途に合うものを選択してください。 |
| Meta ads  <br />および  <br />X Ads | 必要 | **注意：** このセクションではMeta adsについて説明します。 Facebookのソーシャル投稿のアトリビューションについては、[オウンドメディア](/docs/about-agency-accounts#owned-media%E2%80%94onelink-and-custom-links)をご覧ください。<br /><br /><strong>Meta adsとX Adsのすべてのキャンペーン名は、代理店アカウント名の後に「\_」を付けた文字列で始める必要があります。</strong>アカウント名はAppsFlyerで定義されています。<br />キャンペーン名が正しく設定されていない場合、広告主には表示されますが、代理店アカウントには表示されません。<br /><br />**注意：**<ul><li>代理店名は大文字と小文字が区別されます。</li><li>代理店向けの<Anchor target="_blank" href="/marketers/ja/docs/meta-ads-faq#attributing-agencies-with-facebook">Meta ads</Anchor>と<Anchor target="_blank" href="/marketers/ja/docs/x-ads-formerly-twitter-ads-faq-and-discrepancies#any-special-instructions-for-agencies">X Ads</Anchor>の設定については、それぞれの詳細をご覧ください。</li><li>ご不明な点がある場合は、[agency@appsflyer.com](mailto:agency@appsflyer.com)までお問い合わせください。</li></ul>**例**<br />agencyxが「agencyx\_brilliantcampaign」というMeta adsキャンペーンを運用すると、このキャンペーンはagencyxのアカウントに表示されます。<br /><br />一方、agencyzが「AgencyZ\_whathaveidonewrong」というX Adsキャンペーンを運用しても、その成果は表示されません。これは、キャンペーン名の代理店名部分が、登録されている代理店名と異なるためです（AとZが大文字になっています）。 |
| Snapchat | 不要 | Snapchatキャンペーンの代理店向け設定については、<Anchor target="_blank" href="/marketers/ja/docs/snapchat-advanced-srn-integration-setup">こちら</Anchor>をご覧ください。 |
| TikTok for Business | 必要 | TikTok for Businessキャンペーンの代理店向け設定については、<Anchor target="_blank" href="/marketers/ja/docs/tiktok-for-business-advanced-srn-integration-setup#setting-up-tiktok-for-business-for-agencies">こちら</Anchor>をご覧ください。 |
| Yahoo（Oath: Ad Platforms / Yahoo Gemini） | 必要 | Yahooキャンペーンの代理店向け設定については、<Anchor target="_blank" href="/marketers/ja/docs/yahoo-integration-setup#agency-configuration">こちら</Anchor>をご覧ください。 |

<div id="non-srns" />

### 非SRN

SRNとは異なり、大多数のアドネットワークはアトリビューションにアトリビューションリンクを使用します。 AppsFlyerの各ネットワークの設定画面には、<Anchor target="_blank" href="/marketers/ja/docs/set-up-an-integrated-partner#attribution-link-tab">アトリビューションリンクがあらかじめ用意されており</Anchor>、そのままコピーして使用できます。

代理店が行う手順も、広告主の場合とほぼ同じです。一般的なアドネットワークの設定画面を開くと、アトリビューションリンクがすでに表示されています。唯一の違いは、リンクに`af_prt`パラメータが自動的に追加される点です。

<div id="ad-network-configuration-visibility" />

#### アドネットワーク側での設定の表示

アドネットワーク側で連携設定を確認できるのは、広告主（アプリ所有者）が設定した場合のみです。代理店がアドネットワーク連携を有効にして設定しても、アドネットワーク側ではこのセクションが無効として表示されます。

<div id="af_prt-parameter" />

#### af\_prtパラメータ

`af_prt`パラメータの値は代理店名です。代理店名を`af_prt`パラメータで渡す際には、小文字に変換されます。

自社の代理店名を指定した`af_prt`がアトリビューションリンクに含まれていれば、新規インストールを自社の代理店アカウントにアトリビューションできます。含まれていない場合、新規インストールはアドネットワークに直接アトリビューションされます。

<Image align="center" alt="agency-af-prt.png" src="https://files.readme.io/44cb146719b79c3569647f7057fb111b53810bc8ac710bd4a8d5455d15202b56-30629262900241.png" />

**広告主から受け取ったリンクは使用しないでください**。誤ったアトリビューションを防ぐため、必ず自社のアカウントで取得したリンクを使用してください。

<div id="special-case-all-installs-and-all-launches-networks" />

#### 特別なケース ｜ すべてのインストール・起動のポストバックを受信するネットワーク

一部の非SRNでは、**そのネットワークにアトリビューションされていないデバイス**のポストバックも送信するよう広告主に求める、または送信を許可しています。

全インストールのポストバックを受信するネットワーク

流入元を問わず、アプリのすべての新規インストールのポストバックを受信するネットワーク

すべての起動のポストバックを受信するネットワーク

流入元を問わず、アプリが起動するたびに送られるポストバックを受信するネットワーク

全インストールのポストバックを受信するネットワークには、Vungle、Wechat、Startapp、Unity Adsなどがあります。

すべての起動のポストバックを受信するネットワークの一覧は、以下のとおりです。

| ネットワーク名 | ネットワークのPID（AppsFlyerのアトリビューションリンクで使用） |
| --- | --- |
| Supersonicads（ironSourceの旧ネットワーク） | supersonicads\_int |
| Adelphic Remarketing | adelphicremarketing\_int |
| Grow Mobile | growmobile\_int |
| ONE by AOL | advertising.com\_int |
| Lemmonet Mobile | lemmonetmobile\_int |
| Clickky | clickky\_int |
| Remerge | remerge\_int |
| MyThings | mythings\_int |
| TikTok for Business | bytedanceglobal\_int |

<div id="how-to-setup-agency-attribution-with-all-installslaunches-networks" />

#### すべてのインストール・起動のポストバックを受信するネットワークでの代理店アトリビューションの設定

これらのネットワークを利用する場合、代理店が獲得したインストール以外の情報も送信することになります。そのため、**代理店**が設定する前に、広告主がこれらのネットワークを設定する必要があります。

<div id="example" />

> 📄 **例**
>
> Tapjoyを例に、代理店アトリビューションの設定方法を説明します。
>
> 1. 広告主は、自社の管理画面でTapjoyの設定画面を開きます。
> 2. Tapjoyから**広告主**に発行されたTapjoy App IDを、**app\_id**欄に入力します。
> 3. 広告主は、**連携**タブ >［デフォルトポストバック］で、**オーガニックを含むすべてのメディアソース**を選択します。
> 4. 代理店は、自社の管理画面でTapjoyの設定画面を開きます。
> 5. Tapjoyから**代理店**に発行されたTapjoy App IDを、**app\_id**欄に入力します。

<div id="deep-linking" />

### ディープリンク

ディープリンクは、モバイルアプリを起動してユーザーに合わせたコンテンツを表示したり、アプリ内の特定の操作画面へ誘導したりする仕組みです。より優れたユーザー体験を提供し、エンゲージメントを高めることができます。

ディープリンクを利用するには、アプリ側にディープリンクの機能と、それを支える仕組みが実装されている必要があります。キャンペーンを設定する前に、アプリがディープリンクに対応しているかをアプリ所有者に確認してください。

<div id="retargeting" />

### リターゲティング

* * <Anchor target="_blank" href="/marketers/ja/docs/retargeting-attribution-guide">リターゲティングのアトリビューション</Anchor>では、既存ユーザーや過去にアプリを利用したユーザーをキャンペーンの対象にできます。リターゲティングキャンペーンを正しく機能させるには、ディープリンク機能が必要になることがよくあります。

<div id="in-app-events" />

### アプリ内イベント

アプリ所有者は、購入、チュートリアルの視聴、レベルのクリアなど、アプリ内のさまざまなイベントをAppsFlyerで記録・分析できます。代理店は、自社にアトリビューションされたイベントのデータを、自社アカウントのイベントページで確認できます。

<div id="in-app-event-postbacks" />

#### アプリ内イベントポストバック

広告主から権限を付与された代理店は、アドネットワークへの<Anchor target="_blank" href="/marketers/ja/docs/in-app-event-postback-configuration">アプリ内イベントポストバック</Anchor>（<Anchor target="_blank" href="/marketers/ja/docs/measure-sessions">af\_app\_openedイベント</Anchor>を含む）を設定できます。

代理店は、アドネットワークがそのネットワーク自身へのアプリ内イベントポストバックを設定できるように、権限を付与できます。 広告主は、代理店の権限タブで<Anchor target="_blank" href="/marketers/ja/docs/set-up-an-integrated-partner#代理店の権限">権限を付与します</Anchor>。

</Accordion>

<div id="reporting-for-agencies" />

<Accordion title="代理店向けのレポート">

* トラフィックの統計データは、AppsFlyerの管理画面から直接確認・ダウンロードできます。
* レポートには、AppsFlyer管理画面の<Anchor target="_blank" href="/marketers/ja/docs/raw-data-reporting-overview">データのエクスポート</Anchor>ページからアクセスします。 <Anchor target="_blank" href="/partners/ja/docs/data-locker-reports-for-agencies">Data Locker</Anchor>からコホートレポートにアクセスすることもできます。
* 利用できるレポートの種類は以下のとおりです。
  * 集計データ
  * ローデータ
* 多くの場合、広告主と代理店がダッシュボードやレポートなどでアクセスできるデータは異なります。
* 通常、代理店が担当するのは広告主のトラフィックの一部のみであるため、広告主と比べてアクセスできるデータが限られています。
* こうした違いについては、<Anchor target="_blank" href="/marketers/ja/docs/manage-data-access-permissions">こちらの記事</Anchor>で詳しく説明しています。以下のセクションでは、主な違いを紹介します。

<div id="note-1" />

> 📘 **注意**
>
> Meta adsとX Adsの利用規約により、第三者にあたる**代理店**は、**Meta adsまたはX Adsから発生したトラフィックのローデータレポートにアクセスできません**。

<div id="access-to-aggregate-data" />

### 集計データへのアクセス

* 代理店アカウントでは、パフォーマンスレポート（集計データレポート）をデフォルトで利用できます。 関連情報：<Anchor target="_blank" href="/marketers/ja/docs/aggregated-and-analytics-reporting-overview">集計パフォーマンスレポート</Anchor>
* オーガニックの集計データレポートにアクセスするには、広告主による<Anchor target="_blank" href="/marketers/ja/docs/set-up-an-integrated-partner#代理店の権限">権限付与</Anchor>が必要です。
* 代理店は、リテンションレポート、コホートレポート、Protect360ダッシュボードへのアクセス権限を付与してもらうことができます。広告主が**連携済みパートナー**の**権限**タブで、それぞれ<Anchor target="_blank" href="/marketers/ja/docs/set-up-an-integrated-partner#代理店の権限">［**リテンションレポートとコホートレポートへのアクセスを許可**］</Anchor>、または<Anchor target="_blank" href="/marketers/ja/docs/set-up-an-integrated-partner#代理店の権限">［**Protect360ダッシュボードへのアクセスを許可**］</Anchor>を有効にする必要があります。

<div id="access-to-raw-data" />

### ローデータへのアクセス

<Anchor target="_blank" href="/marketers/ja/docs/raw-data-reporting-overview">ローデータレポート</Anchor>は、アトリビューション情報を含むユーザー単位のデータレポートで、内容別に分かれています。

<div id="time-zone-and-currency" />

### タイムゾーンと通貨

代理店には、アプリに設定されたタイムゾーンと通貨でデータが表示されます。これらの設定を変更できるのは広告主のみです。

<div id="cost-reporting" />

### コストのレポート

代理店は、<Anchor target="_blank" href="/marketers/ja/docs/roi360-cost-aggregation-overview#ad-networks-supporting-cost-api">コストデータに対応する</Anchor>連携済みパートナーの設定時に、［**コストデータを取得**］を有効にできます。

**［コストデータを取得］を有効にする手順：**

1. AppsFlyerのサイドメニューで、**連携** > **連携済みパートナー**を選択します。
2. コストに対応するパートナーに絞り込みます。**連携済みパートナー**ページの上部で、**対応機能** > **コスト**を選択します。
3. パートナーを選択します。**連携**タブが開きます。**コスト**タブに移動します。
4. ［**コストデータを取得**］をオンにします。
5. このパートナーのAPIキーを入力します。
6. **保存**をクリックします。

<div id="accessing-and-viewing-cost-data" />

#### コストデータへのアクセスと表示

代理店は、以下のデータソースでコストデータを確認できます。

* **オーバービュー**ページ：このページの**集計パフォーマンスレポート**にコストデータが表示されます。
* **レポート**：**ローデータレポート**の**インストール**や、**パフォーマンスレポート**の<strong>パートナー（メディアソース）</strong>など、エクスポートしたレポートでコストデータを確認できます。

<div id="hybrid-account-data-access" />

### ハイブリッドアカウントでのデータアクセス

ハイブリッドアカウントは、一部のアプリを代理店（アプリのパートナー）として管理し、他のアプリを広告主（アプリ所有者）として管理する代理店アカウントです。

以下のアカウント単位の機能には、利用上の制限があります。

* <Anchor target="_blank" href="/marketers/ja/docs/custom-dashboards">カスタムダッシュボード</Anchor>：代理店アカウントとハイブリッドアカウントでは利用できません。
* コホートレポート：広告主の許可を得て利用できます。
* Protect360：広告主の許可を得て利用できます。

ハイブリッドアカウントでは、これらの機能が管理画面に表示される場合がありますが、開こうとすると404エラーが発生します。

これらの機能を利用したい場合は、広告主アカウントを新たに作成し、広告主として管理するアプリと代理店として管理するアプリを分けることをお勧めします。上記の機能を有効にすると、広告主アカウントで利用できるようになります。

</Accordion>

<div data-zendesk-anchors="about-agency-accounts=%E4%BB%A3%E7%90%86%E5%BA%97%E3%82%A2%E3%82%AB%E3%82%A6%E3%83%B3%E3%83%88%E3%81%AB%E3%81%A4%E3%81%84%E3%81%A6 h_01HDNYNZYR2FTMQ71EV2AY3A3A=%E4%BB%A3%E7%90%86%E5%BA%97%E3%82%A2%E3%82%AB%E3%82%A6%E3%83%B3%E3%83%88%E3%81%AB%E3%81%A4%E3%81%84%E3%81%A6 agency-access-to-marketer-data=%E4%BB%A3%E7%90%86%E5%BA%97%E3%81%AB%E3%82%88%E3%82%8B%E5%BA%83%E5%91%8A%E4%B8%BB%E3%83%87%E3%83%BC%E3%82%BF%E3%81%B8%E3%81%AE%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9 h_01HDNYNZYRZKK97GZ6R0MB9RQN=%E4%BB%A3%E7%90%86%E5%BA%97%E3%81%AB%E3%82%88%E3%82%8B%E5%BA%83%E5%91%8A%E4%B8%BB%E3%83%87%E3%83%BC%E3%82%BF%E3%81%B8%E3%81%AE%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9 agency-access-to-ad-network-integrations=%E4%BB%A3%E7%90%86%E5%BA%97%E3%81%AB%E3%82%88%E3%82%8B%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E9%80%A3%E6%90%BA%E3%81%B8%E3%81%AE%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9 h_01J00RYT8J0MBPHTGK5T4WEE43=%E4%BB%A3%E7%90%86%E5%BA%97%E3%81%AB%E3%82%88%E3%82%8B%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E9%80%A3%E6%90%BA%E3%81%B8%E3%81%AE%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9 h_01HJR00RGQX0CQEHDS9BHBGJD4=%E6%B3%A8%E6%84%8F agency-transparency=%E9%81%8B%E7%94%A8%E5%AA%92%E4%BD%93%E3%81%AE%E9%96%8B%E7%A4%BA%E8%A8%AD%E5%AE%9A h_01HDNYNZYRYHJ98YQWVVENZ07P=%E9%81%8B%E7%94%A8%E5%AA%92%E4%BD%93%E3%81%AE%E9%96%8B%E7%A4%BA%E8%A8%AD%E5%AE%9A comparing-different-types-of-accounts=%E3%82%A2%E3%82%AB%E3%82%A6%E3%83%B3%E3%83%88%E3%81%AE%E7%A8%AE%E9%A1%9E%E3%81%AB%E3%82%88%E3%82%8B%E9%81%95%E3%81%84 h_01HDNYNZYR65409AGM9F2PZRC8=%E3%82%A2%E3%82%AB%E3%82%A6%E3%83%B3%E3%83%88%E3%81%AE%E7%A8%AE%E9%A1%9E%E3%81%AB%E3%82%88%E3%82%8B%E9%81%95%E3%81%84 h_01HDNYNZYS7A2H60EEAJ114VSM=agency-versus-marketer-accounts differences-between-marketer-and-agency-accounts=%E5%BA%83%E5%91%8A%E4%B8%BB%E3%82%A2%E3%82%AB%E3%82%A6%E3%83%B3%E3%83%88%E3%81%A8%E4%BB%A3%E7%90%86%E5%BA%97%E3%82%A2%E3%82%AB%E3%82%A6%E3%83%B3%E3%83%88%E3%81%AE%E9%81%95%E3%81%84 h_01HDNYNZYSS7WSQ07S7KRADN7Z=%E5%BA%83%E5%91%8A%E4%B8%BB%E3%82%A2%E3%82%AB%E3%82%A6%E3%83%B3%E3%83%88%E3%81%A8%E4%BB%A3%E7%90%86%E5%BA%97%E3%82%A2%E3%82%AB%E3%82%A6%E3%83%B3%E3%83%88%E3%81%AE%E9%81%95%E3%81%84 features-available-to-agencies=%E4%BB%A3%E7%90%86%E5%BA%97%E3%81%8C%E5%88%A9%E7%94%A8%E3%81%A7%E3%81%8D%E3%82%8B%E6%A9%9F%E8%83%BD h_01HDNYNZYSX4WPQKS0H6JN6FCP=%E4%BB%A3%E7%90%86%E5%BA%97%E3%81%8C%E5%88%A9%E7%94%A8%E3%81%A7%E3%81%8D%E3%82%8B%E6%A9%9F%E8%83%BD h_01HDNYNZYS8KRSPM5CPVJEJ74Y=agency-vs-ad-network-account differences-between-ad-network-and-agency-accounts=%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E3%82%A2%E3%82%AB%E3%82%A6%E3%83%B3%E3%83%88%E3%81%A8%E4%BB%A3%E7%90%86%E5%BA%97%E3%82%A2%E3%82%AB%E3%82%A6%E3%83%B3%E3%83%88%E3%81%AE%E9%81%95%E3%81%84 h_01HDNYNZYS4VPZMY34WA3SG5JT=%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E3%82%A2%E3%82%AB%E3%82%A6%E3%83%B3%E3%83%88%E3%81%A8%E4%BB%A3%E7%90%86%E5%BA%97%E3%82%A2%E3%82%AB%E3%82%A6%E3%83%B3%E3%83%88%E3%81%AE%E9%81%95%E3%81%84 agency-accounts%E2%80%94campaigns-and-reporting=%E4%BB%A3%E7%90%86%E5%BA%97%E3%82%A2%E3%82%AB%E3%82%A6%E3%83%B3%E3%83%88--%E3%82%AD%E3%83%A3%E3%83%B3%E3%83%9A%E3%83%BC%E3%83%B3%E3%81%A8%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88 h_01HDNYNZYS32SNR5F0WKJ4G9Q1=%E4%BB%A3%E7%90%86%E5%BA%97%E3%82%A2%E3%82%AB%E3%82%A6%E3%83%B3%E3%83%88--%E3%82%AD%E3%83%A3%E3%83%B3%E3%83%9A%E3%83%BC%E3%83%B3%E3%81%A8%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88 h_01HDNYNZYSNF2RQ3E7PM4HK433=agency-setting-up-campaigns h_01KC9MDDRPTB05PV6NCGZVFRMJ=%E9%87%8D%E8%A6%81 selfreporting-ad-networks=%E3%82%BB%E3%83%AB%E3%83%95%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%86%E3%82%A3%E3%83%B3%E3%82%B0%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF h_01HDNYNZYS8X1VA4T46DQYQZFE=%E3%82%BB%E3%83%AB%E3%83%95%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%86%E3%82%A3%E3%83%B3%E3%82%B0%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF srn-configurations=srn%E3%81%AE%E8%A8%AD%E5%AE%9A h_01HDNYNZYS8AM2MFPRXFA4JXNS=srn%E3%81%AE%E8%A8%AD%E5%AE%9A h_01HDNYNZYSFXZXR99T6ME2R43F=%E4%BE%8B nonsrns=%E9%9D%9Esrn h_01HDNYNZYSN28VZQKCBRGXAVY0=%E9%9D%9Esrn ad-network-configuration-visibility=%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E5%81%B4%E3%81%A7%E3%81%AE%E8%A8%AD%E5%AE%9A%E3%81%AE%E8%A1%A8%E7%A4%BA h_01HDNYNZYSG5MQDDKV55HF4X9C=%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E5%81%B4%E3%81%A7%E3%81%AE%E8%A8%AD%E5%AE%9A%E3%81%AE%E8%A1%A8%E7%A4%BA af_prt-parameter=af_prt%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF h_01HDNYNZYSC7XNJCJ1F27KTM9Z=af_prt%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF special-case-allinstalls-and-alllaunches-networks=%E7%89%B9%E5%88%A5%E3%81%AA%E3%82%B1%E3%83%BC%E3%82%B9--%E3%81%99%E3%81%B9%E3%81%A6%E3%81%AE%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E8%B5%B7%E5%8B%95%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%82%92%E5%8F%97%E4%BF%A1%E3%81%99%E3%82%8B%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF h_01HDNYNZYSB4MKXD47E1VHDN62=%E7%89%B9%E5%88%A5%E3%81%AA%E3%82%B1%E3%83%BC%E3%82%B9--%E3%81%99%E3%81%B9%E3%81%A6%E3%81%AE%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E8%B5%B7%E5%8B%95%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%82%92%E5%8F%97%E4%BF%A1%E3%81%99%E3%82%8B%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF how-to-setup-agency-attribution-with-all-installslaunches-networks=%E3%81%99%E3%81%B9%E3%81%A6%E3%81%AE%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E8%B5%B7%E5%8B%95%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%82%92%E5%8F%97%E4%BF%A1%E3%81%99%E3%82%8B%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E3%81%A7%E3%81%AE%E4%BB%A3%E7%90%86%E5%BA%97%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%81%AE%E8%A8%AD%E5%AE%9A h_01HDNYNZYSHNV2B27JQV4EEVFM=%E3%81%99%E3%81%B9%E3%81%A6%E3%81%AE%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E8%B5%B7%E5%8B%95%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%82%92%E5%8F%97%E4%BF%A1%E3%81%99%E3%82%8B%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E3%81%A7%E3%81%AE%E4%BB%A3%E7%90%86%E5%BA%97%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%81%AE%E8%A8%AD%E5%AE%9A h_01HDNYNZYS5WYADGW24AVK9RCZ=%E4%BE%8B deep-linking=%E3%83%87%E3%82%A3%E3%83%BC%E3%83%97%E3%83%AA%E3%83%B3%E3%82%AF h_01HDNYNZYS5W0SMCF1YC6C3G4C=%E3%83%87%E3%82%A3%E3%83%BC%E3%83%97%E3%83%AA%E3%83%B3%E3%82%AF retargeting=%E3%83%AA%E3%82%BF%E3%83%BC%E3%82%B2%E3%83%86%E3%82%A3%E3%83%B3%E3%82%B0 h_01HDNYNZYS3Z7RE51M7G7386VZ=%E3%83%AA%E3%82%BF%E3%83%BC%E3%82%B2%E3%83%86%E3%82%A3%E3%83%B3%E3%82%B0 inapp-events=%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88 h_01HDNYNZYTDFN4MB6QBEQ8P5XW=%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88 inapp-event-postbacks=%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF h_01HMDP38S3NPE5R4QZJ5CW404W=%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF h_01HDNYNZYTA767NGSTNECTBCV2=reporting-for-agencies h_01HDNYNZYTYBWGMY2PP8MPQE2F=%E6%B3%A8%E6%84%8F-1 access-to-performance-reports=%E9%9B%86%E8%A8%88%E3%83%87%E3%83%BC%E3%82%BF%E3%81%B8%E3%81%AE%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9 h_01HDNYNZYTDH4S38XG3JCZQYJJ=%E9%9B%86%E8%A8%88%E3%83%87%E3%83%BC%E3%82%BF%E3%81%B8%E3%81%AE%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9 access-to-raw-data=%E3%83%AD%E3%83%BC%E3%83%87%E3%83%BC%E3%82%BF%E3%81%B8%E3%81%AE%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9 h_01HDNYNZYT4ZKBNGDR3QR1VTEZ=%E3%83%AD%E3%83%BC%E3%83%87%E3%83%BC%E3%82%BF%E3%81%B8%E3%81%AE%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9 time-zone-and-currency=%E3%82%BF%E3%82%A4%E3%83%A0%E3%82%BE%E3%83%BC%E3%83%B3%E3%81%A8%E9%80%9A%E8%B2%A8 h_01HDNYNZYT97ET1TQHKSRDMWDC=%E3%82%BF%E3%82%A4%E3%83%A0%E3%82%BE%E3%83%BC%E3%83%B3%E3%81%A8%E9%80%9A%E8%B2%A8 cost-reporting=%E3%82%B3%E3%82%B9%E3%83%88%E3%81%AE%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88 h_01HDNYNZYTYT9NHMHQQ77PK8CQ=%E3%82%B3%E3%82%B9%E3%83%88%E3%81%AE%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88 accessing-and-viewing-cost-data=%E3%82%B3%E3%82%B9%E3%83%88%E3%83%87%E3%83%BC%E3%82%BF%E3%81%B8%E3%81%AE%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9%E3%81%A8%E8%A1%A8%E7%A4%BA h_01HDNYNZYTWB5WVYY8C347G1ME=%E3%82%B3%E3%82%B9%E3%83%88%E3%83%87%E3%83%BC%E3%82%BF%E3%81%B8%E3%81%AE%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9%E3%81%A8%E8%A1%A8%E7%A4%BA hybrid-account-data-access=%E3%83%8F%E3%82%A4%E3%83%96%E3%83%AA%E3%83%83%E3%83%89%E3%82%A2%E3%82%AB%E3%82%A6%E3%83%B3%E3%83%88%E3%81%A7%E3%81%AE%E3%83%87%E3%83%BC%E3%82%BF%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9 h_01HDNYNZYTKZTCBSBKZEJ7M0JN=%E3%83%8F%E3%82%A4%E3%83%96%E3%83%AA%E3%83%83%E3%83%89%E3%82%A2%E3%82%AB%E3%82%A6%E3%83%B3%E3%83%88%E3%81%A7%E3%81%AE%E3%83%87%E3%83%BC%E3%82%BF%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9" />
