---
title: 連携済みパートナー向けProtect360
metadata:
  keywords:
    - Protect360
    - Ad Networks
    - Partners
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-roy-yanai
    - Protect360
    - Ad Networks
  created_at: '2017-09-19T08:27:29Z'
  edited_at: '2026-11-12T12:02:03Z'
  id: 115004745523
  locale: ja
  section: Rejected traffic
  section_id: 6551666000273
  url: https://support.appsflyer.com/hc/ja/articles/115004745523
---
> **概要：** 連携済みパートナー（アドネットワークや代理店）は、自社が送客したトラフィックのうち、ProtectLITE、Protect360、および顧客が手動で設定した検証ルールによって検出・ブロックされた不正を確認できます。

<div id="overview" />

## 概要

AppsFlyerは、以下の機能で不正を検出・ブロックします。 

* <Anchor target="_blank" href="/marketers/ja/docs/basic-fraud-detection-and-insights-with-protectlite-dashboard-and-reporting">ProtectLITE</Anchor>：すべての顧客に提供される基本的な不正対策機能です。
* <Anchor target="_blank" href="/marketers/ja/docs/protect360-anti-fraud-guide">Protect360</Anchor>：プレミアムプランを契約している広告主向けの、高度な不正対策機能です。

広告主は、以下の権限を付与する必要があります。

* アドネットワークに付与する<Anchor target="_blank" href="/marketers/ja/docs/set-up-an-integrated-partner#permissions-tab">権限</Anchor>：**［Protect360ダッシュボードとローデータへのアクセス］**（ProtectLITEのレポートも含む）、および<strong>［アプリ内イベントの集計データへのアクセス］</strong>（アプリ内イベントの不正を確認する場合）。
* 代理店に付与する<Anchor target="_blank" href="/marketers/ja/docs/set-up-an-integrated-partner#permissions-tab">権限</Anchor>：**［Protect360ダッシュボードとローデータへのアクセス］。**

必要な権限が付与された連携済みパートナーは、以下の操作を行えます。

* 自社が送客したトラフィックに関するデータを確認する。
* 関連する<Anchor target="_blank" href="/marketers/ja/docs/protect360-anti-fraud-guide#raw-data">ローデータレポート</Anchor>をダウンロードする。

アドネットワークは、インプレッションの受け付け制限（キャッピング）やクリック署名の検証失敗に関する<Anchor target="_blank" href="/partners/ja/docs/protect360-reports-for-ad-networks">ローデータレポート</Anchor>も利用できます。これらのレポートには、広告主からの権限付与は不要です。

<div id="note" />

> 📘 **注意**
>
> 広告主が代理店を介してアドネットワークを利用している場合、アドネットワークと代理店の両方がデータにアクセスするには、広告主がAppsFlyerで両者との連携を設定し、それぞれにデータアクセス権限を付与する必要があります。
>
> 代理店との連携設定と権限付与だけでは、アドネットワークはデータにアクセスできません。

<div id="dashboard-view" />

### ダッシュボードでの確認

**事前準備**：広告主から、ProtectLITEとProtect360へのアクセス権限を付与してもらう必要があります。 

連携済みパートナーは、ダッシュボードやグラフを確認できます。以下の画面例を参照してください。

各ダッシュボードで確認できるデータの詳細は、<Anchor target="_blank" href="/marketers/ja/docs/basic-fraud-detection-and-insights-with-protectlite-dashboard-and-reporting#ダッシュボード">ProtectLITE</Anchor>と<Anchor target="_blank" href="/marketers/ja/docs/protect360-anti-fraud-guide#dashboard">Protect360</Anchor>の記事を参照してください。   

制限事項：

* アドネットワークは、異常検知ダッシュボードにアクセスできません。

<Image align="center" alt="p360_dashboard_1.jpg" src="https://files.readme.io/234771b87c3343700d42b2cbbc283db5d65db7ea96af6bead7d55eb03d9bde01-44928678658833.jpg" />

