---
title: 代理店向けスタートガイド
metadata:
  keywords:
    - Agency Account
    - Agency
    - permissions
    - Advertisers
    - Agencies
    - Partners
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
  created_at: '2019-09-02T12:50:49Z'
  edited_at: '2026-11-12T12:07:28Z'
  id: 360002381617
  locale: ja
  section: Agency onboarding
  section_id: 6551110223889
  url: https://support.appsflyer.com/hc/ja/articles/360002381617
---
> **概要：** 代理店アカウントを設定し、クライアントのキャンペーンの計測を始めましょう。

<Embed title="代理店向けスタートガイド" typeOfEmbed="iframe" url="https://fast.wistia.com/embed/iframe/54qzpj1lm7" providerUrl="https://fast.wistia.com" />


<div id="appsflyer-attribution-model" />

## AppsFlyerのアトリビューションモデル

設定を進める前に、AppsFlyerのアトリビューションの仕組みを理解しておくことが重要です。このセクションでは、最初のクリックやインプレッションから、インストールやイベントのアトリビューション、さらにその後の処理までの流れを説明します。

<Image align="center" alt="ua-agency-flow.png" src="https://files.readme.io/09b001f7b5395ffa9c6e7f5abf4e7df5919fd9964ea17fa2934579f513fdb615-360004474817.png" />

1. 広告主、または広告主に代わって運用する代理店が、AppsFlyerのアトリビューションリンクを使用して、特定のアドネットワークでキャンペーンを設定します。
2. ユーザーが、バナーやオファーへのリンクなどの広告をクリックします。
3. 広告に設定されたAppsFlyerのアトリビューションリンクに、クリック時に収集された情報が追加されます。 AppsFlyerは、そのリンクから情報を取得し、データベースに保存します。
4. ユーザーがアプリストアにリダイレクトされます。
5. ユーザーがアプリをインストールし、初めて起動します。アプリに実装されたAppsFlyer SDKが、アプリのインストール先デバイスの情報をAppsFlyerのサーバーに送信します。
6. AppsFlyerは、<Anchor target="_blank" href="/marketers/ja/docs/appsflyer-attribution-model">アトリビューション方式</Anchor>を使用して、このデータをクリックのデータベースと照合します。
7. 一致するデータが見つかった場合、そのインストールを該当するクリックにアトリビューションします。見つからなかった場合は、オーガニックのインストールとして扱います。
8. アトリビューションが確定すると、インストールが広告主と代理店のダッシュボードやレポートに表示されます（<Anchor target="_blank" href="/partners/ja/docs/about-agency-accounts#セルフレポーティングネットワーク">Meta adsとX Adsを除く</Anchor>）。
9. 続いて、コンバージョンの詳細を含むポストバックをアドネットワークに送信します。アドネットワークは、その情報をさらなる最適化に活用できます。

<div id="agency-role-in-mobile-attribution-chain" />

## モバイルアトリビューションにおける代理店の役割

アプリを所有する広告主は、マーケティング施策の成果を数値で把握するために、AppsFlyer SDKをアプリに実装します。

アプリ所有者が、マーケティング代理店に広告キャンペーンの運用を委託する場合もあります。その場合、代理店にはAppsFlyerアカウントが必要で、広告主は代理店に<Anchor target="_blank" href="/marketers/ja/docs/set-up-an-integrated-partner#代理店の権限">アプリへのアクセス権限</Anchor>を付与する必要があります。

つまり、代理店はアプリを所有するのではなく、利用するマーケティングチャネルでアプリをプロモーションします。SDK実装などの技術的な作業には関与しません。代理店が操作できる機能の範囲は、広告主から付与された権限によって異なります。

代理店が配信した広告にインストールがアトリビューションされると、代理店のダッシュボードに表示されます。アプリ所有者もそのインストールを確認でき、代理店にアトリビューションされていることが分かります。

注意：自社でアプリを所有している場合、またはマーケティングに加えて開発も担当している場合は、広告主アカウントを作成してください。

