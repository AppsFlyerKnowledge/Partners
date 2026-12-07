---
title: アドネットワーク向けInCost API
metadata:
  keywords:
    - Advertisers
    - Ad Networks
    - Partners
    - Marketers
    - ROI360
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-maytav-avnat
    - Marketers
    - ROI360
    - Ad Networks
  created_at: '2020-04-26T19:13:47Z'
  edited_at: '2026-11-12T12:03:49Z'
  id: 360007714957
  locale: ja
  section: Cost sharing for ad networks
  section_id: 6551141756177
  url: https://support.appsflyer.com/hc/ja/articles/360007714957
---
> **概要：** AppsFlyer ROI360の機能であるInCost APIを使うと、アドネットワークからAppsFlyerに広告費データをプログラムで送信できます。広告主は集計されたコストデータを確認し、アドネットワークの実際の貢献度を把握できます。

<div id="about-incost-api" />

## InCost APIについて

InCost APIは、アドネットワークからAppsFlyerにコストデータを送信するための最適なソリューションです。アドネットワークパートナーは、APIを使って詳細な広告費データをAppsFlyerに送信します。 AppsFlyerはデータを取り込んで処理し、管理画面やレポートを通じて広告主とパートナーに提供します。

<div id="benefits" />

#### メリット

* コストをスムーズに共有することで、広告主が自社のアドネットワークの実際の貢献度を把握しやすくなります。コストデータがなければ、広告主は計測に欠かせない情報を得られず、ROASを正確に評価できません。その結果、広告主がほかのメディアソースに投資してしまい、アドネットワークの収益に悪影響が及ぶ可能性があります。
* 正確で網羅的なコストのリアルタイム計測を保証するソリューションにより、自社のROIを示せます。
* InCost APIは短時間で簡単に導入でき、効果もほぼすぐに現れます。データの送信方法とタイミングを自由に管理でき、最大90日前までさかのぼってコストデータを送信することもできます。
* クリック時のコスト送信で対応しているのはCPIのみですが、InCost APIは、キャンペーンのすべての課金方式に対応しています。
* AppsFlyerのPartner Marketplaceでは、コスト共有に対応していることを示す「Cost」バッジが表示され、広告主の目に留まりやすくなります。

<div id="implementing-incost-api" />

## InCost APIの実装

**前提条件**：InCost APIを利用するには、アドネットワークが以下の条件を満たす必要があります。

* キャンペーンの90%で、アトリビューションにキャンペーンIDが含まれていること。
* データの鮮度を高めるため、1日に少なくとも6回データを送信できること。具体的な送信時刻は、アドネットワーク側で決められます。
* ［アドネットワークが過去のデータを更新する場合］データの網羅性を高めるため、毎回、直近7日分のデータを送信できること。

**InCost APIを実装し、AppsFlyerへのコストデータの送信を開始する手順**：

* 以下の表に沿って進めてください。