* アドネットワークと代理店は、Fraud Protection Studioにはアクセスできず、タグ付けされたデータをローデータとして取得することもできません。ただし、Protect360ダッシュボードの「タグ付けされたアトリビューション」と「タグ付けされたアプリ内イベント」で、集計データを確認できます。また、タグの種類（新しいリリースなど）ごとに不正を確認することもできます。 Fraud Protection Studio（FPS）の詳細は、<Anchor target="_blank" href="/marketers/ja/docs/beta-fraud-protection-studio">こちらの記事</Anchor>を参照してください。

  <Image align="center" alt="" src="https://files.readme.io/7e8bee04ecaf53148f65ae0aa9b2e3559a550bdbc5a5ebf9047a7e82dc093966-44928678660881.png" width="624px" />

  <Image align="center" alt="" src="https://files.readme.io/fa35e6046d6c06579e602ccc1cb919e5312ec22055b3e29d3ead6b2a7ab5ea82-44928694758161.png" width="624px" />

<div id="raw-data-reports" />

### ローデータレポート

**事前準備**：広告主から、ProtectLITEとProtect360へのアクセス権限を付与してもらう必要があります。 

Protect360のローデータレポートでは、ProtectLITE、Protect360、検証ルールによって検出・ブロックされた不正を確認できます。

レポートは、以下の方法で取得できます。