<div id="pricing" />

## 料金

代理店アカウントで利用できる機能の範囲は、アプリごとに所有者から付与される権限によって異なります。そのため、代理店アカウントは**無料**で提供され、アトリビューションの料金はアプリ所有者にのみ請求されます。アプリ所有者と代理店は、報酬の算定にAppsFlyerのアトリビューションデータを利用できます。

<div id="getting-started" />

## 利用開始の手順

新しい代理店アカウントを設定する手順：

1. <Anchor target="_blank" href="https://www.appsflyer.com/start/agencies/">登録フォーム</Anchor>に必要事項を入力します。
   * 登録には、自社のドメインのメールアドレスを使用してください。
   * 既存のAppsFlyerアカウントに紐づいていないメールアドレスを使用してください。
2. 登録の完了に必要な追加情報について、AppsFlyerの代理店担当チームから連絡する場合があります。
3. アカウントが有効になると通知が届き、AppsFlyerの利用を開始できます。

<div id="adding-team-members" />

## チームメンバーの追加

アカウントの利用を開始すると、アカウント管理者（アカウントを作成したユーザー）がチームメンバーを追加できます。追加したメンバーには、代理店が管理するアプリの一部またはすべてへのアクセス権限を付与できます。チームメンバーの追加方法は、こちらをご覧ください。

<div id="adding-apps-to-your-account" />

## アカウントへのアプリの追加

作成直後のアカウントには、アプリが紐づいていません。

<Image align="center" alt="agency-start.png" src="https://files.readme.io/b536dde5f7cc886e7fc6ff22f15c402cea5cf68824fd92f242d13037824072d5-360003986997.png" />

代理店の担当者やチームが以下の操作を行うには、アプリ所有者による権限付与が必要です。

* アプリのダッシュボードへのアクセス
* 設定の変更
* キャンペーンの運用

広告主は、管理画面から直接、<Anchor target="_blank" href="/marketers/ja/docs/set-up-an-integrated-partner#代理店の権限">代理店にアクセス権限を付与します</Anchor>。アカウントの設定を完了し、アプリへのアクセス権限が付与されると、AppsFlyerの機能を使ってキャンペーンの運用を始められます。

<div id="what-does-it-mean-to-get-permission-from-a-marketer" />

### 広告主からの権限付与で可能になること

広告主から権限を付与されると、以下が可能になります。

* 自社のアカウントにアプリが表示されます。
* そのアプリのアドネットワーク連携を設定できます。ただし、アプリ所有者による設定が必要な一部のネットワークは除きます。
* キャンペーンで使用するアトリビューションリンクを作成できます。
* 対応するパートナーとのコスト連携を設定できます。
* アプリのデータを閲覧できます。
* アドネットワークとそのチームメンバーに、アプリの基本情報を閲覧する権限を付与できます。  

  <div id="note" />

  > 📘 **注意**
  >
  > 代理店は、アドネットワークの権限全体を制御するトグルと、その配下にある個別の権限を操作できるようになります。これらの設定は代理店と広告主の双方が変更でき、いずれかが最後に行った変更が現在の設定として適用されます。


追加の権限には、コホートレポート、Protect360ダッシュボード、オーガニックの集計データへのアクセスなどがあります。詳しくは、<Anchor target="_blank" href="/marketers/ja/docs/set-up-an-integrated-partner#代理店の権限">アドネットワークに関する各種権限の説明</Anchor>をご覧ください。

<div id="app-list" />

### アプリ一覧

広告主から権限を付与されると、アプリの一覧ページにそのアプリが表示されます。

アカウントのアプリ一覧ページには、最大1,000件のアプリが表示されます。アクセス権限を持つアプリが1,000件を超える場合、一部のアプリは一覧に表示されません。一覧に表示されないアプリも、検索して見つけることができます。

<Image align="center" alt="agency-apps.png" src="https://files.readme.io/6ec28125c938a5fb90d6a5bfe80ef40225432c222dcd4fafd747eeba529f1c49-360003722277.png" />