| 手順 | 対応内容 |
| --- | --- |
| 1 | InCostの利用を申請します。<ol><li>AppsFlyerの上部メニューで、**［ヘルプ］** > <strong>［サポートに問い合わせる］</strong>を選択します。<br />Partner Assistantウィジェットが開きます。</li><li><strong>［コスト計測の有効化］</strong>を選択し、必要な情報を送信します。<br />送信すると問い合わせチケットが作成され、AppsFlyerのパートナーソリューションエンジニアから連絡が届きます。</li></ol> |
| 2 | トラフィックの90%超で、アトリビューションリンクにキャンペーン階層の情報（キャンペーンID、および任意で広告セットIDと広告ID）が含まれていることを確認します。 |
| 3 | AppsFlyer管理画面から、AppsFlyerの<Anchor target="_blank" href="/marketers/ja/docs/managing-appsflyer-tokens">APIトークン</Anchor>を取得します。 |
| 4 | APIの認証ヘッダーで使用するAPIトークンを開発者に渡し、<Anchor target="_blank" href="https://dev.appsflyer.com/hc/reference/incost-overview">開発者向けの手順</Anchor>に従って以下の3つのAPIメソッドを実装するよう依頼します。<ol><li><Anchor target="_blank" href="https://dev.appsflyer.com/hc/reference/app-list-ad-nets-api-get">アプリ一覧の取得（Get app list）</Anchor>。</li><li><Anchor target="_blank" href="https://dev.appsflyer.com/hc/reference/incost-uploader-post">InCostへのアップロード（InCost upload）</Anchor>：JSONに含める[フィールド](#fields-for-incost-upload-json)を開発者に伝えてください。<ul><li>必須フィールドには、必ず値を設定します。空欄のフィールドは送信しないでください。</li><li>指定できるメディアソースは、自社のアドネットワークアカウントに関連付けられている、または登録されているものに限られます。対象のメディアソースの一覧は、AppsFlyerの担当者（PDM）に確認してください。</li><li>コストデータの日付をアプリ側の日付と合わせるため、アプリの<Anchor target="_blank" href="/marketers/ja/docs/about-data-freshness-and-timezone-support#アプリごとのタイムゾーン設定">タイムゾーン</Anchor>を考慮してください。タイムゾーンは、Get app permission list APIで確認できます。</li><li>キャンペーンのコストレポートで使用していない階層のフィールドは、送信しないでください。たとえば、広告セットID、アセット名、広告ID、広告名などです。</li></ul></li><li><Anchor target="_blank" href="https://dev.appsflyer.com/hc/reference/incost-jobstatus-get">ジョブのステータスの取得（Get job status）</Anchor>。</li></ol> |
| 5 | 連携をテストします。<ol><li>手順1で作成したチケットのスレッドで、APIの実装が完了したことをAppsFlyerに伝え、以下のアプリの権限を取得します。これらのアプリを使うと、実際のデータを使わずにAPIをテストできます。<ul><li>com.cost.app</li><li>id888123456</li></ul></li><li>AppsFlyerのサイドメニューで、**［連携］** > **Partner Marketplace**を開き、対象のパートナーを選択します。</li><li><strong>［連携の設定］</strong>をクリックします。</li><li>テストアプリを1つ選択します。</li><li>連携済みパートナーの<strong>［コスト］</strong>タブを開きます。</li><li><strong>［コストデータを取得］</strong>をオンにします。</li><li><strong>［コスト設定を保存］</strong>をクリックします。</li><li><strong>［接続をテスト］</strong>をクリックします。<br />APIが有効になります。</li></ol> |
| 6 | 手順1で作成したチケットのスレッドで、連携が正常に動作していることをAppsFlyerと確認します。 |
| 7 | 広告主がAppsFlyerの連携済みパートナーページの［コスト］タブで、<Anchor target="_blank" href="/marketers/ja/docs/set-up-an-integrated-partner#cost-tab">［コストデータを取得］</Anchor>を有効にしていることを確認します。有効にすると、広告主がコストデータを受信できるようになります。 |

<div id="note" />

> 📘 **注意**
>
> 推奨：特定の日付のデータを再送するのは、その日のコストが変更された場合のみにしてください。毎回、直近7日分のデータを送信することもできますが、変更のないレコードを再送する必要はありません。

<div id="fields-for-incost-upload-json" />

### InCostへのアップロードで使用するJSONのフィールド

<table><thead><tr><th>フィールド</th><th>必須</th><th>説明</th></tr></thead><tbody><tr><td>date</td><td><span>はい</span></td><td><ul><li><span>広告費の発生日。</span></li><li> <span>形式：</span><code><span>YYYY-MM-DD</span></code> </li><li> <span>例：</span><code><span>2019-12-30</span></code> </li></ul></td></tr><tr><td>app_id</td><td>はい</td><td><ul><li>AppsFlyerプラットフォームに表示されるアプリID。</li><li><span>形式：最大250文字の文字列</span></li><li> <span>例：Android：</span><code><span>com.app.name</span></code><span>、</span>iOS：<code>id123456789</code> </li></ul></td></tr><tr><td><span>media_source</span></td><td><span>はい</span></td><td><ul><li><span>AppsFlyerのアドネットワークパートナーアカウントに関連付けられた、広告を表示するネットワークの名前（ID）。</span></li><li><span>形式：文字列（50文字）</span></li><li> <span>例：</span><code><span>network_int</span></code> </li></ul></td></tr><tr><td><span>af_prt</span></td><td><span>いいえ\*</span></td><td><ul><li>代理店のアトリビューションおよびコストデータで必須です。 </li><li>アトリビューションリンクに表示され、AppsFlyerの代理店アカウントに関連付けられた代理店名。 </li><li>形式：文字列（50文字） </li><li>例：<code>agencya</code> </li><li>同じ日付のコストデータを再送する際、最初のAPI呼び出しには含まれていなかった<code>af_prt</code>を後の呼び出しで追加すると、コストデータが重複します。</li></ul></td></tr><tr><td><span>campaign_id</span></td><td><span>はい</span></td><td><ul><li> <span>アトリビューションリンクで送信した</span><code><span>af_c_id</span></code><span>パラメータと同じ値である必要があります</span>。 </li><li><span>空文字列は使用できません。</span></li><li><span>形式：文字列（24文字）</span></li><li> <span>例：</span><code><span>123abc</span></code><span></span> </li></ul></td></tr><tr><td><span>campaign_name</span></td><td><span>はい</span></td><td><ul><li><span>形式：文字列（100文字）</span></li><li> <span>例：</span><code><span>my_campaign123</span></code> </li></ul></td></tr><tr><td><span>adset_id</span></td><td>いいえ\*</td><td><ul><li> <span>必須となる条件：</span><code><span>adset_name</span></code>を送信する場合。 </li><li> <span>アトリビューションリンクで送信した</span><code><span>af_adset_id</span></code><span>パラメータと同じ値である必要があります</span>。 </li><li> <span>コストレポートで対応していない</span><code><span>adset_id</span></code><span>は、送信しないでください</span>。 </li><li><span>形式：文字列（24文字）</span></li><li> <span>例：</span><code><span>123A</span></code> </li></ul></td></tr><tr><td><span>adset_name</span></td><td><span>いいえ</span></td><td><ul><li> <span>このフィールドを送信する場合は、</span><code><span>adset_id</span></code>も送信する必要があります。 </li><li><span>形式：文字列（100文字）</span></li><li> <span>例：</span><code><span>my_adset_name</span></code> </li></ul></td></tr><tr><td><span>ad_id</span></td><td>いいえ\*</td><td><ul><li> <code><span>ad_name</span></code>を送信する場合に必須です。</li><li> <span>アトリビューションリンクで送信した</span><code><span>af_ad_id</span></code><span>パラメータと同じ値である必要があります</span>。 </li><li> <span>コストレポートで対応していない</span><code><span>adset_id</span></code><span>は、送信しないでください</span>。 </li><li><span>形式：文字列（24文字）</span></li><li>例：<code>123AB</code> </li></ul></td></tr><tr><td><span>site_id</span></td><td>いいえ</td><td><ul><li>広告を表示するパブリッシャーを識別する一意のID。</li><li>形式：文字列（24文字）。</li></ul></td></tr><tr><td><span>ad_name</span></td><td><span>いいえ</span></td><td><ul><li> <span>このフィールドを送信する場合は、</span><code><span>ad_id</span></code>も送信する必要があります。 </li><li><span>形式：文字列（100文字）</span></li><li>例：<code>Ad-name</code> </li></ul></td></tr><tr><td><span>geo</span></td><td><span>いいえ</span></td><td><ul><li><span>コストに関連付けて記録した国。</span></li><li><span>可能であれば、広告が表示された国を指定してください。</span></li><li><span>形式：ISO 3166の2文字の国コード</span></li><li> <span>例：</span><code><span>US, CN, ZA</span></code> </li></ul></td></tr><tr><td>currency</td><td><span>はい</span></td><td><ul><li><span>広告費の通貨。</span></li><li><span>形式：ISO 4217の3文字の通貨コード</span></li><li> <span>例：</span> <code><span>USD, EUR, ZAR</span></code> </li></ul></td></tr><tr><td>spend</td><td>はい</td><td><ul><li>指定した通貨で表した広告費の金額。 </li><li>小数点以下は5桁まで指定できます。</li><li>0も指定できます。</li><li>負の値は指定できません。</li><li>桁区切りのカンマ（<code>,</code>）は含めないでください。</li><li>値を引用符で囲まないでください。 </li><li>形式：数値（小数可）</li><li>値の例：<code>1</code>、<code>1.2</code>、<code>1234.20</code> </li></ul></td></tr><tr><td>channel</td><td>いいえ</td><td><ul><li>アトリビューションリンクで送信した<code><span>af_channel</span></code>パラメータと同じ値である必要があります。</li><li>形式：文字列（20文字）</li><li>例：<code>my_channel</code> </li></ul></td></tr><tr><td>keywords</td><td>いいえ</td><td><ul><li>形式：文字列（100文字）</li><li>例：<code>abc app</code> </li></ul></td></tr><tr><td>reported_clicks</td><td>いいえ</td><td><ul><li>このレコードについて、アドネットワークが報告したクリック数。</li><li>形式：0以上の整数。</li><li>例：<code>150</code> </li><li>任意。空欄または省略された場合は、0として報告されます。</li><li>小数や負の値は受け付けられません（エラー422：<code>Reported clicks can be positive integer</code>）。</li></ul></td></tr><tr><td>reported_impressions</td><td>いいえ</td><td><ul><li>このレコードについて、アドネットワークが報告したインプレッション数。</li><li>形式：0以上の整数。</li><li>例：<code>1000</code> </li><li>任意。空欄または省略された場合は、0として報告されます。</li><li>小数や負の値は受け付けられません（エラー422：<code>Reported impression can be positive integer</code>）。</li></ul></td></tr><tr><td colspan="3">\* 条件によっては必須になるため、「説明」列を確認してください。</td></tr></tbody></table>