* データのエクスポート：AppsFlyerのサイドメニューから、**［レポート］** > <strong>［ローデータのエクスポート］</strong>を選択します。
* API：後述の[アドネットワーク向けレポートAPI](/docs/protect360-for-integrated-partners#アドネットワーク向けprotect360レポートapi)のセクションを参照してください。

<Anchor target="_blank" href="/marketers/ja/docs/protect360-raw-data-reports">Protect360のローデータレポート</Anchor>の詳細を参照してください。

<div id="protect360-ad-network-reporting-api" />

## アドネットワーク向けProtect360レポートAPI

* このセクションに記載するローデータレポートは、アドネットワークがAPI経由で取得できます。
* 同じ内容のレポートは、管理画面の［データのエクスポート］ページからも取得できます。
* 広告主がProtect360を契約していない場合、利用できるのはインストールレポートのみです。

**事前準備**

* 広告主のデータにAPIでアクセスするには、広告主がアドネットワークに、Protect360ダッシュボードとデータへのAPIアクセス<Anchor target="_blank" href="/marketers/ja/docs/set-up-an-integrated-partner#permissions-tab">権限</Anchor>を付与する必要があります。ダッシュボードへのアクセス権限があるアドネットワークは、APIも利用できます。その場合、広告主による追加の操作は不要です。
* Protect360のアクセス権限が付与されているアプリの一覧は、<Anchor target="_blank" href="/partners/ja/docs/app-list-api-for-ad-networks">アプリ一覧取得API</Anchor>で取得できます。
* 管理者は、AppsFlyerの管理画面で<Anchor target="_blank" href="/marketers/ja/docs/managing-appsflyer-tokens">V2.0認証トークン</Anchor>を取得する必要があります。

<div id="protect360-api-reports" />

#### Protect360 APIで取得できるレポート

| レポート | 更新頻度と時刻 | 説明 |
| --- | --- | --- |
| ポストアトリビューションのアプリ内イベント不正 | 毎日10:00（UTC） | <ul><li>不正と判定されたインストールに紐づくアプリ内イベント。</li><li>インストールの判定にかかわらず、不正と判定されたその他のアプリ内イベント。</li></ul>後述のパラメータ表に従って、任意でアプリ内イベントの種類を指定し、レポートを絞り込めます。<br /><br />レポートトピック：`fraud-post-inapps` |
| ポストアトリビューションのインストール | 毎日10:00（UTC） | <ul><li>アトリビューション後に不正と判定されたインストール。</li><li>後述のセクションに従って、任意で不正の検出日を指定し、レポートを絞り込めます。</li></ul>レポートトピック：detection |
| インストール | リアルタイム | ブロックされたインストールと、そのブロック理由。<br /><br />レポートトピック：blocked\_installs\_report |
| アプリ内イベント | リアルタイム | ブロックされたユーザーが実行したアプリ内イベント。<br /><br />レポートトピック：`blocked_in-app_events_report` |
| クリック | リアルタイム | ブロックされたユーザーによるクリック。<br /><br />レポートトピック：`blocked_clicks_report` |

<div id="procedure-for-ad-networks-to-get-protect360-reports-by-download" />

#### **アドネットワークがProtect360レポートをダウンロードする手順**

**APIを使用してレポートを取得するには、以下の手順を実行します。**

1. 前述の一覧で、取得するレポートを確認します。
2. 次のセクションにある該当レポートのcurl例を使用して、スクリプトを作成します。
3. 以下のプレースホルダーは、必ず実際の値に置き換えてください。
   1. アプリID
   2. 開始日
   3. 終了日
   4. Bearerトークン（AppsFlyerの<Anchor target="_blank" href="/marketers/ja/docs/managing-appsflyer-tokens">V2.0認証トークン</Anchor>）
4. 一部のリクエストでは、本記事で説明する[任意のパラメータ](/docs/protect360-for-integrated-partners#api-parameters)も使用できます。

<div id="curl-examples" />

### curlの例

<div id="installs-blocked_installs_report" />

<Accordion title="インストール（blocked_installs_report）">

app\_id、from、to、tokenのプレースホルダーを、実際の値に置き換えてください。

```bash
curl --location --request GET 'https://hq1.appsflyer.com/api/adnets-data/v1/export/blocked_installs_report/app/{app_id}?from={2020-07-10}&to={2020-07-20}&additional_fields=keyword_id,store_reinstall,deeplink_url,oaid,blocked_reason,blocked_reason_value,blocked_reason_rule,blocked_sub_reason,match_type,device_category,gp_referrer,gp_click_time,gp_install_begin,amazon_aid,keyword_match_type' \
-H 'Authorization: Bearer {V2.0 api token placeholder. Note: The token has more than 700 characters.}' \
```

</Accordion>

<div id="postattribution-installs-detection" />

<Accordion title="ポストアトリビューションのインストール（detection）">

アプリID、from、to、tokenのプレースホルダーを、実際の値に置き換えてください。

```bash
curl --location --request GET 'https://hq1.appsflyer.com/api/adnets-data/v1/export/detection/app/{app-id}?from={2020-06-10}&to={2020-07-20}&additonal-fields=fraud_reason,fraud_sub_reason,match_type,device_category,gp_referrer,gp_click_time,gp_install_begin,detection_date' \
-H 'Authorization: Bearer {V2.0 api token placeholder. Note: The token has more than 700 characters.}' \
```

</Accordion>

<div id="inapp-event-blocked_in_app_events_report" />

<Accordion title="アプリ内イベント（blocked_in_app_events_report）">

アプリID、from、to、tokenのプレースホルダーを、実際の値に置き換えてください。

```bash
curl --location --request GET 'https://hq1.appsflyer.com/api/adnets-data/v1/export/blocked_in_app_events_report/app/?from=YYYY-MM-DD&to=YYYY-MM-DD&additional_fields=keyword_id,store_reinstall,deeplink_url,oaid,blocked_reason,blocked_reason_value,blocked_reason_rule,blocked_sub_reason,match_type,device_category,gp_referrer,gp_click_time,gp_install_begin,amazon_aid,keyword_match_type' \
-H 'Authorization: Bearer {V2.0 api token placeholder. Note: The token has more than 700 characters.}' \
```

</Accordion>

<div id="postattribution-inapp-events-fraud-fraud_post_inapps" />

<Accordion title="ポストアトリビューションのアプリ内イベント不正（fraud_post_inapps）">

アプリID、from、to、tokenのプレースホルダーを、実際の値に置き換えてください。

```bash
curl --location --request GET 'https://hq1.appsflyer.com/api/adnets-data/v1/export/fraud-post-inapps/app/{app-id}?from={2020-06-10}&to={2020-07-20}&additional_fields=match_type,device_category,gp_referrer,gp_click_time,gp_install_begin,fraud_reason,fraud_sub_reason,detection_date' \
-H 'Authorization: Bearer {V2.0 api token placeholder. Note: The token has more than 700 characters.}' \
```

</Accordion>

<div id="clicks-blockedclicks_report" />

<Accordion title="クリック（blocked-clicks_report）">

アプリID、from、to、tokenのプレースホルダーを、実際の値に置き換えてください。

```bash
curl --location --request GET 'https://hq1.appsflyer.com/api/adnets-data/v1/export/blocked_clicks_report/app/{app-id}?from={2020-06-10}&to={2020-07-20}&additional_fields=keyword_id,store_reinstall,deeplink_url,oaid,blocked_reason,blocked_reason_value,blocked_reason_rule,blocked_sub_reason,gp_referrer,gp_click_time,gp_install_begin,amazon_aid,keyword_match_type' \
-H 'Authorization: Bearer {V2.0 api token placeholder. Note: The token has more than 700 characters.}' \
```

</Accordion>

<div id="protect360-ad-network-api-reference-guide" />

### アドネットワーク向けProtect360 APIリファレンス

<div id="api-basics" />

<Accordion title="APIの基本仕様">

アドネットワーク向けProtect360 APIの基本仕様は、以下のとおりです。

| パス | `https://hq1.appsflyer.com/api/adnets-data/v1/export/report_topic/app/app_id` |
| --- | --- |
| メソッド | GET |
| パスパラメータ（必須） | <ul><li>`app_id`：<ul><li>AppsFlyerの管理画面に表示されるアプリの識別子。管理画面に表示されるとおりに、正確に入力してください。</li><li>iOSアプリのIDには、必ず**id**を先頭に付けてください。</li></ul></li><li>`report_topic`：</li></ul> |
| 受け付けるコンテンツタイプ | `application/json` |
| 認証 | <ul><li>リクエストヘッダーにBearerトークンを指定します。</li><li>![AppsFlyerAdmin_us-en.png](https://files.readme.io/d67fdedd94c56e8da776e590b12883503f47d36f0d58b996c4c64cc5d0e9c675-16281491712785.png)管理者に依頼し、<Anchor target="_blank" href="/marketers/ja/docs/managing-appsflyer-tokens">トークン</Anchor>ページからV2.0トークンを取得してください。このトークンの長さは、約700文字です。</li></ul> |
| リクエスト数の上限 | <Anchor target="_blank" href="/marketers/ja/docs/report-generation-quotas-rate-limitations">リクエスト数の上限</Anchor> |
| 取得できる日付範囲の制限 | <ul><li>取得できる最も古い日付：90日前</li><li>過去90日間のうち31日分</li></ul> |
| 行数の上限 | 20万行 |
| レポートの仕様 | <ul><li>タイムゾーン：UTC</li><li>通貨：米ドル（USD）</li></ul> |

</Accordion>

<div id="api-parameters" />

<Accordion title="APIパラメータ">

Protect360 APIのパラメータは、以下のとおりです。

| パラメータ | 説明 | 形式 | 必須 |
| --- | --- | --- | --- |
| app\_id | AppsFlyerに表示されるアプリID | 文字列 | はい |
| from | 対象期間の開始日：<ul><li>インストールの場合は、インストール日です。</li><li>アプリ内イベントの場合は、イベント発生日です。</li></ul> | YYYY-MM-DD | はい |
| to | 対象期間の終了日：<ul><li>インストールの場合は、インストール日です。</li><li>アプリ内イベントの場合は、イベント発生日です。</li></ul> | YYYY-MM-DD | はい |
| event\_name | ［ポストアトリビューションのアプリ内イベント不正レポートで任意に指定可能］<br /><br />アプリ内イベントの種類で絞り込みます。レポートを特定のイベントに絞り込めます。 1つまたは複数のイベントを指定できます。<br /><br />指定例：`&event_name=af_purchase,af_login` | 文字列 | いいえ |
| detect-from | ［ポストアトリビューションのインストールレポートで任意に指定可能］<br /><br />不正の検出日で絞り込む場合の開始日。（デフォルトはfromの値です。） | YYYY-MM-DD | いいえ |
| detect-to | ［ポストアトリビューションのインストールレポートで任意に指定可能］<br /><br />不正の検出日で絞り込む場合の終了日。（デフォルトはtoの値です。） | YYYY-MM-DD | いいえ |

</Accordion>

<div id="protect360-api-http-return-codes" />

<Accordion title="Protect360 APIのHTTPレスポンスコード">

エラーコードと対処方法：

| ステータス | コード | 症状・メッセージ | 対処方法 |
| --- | --- | --- | --- |
| OK | 200 | 空のCSVファイルが返される。 | URI内で`addtional_fields`が複数回使用されています。 |
| OK | 200 | 空のCSVファイルが返される。 | fromとtoの日付が、どちらもyyyy-mm-dd形式になっていることを確認してください。 |
| OK | 200 | AppsFlyerのHTMLログインページが返される。 | Bearerトークンを指定するヘッダーに、トークンが含まれていません。 |
| Bad request | 400 | Bad request | <ul><li>指定した日付範囲が制限を超えています。<ul><li>指定できる最も古い日付は、当日から90日前です。</li><li>対象期間は、インストールの場合は60日間、アプリ内イベントレポートの場合は90日間を超えることはできません。</li></ul></li></ul> |
| Unauthorized | 401 | Unauthorized | トークンは指定されていますが、無効です。自社アカウントの最新のV2.0トークンを使用していることを確認してください。管理者に依頼して、管理画面から最新のトークンを取得してください。 |
| Not found | 404 |  | <ul><li>指定したエンドポイントが正しくありません。</li><li>アプリIDが正しいことを確認してください。</li><li>このアプリへのアクセス権限がありません。</li></ul> |

</Accordion>

<div id="impression-capping" />

## インプレッションの受け付け制限（キャッピング）

アドネットワークのインプレッション不正の割合が極めて高い場合、Protect360は、24時間を1周期として、そのアドネットワークのインプレッションをブロックします。基準値に達した後に発生したインプレッションは、AppsFlyerに記録されず、アトリビューションの対象にもなりません。ただし、ブロックされたインプレッションは、Protect360のダッシュボードとレポートには表示されます。

AppsFlyerの不正対策アルゴリズムは、この不正を検出する際、インプレッション数、コンバージョン率（CVR）、検出された不正の割合、通常のアクティビティの変動、業種別・地域別の基準値、独自のパラメータなど、さまざまな要素を考慮します。アルゴリズムは、変化する傾向を反映するため、1時間ごとに動的に更新されます。

**インプレッション洪水の基準値を繰り返し超えた場合、AppsFlyerプラットフォームからパートナー連携が恒久的に削除される可能性があります。**

インプレッションの受け付け制限の基準値には、以下の特徴があります。

* すべてのアドネットワークに等しく適用されます。つまり、どのアドネットワークでも、インプレッション不正の割合が極めて高い場合には制限が適用されます。
* アプリとアドネットワークの組み合わせ単位で適用されます。つまり、そのアドネットワークが対象アプリで実施するすべてのキャンペーンを、不正分析の対象とします。また、ブロックは、そのアプリに対する当該アドネットワークのすべてのキャンペーンのレポートとアトリビューションに影響します。Protect360の契約の有無は問いません。
* 基準値は24時間ごとにリセットされ、ブロックはその周期が終わるまで続きます。周期の開始時刻と終了時刻は、AppsFlyerでは公開していません。
* 変更や停止はできません。 Protect360の不正検出は、精密に調整され、高い精度を維持しています。アルゴリズムを手動で変更したり、無効にしたりすることはできません。
* 異常なアクティビティがあるキャンペーンやパブリッシャーからの配信を停止することで、制限の適用を回避できます。

<div id="faq" />

<Accordion title="よくある質問">

インプレッションの受け付け制限に関するよくある質問：

| **Q：アドネットワークに適用される基準値はいくつですか？**<br /><br />**A**：制限の回避を防ぐため、仕組みの詳細は公開していません。ただし、基準値に達するのは、人の行動では起こり得ないほど大量のインプレッションが発生した場合に限られます。その日のインプレッション数とインストール数を確認すれば、1つまたは複数のパブリッシャーでインプレッション洪水が発生しているかどうかを把握できます。 |
| --- |
| **Q：アドネットワークのブロックを解除するにはどうすればよいですか？**<br /><br />**A**：異常なアクティビティがあるキャンペーンやパブリッシャーからの配信を停止することで、基準値に達するのを防げます。ただし、いったんブロックされた場合は、24時間周期が終了するまで、インプレッションの記録再開を待つ必要があります。 |
| **Q：Protect360を契約していないAppsFlyerの顧客にも、ブロックは適用されますか？**<br /><br />**A**：はい。Protect360の契約の有無にかかわらず、受け付け制限が適用されます。この仕組みによって、すべての顧客をインプレッションの不正利用から保護します。 |
| **Q：これは不正ではありません。低価格の配信元を利用しているため、トラフィックの品質が低い場合があるだけではないでしょうか？**<br /><br />**A**：不審ではない配信元から通常の規模で配信されている限り、成果が低くても受け付け制限の対象にはなりません。このアルゴリズムが検出するのは、人の行動では起こり得ない成果のパターンです。 |
| **Q：この制限はキャンペーンの拡大を妨げます。インプレッションをブロックしないでもらえますか？**<br /><br />**A**：AppsFlyerの不正対策アルゴリズムは、極端かつ明らかなインプレッション洪水から顧客を保護します。人の行動によらないインプレッションを対象としているため、キャンペーンの拡大には影響しません。ブロックの大半は、負担を生じさせるだけのものです。懸念がある場合は、AppsFlyerにお問い合わせください。 |
| **Q：これは不正ではありません。 AppsFlyer側で大量のインプレッションを処理しきれていないのではないでしょうか？**<br /><br />**A**：データ量の処理に問題はありません。 AppsFlyerは、世界最大規模の広告主にもサービスを提供しており、膨大な正規のインプレッションを含め、毎日数十億件のデータをリアルタイムで処理しています。正確で詳細なデータによって大規模な成長を支えるため、顧客の利益を最優先に、明らかなインプレッション洪水をブロックしています。 |
| **Q：新しいキャンペーンの開始などにより、トラフィックやインプレッション数の大幅な増加が見込まれる場合は、どうすればよいですか？ブロックを避ける方法はありますか？**<br /><br />**A：アルゴリズムは、さまざまな傾向を反映するため、1時間ごとに動的に更新されます。急激な増加にも対応でき、突然の大幅な増加を含め、通常のアクティビティの変動では制限が適用されないよう設計されています。ただし、パートナー側でも、インプレッションデータやレポートから不審な配信元を特定し、該当するキャンペーンを停止できます。** |
| **Q：問題のあるトラフィックを確認し、キャンペーンの成果を改善するにはどうすればよいですか？**<br /><br />**A：パートナーは、インプレッションデータやレポートから不審な配信元を特定し、該当するキャンペーンを停止できます。また、広告主からダッシュボードでの不正データの閲覧権限を付与されていれば、Protect360 / ProtectLITEダッシュボードの専用の列で、ブロックされたインプレッションのデータを確認できます。** |

</Accordion>

<div id="click-signing" />

### クリック署名

アドネットワークは、HMAC-SHA256による<Anchor target="_blank" href="/partners/ja/docs/click-signing-for-ad-networks">署名をクリックに追加</Anchor>できます。

AppsFlyerは署名を使ってクリックを検証し、クリック情報が不正行為者によって改ざんされていないことを確認します。

* 検証に成功したクリックは記録され、アドネットワークがアトリビューション先となります。
* 検証に失敗したクリックは拒否され、以下のように扱われます。
  * 広告主向けではなく、アドネットワーク向けのProtect360レポートに集計されます。
  * アドネットワークのコンバージョン率には影響しません。

<div data-zendesk-anchors="overview=%E6%A6%82%E8%A6%81 h_01HGSXTKYQB4Q1QQX4ZQS60AAJ=%E6%A6%82%E8%A6%81 h_01HGSXTKYQN42EEMPSZMWVAMWD=%E6%B3%A8%E6%84%8F dashboard-view=%E3%83%80%E3%83%83%E3%82%B7%E3%83%A5%E3%83%9C%E3%83%BC%E3%83%89%E3%81%A7%E3%81%AE%E7%A2%BA%E8%AA%8D h_01HGSXTKYQPQP72R2VJB68ZDRZ=%E3%83%80%E3%83%83%E3%82%B7%E3%83%A5%E3%83%9C%E3%83%BC%E3%83%89%E3%81%A7%E3%81%AE%E7%A2%BA%E8%AA%8D rawdata-reports=%E3%83%AD%E3%83%BC%E3%83%87%E3%83%BC%E3%82%BF%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88 h_01HGSXTKYQWRZECN905RGSEQ42=%E3%83%AD%E3%83%BC%E3%83%87%E3%83%BC%E3%82%BF%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88 protect360-ad-network-reporting-api=%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E5%90%91%E3%81%91protect360%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88api h_01HGSXTKYQ9388SCQTT2MX59Q9=%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E5%90%91%E3%81%91protect360%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88api protect360-api-reports=protect360-api%E3%81%A7%E5%8F%96%E5%BE%97%E3%81%A7%E3%81%8D%E3%82%8B%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88 h_01HGSXTKYQXZN2DMNZ09HE7355=protect360-api%E3%81%A7%E5%8F%96%E5%BE%97%E3%81%A7%E3%81%8D%E3%82%8B%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88 procedure-for-ad-networks-to-get-protect360-reports-by-download=%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E3%81%8Cprotect360%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88%E3%82%92%E3%83%80%E3%82%A6%E3%83%B3%E3%83%AD%E3%83%BC%E3%83%89%E3%81%99%E3%82%8B%E6%89%8B%E9%A0%86 h_01HGSXTKYQ913MF0G38B23NYBG=%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E3%81%8Cprotect360%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88%E3%82%92%E3%83%80%E3%82%A6%E3%83%B3%E3%83%AD%E3%83%BC%E3%83%89%E3%81%99%E3%82%8B%E6%89%8B%E9%A0%86 curl-examples=curl%E3%81%AE%E4%BE%8B h_01HGSXTKYQX3VN5NRMNQWW4AE4=curl%E3%81%AE%E4%BE%8B h_01HGSXTKYQQBJTM4ZMMQZ0VZNH=installs-blocked_installs_report h_01HGSXTKYQ5KTCD7K63DSVS6E2=postattribution-installs-detection h_01HGSXTKYQ6MA96W8E6R2SXBS5=inapp-event-blocked_in_app_events_report h_01HGSXTKYQMMC0WNWP56Q9J0ZS=postattribution-inapp-events-fraud-fraud_post_inapps h_01HGSXTKYQEG0JXJHS7QBAEBCA=clicks-blockedclicks_report protect360-ad-network-api-reference-guide=%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E5%90%91%E3%81%91protect360-api%E3%83%AA%E3%83%95%E3%82%A1%E3%83%AC%E3%83%B3%E3%82%B9 h_01HGSXTKYQJRE1Y9C5RSCANWT2=%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E5%90%91%E3%81%91protect360-api%E3%83%AA%E3%83%95%E3%82%A1%E3%83%AC%E3%83%B3%E3%82%B9 h_01HGSXTKYQE24FAPYHHMFP0B3X=api-basics h_01HGSXTKYRFSZRPHNPDHNREDH2=api-parameters h_01HGSXTKYRGSQ230NVN06SP6DG=protect360-api-http-return-codes impression-and-click-capping=%E3%82%A4%E3%83%B3%E3%83%97%E3%83%AC%E3%83%83%E3%82%B7%E3%83%A7%E3%83%B3%E3%81%AE%E5%8F%97%E3%81%91%E4%BB%98%E3%81%91%E5%88%B6%E9%99%90%E3%82%AD%E3%83%A3%E3%83%83%E3%83%94%E3%83%B3%E3%82%B0 h_01HGSXTKYRN6TP3KDYX5YZJV7N=%E3%82%A4%E3%83%B3%E3%83%97%E3%83%AC%E3%83%83%E3%82%B7%E3%83%A7%E3%83%B3%E3%81%AE%E5%8F%97%E3%81%91%E4%BB%98%E3%81%91%E5%88%B6%E9%99%90%E3%82%AD%E3%83%A3%E3%83%83%E3%83%94%E3%83%B3%E3%82%B0 h_01HGSXTKYR8BK5A2J6TJECMKZA=faq click-signing=%E3%82%AF%E3%83%AA%E3%83%83%E3%82%AF%E7%BD%B2%E5%90%8D h_01HGSXTKYR915V6E4NWGWR61PG=%E3%82%AF%E3%83%AA%E3%83%83%E3%82%AF%E7%BD%B2%E5%90%8D" />