<div id="searching-for-apps" />

#### アプリの検索

1. アカウントの上部メニューから、**マイアプリ**を選択します。
2. 検索欄に、以下のような検索語を入力します。
   * アプリ名
   * アプリID
   * アプリ所有者のメールアドレス

<div id="agency-dashboard" />

## 代理店のダッシュボード

アプリ一覧でアプリをクリックすると、そのアプリの<Anchor target="_blank" href="/marketers/ja/docs/getting-started-with-appsflyer-dashboards">ダッシュボード</Anchor>が開きます。キャンペーンの運用を開始すると、自社にアトリビューションされた集計データがここに表示されます。

<Image align="center" alt="agency-dashboard.png" src="https://files.readme.io/5f541770f60ba7d212c9f18e3a14d625758c5d8911997ce4cc39333ee7530244-360003815398.png" />

代理店アカウントでは、以下のダッシュボードにデフォルトでアクセスできます。

* LTVのオーバービューダッシュボード
* アプリ内イベントダッシュボード
* リターゲティングダッシュボード

<div id="running-campaigns" />

## キャンペーンの運用

<div id="self-reporting-networks-srns" />

### セルフレポーティングネットワーク（SRN）

SRNは、Self-attributing network（SAN）とも呼ばれるネットワークです。クリックなどのデータをレポートする際にAppsFlyerのアトリビューションリンクを必要とせず、AppsFlyerとの直接連携を利用します。代表的なSRNには、<Anchor target="_blank" href="/marketers/ja/docs/meta-ads-faq#attributing-agencies-with-facebook">Meta ads</Anchor>、<Anchor target="_blank" href="/marketers/ja/docs/x-ads-formerly-twitter-ads-faq-and-discrepancies#any-special-instructions-for-agencies">X Ads</Anchor>、<Anchor target="_blank" href="/marketers/ja/docs/google-ads-adwords-integration-setup-for-agencies">Google Ads</Anchor>、<Anchor target="_blank" href="/marketers/ja/docs/snapchat-advanced-srn-integration-setup">Snapchat</Anchor>、DoubleClick、<Anchor target="_blank" href="/marketers/ja/docs/apple-ads-integration-setup">Apple Ads Search</Anchor>、<Anchor target="_blank" href="/marketers/ja/docs/yahoo-integration-setup">Yahoo</Anchor>、<Anchor target="_blank" href="/marketers/ja/docs/yahoo-japan-search-ads-campaign-configuration#agency-integration">Yahoo! JAPAN</Anchor>などがあります。

これらのネットワークの多くでは、代理店向けの特別な設定が必要です。たとえば、Meta adsとX Adsの連携設定を行えるのはアプリ所有者のみです。そのため、インストールが代理店に正しくアトリビューションされるよう、代理店のキャンペーン名は必ず代理店名で始める必要があります。

各ネットワークのガイドや代理店向けの設定手順は、上記のリンクをご覧ください。

<div id="non-srns" />

### 非SRN

大多数のアドネットワークでは、広告にアトリビューションリンクを設定する必要があります。これらのネットワークでのキャンペーン運用については、<Anchor target="_blank" href="/partners/ja/docs/about-agency-accounts#非srn">こちら</Anchor>をご覧ください。

<div id="sandbox-attribution-agency-campaigns" />

### Sandboxアトリビューションを利用する代理店キャンペーン

GoogleのAndroidに組み込まれたSandboxアトリビューションの仕組みでは、広告IDを使用せずにキャンペーンの成果を計測できます。 GoogleのSandboxアトリビューションのプロセスには代理店が含まれていないため、AppsFlyerは代理店に直接アトリビューションすることはできません。それでも、Sandboxで実施する代理店のキャンペーンについて、アトリビューションデータを提供することは可能です。

<div id="campaign-naming" />

#### キャンペーン名の設定

AppsFlyerのSandboxダッシュボードにキャンペーンを表示するには、キャンペーン名に自社のパートナー識別子を含め、以下の順で構成します。

* 自社のaf\_prt（<Anchor target="_blank" href="/partners/ja/docs/about-agency-accounts#af_prtパラメータ">af\_prtの概要と確認方法</Anchor>）
* アンダースコア
* 自社の命名規則に従ったキャンペーン名

たとえば、af\_prtがAgencyXの場合、キャンペーン名は以下のようになります。

`AgencyX_SummerSale`

<div id="note-1" />

> 📘 **注意**
>
> * Sandboxアトリビューションを利用する代理店キャンペーンでも、運用媒体は広告主に開示されます。キャンペーンを配信するアドネットワークの情報は隠されません。

<div id="skadnetwork-agency-campaigns" />

### SKAdNetworkを利用する代理店キャンペーン

AppleのiOSに組み込まれたSKAdNetworkの仕組みでは、IDFAや広告IDを使用せずにキャンペーンの成果を計測できます。 AppleのSKAdNetworkアトリビューションのプロセスには代理店が含まれていないため、AppsFlyerは代理店に直接アトリビューションすることはできません。それでも、SKAdNetworkで実施する代理店のキャンペーンについて、アトリビューションデータを提供することは可能です。

<div id="campaign-naming-1" />

#### キャンペーン名の設定

AppsFlyerのSKAdNetworkダッシュボードにキャンペーンを表示するには、SKAdNetworkで設定するキャンペーン名に自社のパートナー識別子を含め、以下の順で構成します。

* 自社のaf\_prt（<Anchor target="_blank" href="/partners/ja/docs/about-agency-accounts#af_prtパラメータ">af\_prtの概要と確認方法</Anchor>）
* アンダースコア
* 自社の命名規則に従ったキャンペーン名

たとえば、af\_prtがAgencyXの場合、キャンペーン名は以下のようになります。

`AgencyX_SummerSale`

<div id="note-2" />

> 📘 **注意**
>
> * SKAdNetworkを利用する代理店キャンペーンでも、運用媒体は広告主に開示されます。キャンペーンを配信するアドネットワークの情報は隠されません。 iOS 15以降では、広告主（アプリ所有者）が<Anchor target="_blank" href="https://developer.apple.com/documentation/storekit/skadnetwork/receiving_ad_attributions_and_postbacks">ポストバックのコピーを直接受信するよう選択できる</Anchor>点にも注意してください。
> * 広告主が、連携タブでアドネットワークの［**パートナーを有効にする**］設定をオンにしていることを確認してください。この設定がオフの場合、AppsFlyerはデコード済みのポストバックデータをネットワークに共有できず、ネットワーク側でのレポート作成や最適化に影響します。これは、代理店側の管理画面で操作できる［パートナーを有効にする］設定とは別に必要です。

<div id="access-to-skan-conversion-studio" />

#### SKAN Conversion Studioへのアクセス

代理店は、<Anchor target="_blank" href="/marketers/ja/docs/skan-conversion-studio#skan-conversion-studioの基本">Conversion Studio</Anchor>で広告主のSKANコンバージョン値マッピング設定を<Anchor target="_blank" href="/marketers/ja/docs/skan-conversion-studio#view-cv-mapping">閲覧・ダウンロード</Anchor>できますが、設定や編集はできません。

<div id="skadnetwork-dashboard" />

#### SKAdNetworkダッシュボード

<Embed title="代理店向けスタートガイド" typeOfEmbed="iframe" url="https://fast.wistia.com/embed/iframe/jkm7se0jym" providerUrl="https://fast.wistia.com" />

**関連情報：**

* <Anchor target="_blank" href="/marketers/ja/docs/about-att-and-skan">SKAdNetworkクイックスタートガイド</Anchor>
* <Anchor target="_blank" href="/marketers/ja/docs/skadnetwork-skan-overview-dashboard-by-appsflyer">SKAdNetworkダッシュボード</Anchor>
* <Anchor target="_blank" href="/marketers/ja/docs/skadnetwork-skan-solution-guide">SKAdNetworkソリューション</Anchor>

<div id="single-source-of-truth-ssot-for-agencies" />

### 代理店向けSSOT（Single Source of Truth）

SSOTは、異なるモデルのアトリビューションデータを組み合わせ、重複するインストールと、それに伴うコスト・収益関連の指標を除外することで、すべてのアトリビューション方式を統合します。これにより、eCPI、ROI、ROASなどを正しく算出できます。

代理店は、オーバービューダッシュボードでSSOTデータにアクセスできますが、API経由ではアクセスできません。

オーバービューダッシュボードにSSOTフラグを表示するには、広告主がConversion StudioでSSOTをオンにする必要があります。

**関連情報：**

* <Anchor target="_blank" href="/marketers/ja/docs/single-source-of-truth-ssot-guide-for-ios-attribution">iOSアトリビューション向けSSOT（Single Source of Truth）ガイド</Anchor>

<div id="what-else-you-can-do" />

## その他の活用方法

* ユーザーのリテンションを計測
* アプリ内イベントを活用したキャンペーンの最適化
* <Anchor target="_blank" href="/marketers/ja/docs/retargeting-attribution-guide">リターゲティング</Anchor>キャンペーンの実施
* <Anchor target="_blank" href="/marketers/ja/docs/manage-data-access-permissions">データ</Anchor>のエクスポート
* <Anchor target="_blank" href="/marketers/ja/docs/registering-test-devices">テストデバイスの登録</Anchor>
* など、さまざまな機能を活用できます。

代理店アカウントのさらに詳しい活用方法は、<Anchor target="_blank" href="/partners/ja/docs/about-agency-accounts#agency-setting-up-campaigns">こちら</Anchor>をご覧ください。

分からない用語はありませんか？<Anchor target="_blank" href="/marketers/ja/docs/appsflyer-knowledge-base-glossary">用語集</Anchor>で確認できます。

技術的な疑問をすぐに解決したい場合は、まずヘルプセンターを検索してください。解決に役立つ情報が見つかるかもしれません。解決できない場合は、管理画面の右下からサポートチームにお問い合わせください。

<div data-zendesk-anchors="appsflyer-attribution-model=appsflyer%E3%81%AE%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%A2%E3%83%87%E3%83%AB h_01HFXXKCMW7EREMC7KEYTF3ERH=appsflyer%E3%81%AE%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%A2%E3%83%87%E3%83%AB h_01KZTW5D6QWFP2Z3J31M9B6QKR=appsflyer%E3%81%AE%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%A2%E3%83%87%E3%83%AB agency-role-in-mobile-attribution-chain=%E3%83%A2%E3%83%90%E3%82%A4%E3%83%AB%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%81%AB%E3%81%8A%E3%81%91%E3%82%8B%E4%BB%A3%E7%90%86%E5%BA%97%E3%81%AE%E5%BD%B9%E5%89%B2 h_01HFXXKCMW987FV2PB4EPXH92Z=%E3%83%A2%E3%83%90%E3%82%A4%E3%83%AB%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%81%AB%E3%81%8A%E3%81%91%E3%82%8B%E4%BB%A3%E7%90%86%E5%BA%97%E3%81%AE%E5%BD%B9%E5%89%B2 pricing=%E6%96%99%E9%87%91 h_01HFXXKCMWPN6AN98A5RD5YXW7=%E6%96%99%E9%87%91 getting-started=%E5%88%A9%E7%94%A8%E9%96%8B%E5%A7%8B%E3%81%AE%E6%89%8B%E9%A0%86 h_01HFXXKCMWRXVBYTW9RYEX7X8F=%E5%88%A9%E7%94%A8%E9%96%8B%E5%A7%8B%E3%81%AE%E6%89%8B%E9%A0%86 adding-team-members=%E3%83%81%E3%83%BC%E3%83%A0%E3%83%A1%E3%83%B3%E3%83%90%E3%83%BC%E3%81%AE%E8%BF%BD%E5%8A%A0 h_01HFXXKCMWB6ZG3PSHDSETC4XC=%E3%83%81%E3%83%BC%E3%83%A0%E3%83%A1%E3%83%B3%E3%83%90%E3%83%BC%E3%81%AE%E8%BF%BD%E5%8A%A0 adding-apps-to-your-account=%E3%82%A2%E3%82%AB%E3%82%A6%E3%83%B3%E3%83%88%E3%81%B8%E3%81%AE%E3%82%A2%E3%83%97%E3%83%AA%E3%81%AE%E8%BF%BD%E5%8A%A0 h_01HFXXKCMWBZVTHAEKED1Q27M3=%E3%82%A2%E3%82%AB%E3%82%A6%E3%83%B3%E3%83%88%E3%81%B8%E3%81%AE%E3%82%A2%E3%83%97%E3%83%AA%E3%81%AE%E8%BF%BD%E5%8A%A0 what-does-it-mean-to-get-permission-from-a-marketer=%E5%BA%83%E5%91%8A%E4%B8%BB%E3%81%8B%E3%82%89%E3%81%AE%E6%A8%A9%E9%99%90%E4%BB%98%E4%B8%8E%E3%81%A7%E5%8F%AF%E8%83%BD%E3%81%AB%E3%81%AA%E3%82%8B%E3%81%93%E3%81%A8 h_01HFXXKCMWYNNZWTKP9KEQ4VCD=%E5%BA%83%E5%91%8A%E4%B8%BB%E3%81%8B%E3%82%89%E3%81%AE%E6%A8%A9%E9%99%90%E4%BB%98%E4%B8%8E%E3%81%A7%E5%8F%AF%E8%83%BD%E3%81%AB%E3%81%AA%E3%82%8B%E3%81%93%E3%81%A8 h_01JV9KR17EEHA6F2F8J13AEZEV=%E6%B3%A8%E6%84%8F app-list=%E3%82%A2%E3%83%97%E3%83%AA%E4%B8%80%E8%A6%A7 h_01HFXXKCMWKW78TMC76F40PY2C=%E3%82%A2%E3%83%97%E3%83%AA%E4%B8%80%E8%A6%A7 searching-for-apps=%E3%82%A2%E3%83%97%E3%83%AA%E3%81%AE%E6%A4%9C%E7%B4%A2 h_01HFXXKCMW8S93N577393QZTYX=%E3%82%A2%E3%83%97%E3%83%AA%E3%81%AE%E6%A4%9C%E7%B4%A2 agency-dashboard=%E4%BB%A3%E7%90%86%E5%BA%97%E3%81%AE%E3%83%80%E3%83%83%E3%82%B7%E3%83%A5%E3%83%9C%E3%83%BC%E3%83%89 h_01HFXXKCMWPZVADY15DKATJ7Z4=%E4%BB%A3%E7%90%86%E5%BA%97%E3%81%AE%E3%83%80%E3%83%83%E3%82%B7%E3%83%A5%E3%83%9C%E3%83%BC%E3%83%89 running-campaigns=%E3%82%AD%E3%83%A3%E3%83%B3%E3%83%9A%E3%83%BC%E3%83%B3%E3%81%AE%E9%81%8B%E7%94%A8 h_01HFXXKCMWFB9RXY7AVBX5CGB9=%E3%82%AD%E3%83%A3%E3%83%B3%E3%83%9A%E3%83%BC%E3%83%B3%E3%81%AE%E9%81%8B%E7%94%A8 selfreporting-networks-srns=%E3%82%BB%E3%83%AB%E3%83%95%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%86%E3%82%A3%E3%83%B3%E3%82%B0%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AFsrn h_01HFXXKCMW1Z7FWHDJ3Y6G0NYD=%E3%82%BB%E3%83%AB%E3%83%95%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%86%E3%82%A3%E3%83%B3%E3%82%B0%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AFsrn nonsrns=%E9%9D%9Esrn h_01HFXXKCMWPAMZ373D5AVD5EJF=%E9%9D%9Esrn sandbox-attribution-agency-campaigns=sandbox%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%82%92%E5%88%A9%E7%94%A8%E3%81%99%E3%82%8B%E4%BB%A3%E7%90%86%E5%BA%97%E3%82%AD%E3%83%A3%E3%83%B3%E3%83%9A%E3%83%BC%E3%83%B3 h_01J6PCDYM2W1X6EMMEE7SFB3VE=sandbox%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%82%92%E5%88%A9%E7%94%A8%E3%81%99%E3%82%8B%E4%BB%A3%E7%90%86%E5%BA%97%E3%82%AD%E3%83%A3%E3%83%B3%E3%83%9A%E3%83%BC%E3%83%B3 campaign-naming=%E3%82%AD%E3%83%A3%E3%83%B3%E3%83%9A%E3%83%BC%E3%83%B3%E5%90%8D%E3%81%AE%E8%A8%AD%E5%AE%9A h_01HFXXKCMWMW1AHXMS19CYD4VC=%E3%82%AD%E3%83%A3%E3%83%B3%E3%83%9A%E3%83%BC%E3%83%B3%E5%90%8D%E3%81%AE%E8%A8%AD%E5%AE%9A h_01HFXXKCMWEQ41A7TZ2K6DE424=%E6%B3%A8%E6%84%8F-1 skadnetwork-agency-campaigns=skadnetwork%E3%82%92%E5%88%A9%E7%94%A8%E3%81%99%E3%82%8B%E4%BB%A3%E7%90%86%E5%BA%97%E3%82%AD%E3%83%A3%E3%83%B3%E3%83%9A%E3%83%BC%E3%83%B3 h_01HFXXKCMWZ19E0QR1VE977BTS=skadnetwork%E3%82%92%E5%88%A9%E7%94%A8%E3%81%99%E3%82%8B%E4%BB%A3%E7%90%86%E5%BA%97%E3%82%AD%E3%83%A3%E3%83%B3%E3%83%9A%E3%83%BC%E3%83%B3 01J6PCG6JGY2R8T5DDCR8APM66=%E3%82%AD%E3%83%A3%E3%83%B3%E3%83%9A%E3%83%BC%E3%83%B3%E5%90%8D%E3%81%AE%E8%A8%AD%E5%AE%9A-1 01J6PCG6JHK9TGX93SD4DRP393=%E6%B3%A8%E6%84%8F-2 access-to-skan-conversion-studio=skan-conversion-studio%E3%81%B8%E3%81%AE%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9 h_01HFXXKCMWX53HMRG2ZTD9FYQE=skan-conversion-studio%E3%81%B8%E3%81%AE%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9 skadnetwork-dashboard=skadnetwork%E3%83%80%E3%83%83%E3%82%B7%E3%83%A5%E3%83%9C%E3%83%BC%E3%83%89 h_01HFXXKCMW1HHMSS3XAXJKME29=skadnetwork%E3%83%80%E3%83%83%E3%82%B7%E3%83%A5%E3%83%9C%E3%83%BC%E3%83%89 single-source-of-truth-ssot-for-agencies=%E4%BB%A3%E7%90%86%E5%BA%97%E5%90%91%E3%81%91ssotsingle-source-of-truth h_01HFXXKCMX1E8GZKHJG7EEJ5Y1=%E4%BB%A3%E7%90%86%E5%BA%97%E5%90%91%E3%81%91ssotsingle-source-of-truth what-else-you-can-do=%E3%81%9D%E3%81%AE%E4%BB%96%E3%81%AE%E6%B4%BB%E7%94%A8%E6%96%B9%E6%B3%95 h_01HFXXKCMXQ2JT63GBMC74PWBA=%E3%81%9D%E3%81%AE%E4%BB%96%E3%81%AE%E6%B4%BB%E7%94%A8%E6%96%B9%E6%B3%95" />
