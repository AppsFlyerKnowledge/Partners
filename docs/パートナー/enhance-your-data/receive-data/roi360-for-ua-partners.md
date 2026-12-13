---
title: UAパートナー向けROI360ガイド
metadata:
  keywords:
    - Ad Networks
    - Partners
    - Mobile Attribution
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-ravid-naori
    - Mobile Attribution
    - Ad Networks
  created_at: '2023-08-12T17:09:08Z'
  edited_at: '2026-11-12T12:04:31Z'
  id: 17735150011921
  locale: ja
  section: Receive data
  section_id: 6551235995281
  url: https://support.appsflyer.com/hc/ja/articles/17735150011921
---
> **概要：** AppsFlyerは、広告収益、アプリ内購入、自動更新サブスクリプションに関する網羅的で正確なデータを、レポートとポストバックを通じてUAパートナーに提供します。パートナーは、この情報を取り込んでユーザー獲得（UA）キャンペーンの最適化に活用できます。

<div id="introduction" />

## はじめに

AppsFlyerは、パートナーとアプリストア（Apple App StoreおよびGoogle Playストア）の両方から収益情報を受信します。受信したデータには、検証、正規化、アトリビューション、プロパティやディメンションの追加といった一連の処理が行われます。  AppsFlyerは、この情報をUAパートナーに送信できます。これらの処理が完了すると、AppsFlyerは追加情報を付与したアトリビューション済みデータをUAパートナーに送信します。 UAパートナーは、この情報をユーザー獲得キャンペーンの最適化や、広告主に提供するサービスの改善に活用できます。

<div id="what-revenue-types-are-reported-to-the-partners" />

<Accordion title="パートナーに提供される収益データの種類">

アプリから得られる収益には、次の2種類があります。

* **広告収益：** バナー広告やインタースティシャル広告など、アプリ内に広告が表示されるたびに発生する収益です。広告主への課金方式にかかわらず算出できます。
* **アプリ内購入・自動更新サブスクリプション：** アプリ内購入やサブスクリプション関連の取引が行われるたびに発生するストア収益です。

</Accordion>

<div id="how-does-appsflyer-provide-revenue-signals-to-ua-partners" />

<Accordion title="UAパートナーへの収益情報の提供方法">

AppsFlyerは、アプリ内広告、アプリ内購入、サブスクリプションの収益情報を、次の方法でパートナーに提供します。

* **Ad Revenue UA Signalsレポート**：広告収益イベントをデバイス単位で集計したレポートです。前日分のデータを含むレポートが、毎日Data Lockerで提供されます。
* **広告収益ポストバック**：ユーザーのデバイスで広告インプレッションが発生するたびに、AppsFlyerからパートナーに広告収益イベントの詳細を含むポストバックが送信されます。
* **ストア収益ポストバック**：購入イベントまたはサブスクリプションイベントが発生するたびに、AppsFlyerからパートナーに収益イベントの詳細を含むポストバックが送信されます。

</Accordion>

<div id="set-up-roi360-for-partners" />

## パートナー向けROI360の設定

UA Signalsレポートと、広告収益・ストア収益のポストバックを受信するために、パートナー側で必要な設定を説明します。

<div id="how-to-subscribe-to-the-roi360-ua-signals-report" />

<Accordion title="ROI360 UA Signalsレポートの利用を開始する">

パートナーがData Locker経由でレポートを受信できるようにするには、次の設定が必要です。

* パートナーは、Data Lockerで以下の手順を実施します。
  1. パートナーアカウントで<Anchor target="_blank" href="/partners/ja/docs/data-locker-for-partners#set-up-data-locker">Data Lockerを設定</Anchor>します。クラウドサービスへの接続、レポートの形式、出力する内容を設定してください。
  2. <Anchor target="_blank" href="/partners/ja/docs/ad-revenue-signals-for-ua-ad-networks#enable-the-ad-revenue-report">ROI360 UA Signalsレポートを有効にします</Anchor>。
* 広告主は、<Anchor target="_blank" href="/marketers/ja/docs/roi360-guide-ad-revenue-attribution#permission-to-get-ad-revenue-data">パートナーにレポートへのアクセス権限を付与</Anchor>する必要があります。

</Accordion>

<div id="how-to-receive-roi360-postbacks-from-appsflyer" />

<Accordion title="AppsFlyerからROI360のポストバックを受信する">

ポストバックを受信するには、AppsFlyerのパートナー連携担当チームに連絡してください。担当チームが、AppsFlyerプラットフォームでROIアプリ内収益ポストバックの値を設定します。

AppsFlyerのパートナーサポートに連絡するには、管理画面の<strong>［ヘルプ］</strong>メニューを開き、<strong>［サポートに問い合わせる］</strong>を選択してください。

<Image align="center" alt="alt" src="https://files.readme.io/02d80a38dfb950e01127ba8afa33dca1a8bbef9fe137fe11743afaad966244c8-17770060481809.gif" />

</Accordion>

<div id="roi360-ua-signals-report-for-ua-networks" />

## UAネットワーク向けROI360 UA Signalsレポート

このレポートは、網羅的で正確な収益データをCSV／Parquet形式で、UAパートナーのS3バケットに毎日配信します。データはイベント発生日の翌日（X+1）に提供されます。各レコードには、広告収益イベントをデバイス単位で集計したデータが入ります。

UA Signalsレポートは、広告収益ポストバックのようにリアルタイムでデータを提供するものではありません。一方、データの正確性と網羅性に優れています。インプレッションの収益額は、時間の経過とともに変わることがあるためです。特に、リアルタイム入札ではなく通常のCPM入札で販売された広告インプレッションの収益データで、この傾向が見られます。

<div id="what-are-the-report-data-sources" />

<Accordion title="レポートのデータソース">

広告主の連携方法に応じて、以下のいずれかからデータを取得します。

1. <Anchor target="_blank" href="/marketers/ja/docs/integrate-the-roi360-ad-revenue-sdk-api">AdRevenue SDK</Anchor>連携：パートナーがユーザーのデバイスに読み込んだインプレッション単位の収益データを、広告主が共有する方式です。データはほぼリアルタイムでAppsFlyerに送信されます。
2. S2S APIによるデバイス単位の連携：広告主がAppsFlyer管理画面の連携済みパートナーでパートナーの認証情報を設定すると、ROI360の広告収益機能が広告主に代わってデバイス単位の広告収益データを取得できます。
3. 上記2つを組み合わせ、速報性と正確性を両立する方式（Freshness to Accuracy）。**注意：** 広告主からAppsFlyerへのデータ送信は、広告主の権限設定と、広告主がROI360 Advancedの契約者であるかどうかによって異なります。

</Accordion>

<div id="what-data-processing-is-performed-on-the-report-data" />

<Accordion title="レポートデータの処理">

AppsFlyerのROI360広告収益機能は、以下の処理を行います。

1. データの正規化
2. インストールのメディアソースへのアトリビューションと、データへの追加情報の付与
3. 広告収益イベントの生成
4. イベントのデバイス単位での集計

</Accordion>

<div id="how-is-the-report-data-delivered" />

<Accordion title="レポートデータの配信方法">

デバイス単位のデータが、毎日Data Lockerのレポートに書き込まれます。

</Accordion>

<div id="what-is-the-report-data-freshness" />

<Accordion title="レポートデータの更新タイミング">

毎日21:00（<Anchor target="_blank" href="/marketers/ja/docs/about-data-freshness-and-timezone-support#daily">UTC</Anchor>）に、Data Lockerバケットのh=23フォルダーにデータが書き込まれます。

</Accordion>

<div id="what-are-the-report-fields" />

<Accordion title="レポートのフィールド">

| **フィールド** | **説明** |
| --- | --- |
| Version | UNIXタイムスタンプ（秒）。例：1661315124 |
| app\_id | AppsFlyerプラットフォーム上のアプリID。 |
| install\_time | インストールのタイムスタンプ。形式：YYYY-MM-DD HH:MM:SS。例：2020-08-16 11:22:33。iOS 14以降のデバイスで同意していないユーザーの場合、または広告主が高プライバシーモード（AP）を有効にしている場合、インストール時刻は最も近い正時に丸められます。 |
| campaign, campaign\_id, adset\_name, adset\_id, ad\_name, ad\_name, ad\_id, site\_id | ユーザー獲得がデータの受信先パートナーにアトリビューションされた場合にのみ、値が入ります。 |
| idfa, idfv, advertising\_id | 広告収益化イベントが複数ある場合、IDFA、IDFV、advertiser\_idなど、同じデバイスIDが複数の行に表示されることがあります。 iOS 14以降のデバイスで同意していないユーザーの場合、または広告主が高プライバシーモード（AP）を有効にしている場合は表示されません。 |
| platform | デバイスのプラットフォーム：iOS、Android、Windows Mobile。 |
| country | [ISO 3166（alpha-2）](https://www.iso.org/iso-3166-country-codes.html)に基づく国コード。例：US、CN。 |
| original\_url | iOS 14以降のデバイスで同意していないユーザーの場合、または広告主が高プライバシーモード（AP）を有効にしている場合は表示されません。ユーザー獲得がデータの受信先パートナーにアトリビューションされた場合にのみ、値が入ります。 |
| mediation\_network | 対象のインプレッションに関連付けられたメディエーションネットワーク。<Anchor target="_blank" href="/marketers/ja/docs/roi360-guide-ad-revenue-attribution#[closed-beta]-ua-signals-for-ad-networks">ネットワークの一覧を確認</Anchor> |
| ad\_unit | 2023年第3四半期に提供予定：対象のインプレッションに関連付けられた収益化用のad\_unit。 |
| placement | 2023年第3四半期に提供予定：対象のインプレッションに関連付けられた収益化用のplacement。 |

</Accordion>

<div id="download-the-report-data-sample" />

<Accordion title="レポートデータのサンプルをダウンロード">

[レポートをダウンロード](https://docs.google.com/spreadsheets/d/e/2PACX-1vSiPD52sbLAcl3mGbAFAiqsCZuSpUamrWP8n9BDyvI11DyNlckiKj-Peuo_fbSuIu-XnUxZqwAMEojT/pub?output=csv)

</Accordion>

<div id="in-app-ad-revenue-iaa-postbacks" />

## アプリ内広告収益（IAA）のポストバック

IAAポストバックは、AppsFlyerがパートナーに収益情報を送信するもう1つの方法です。 Ad Revenue UA Signalsレポートと比べた主な利点は速報性です。IAAの収益データをほぼリアルタイムで共有できます。これに対し、Ad Revenue UA Signalsレポートでは、イベント発生日の翌日（X+1）にデータが提供されます。

ただし、リアルタイムのデータは、X+1のデータと比べて正確性が劣ります。

* リアルタイムのIAAポストバックデータは、UA SignalsレポートのX+1のデータに比べ、正確性が平均で±5%低くなります。
* リアルタイムのIAAポストバックデータは、UA SignalsレポートのX+1のデータに比べ、網羅性が平均で±7%低くなります。

<div id="what-are-the-iaa-postback-data-sources" />

<Accordion title="IAAポストバックのデータソース は？">

IAAポストバックには、パートナーがユーザーのデバイスに読み込んだインプレッション単位のデータが使用されます。このデータは、広告主がデバイスに組み込んだROI360 Ad Revenue SDKを通じてAppsFlyerに共有されます。 SDK APIを使用すると、アプリ開発者は、インプレッション単位の収益データ（ILRD）、通貨、メディエーションプラットフォーム、収益化ソースなどのパラメータを含むインプレッションイベントを送信できます。

広告主のデバイスからAppsFlyerへのデータ送信は、広告主の権限設定と、広告主がROI360 Advancedの契約者であるかどうかによって異なります。

</Accordion>

<div id="what-processing-is-performed-on-the-iaa-postback-data" />

<Accordion title="IAAポストバックデータの処理">

AppsFlyer ROI360は、受信したインプレッション単位のデータごとに、以下の処理を行います。

1. データの正規化。
2. インストールのメディアソースへのアトリビューションと、データへの追加情報の付与。
3. **af\_ad\_revenue**イベントの生成。

</Accordion>

<div id="how-is-the-postback-data-delivered" />

<Accordion title="ポストバックデータの配信方法">

AppsFlyerとパートナーの既存のポストバック設定を通じて、イベントが追加パラメータとしてパートナーに送信されます。

</Accordion>

<div id="in-app-purchase-iap-postbacks" />

## アプリ内購入（IAP）のポストバック

ROI360のアプリ内購入ポストバックでは、各取引の検証と重複排除を行い、さらにストア手数料と売上税を差し引くことで、収益レポートの精度を高めます。

<div id="what-are-the-iap-postback-data-sources" />

<Accordion title="IAPポストバックのデータソース">

IAPポストバックには、以下のデータが使用されます。

1. デバイスでアプリ内購入または自動更新サブスクリプションのイベントが発生するたびに、ROI360 Purchase SDKが読み取る取引単位のデータ。
2. 受信した**App StoreおよびGoogle Play（RTDN）のサーバー通知**も、AppsFlyerの購入・サブスクリプション収益の処理ロジックによって処理されます。

   * SDKですでに報告されている取引の通知は、検証のうえ処理されます。
   * 未報告の取引に関する通知は、AppsFlyerに報告されません。

   **注意：** 広告主からAppsFlyerへのデータ送信は、広告主の権限設定と、広告主がROI360 Advancedの契約者であるかどうかによって異なります。

</Accordion>

<div id="what-data-processing-is-performed-on-the-iap-postback-data" />

<Accordion title="IAPポストバックデータの処理">

AppsFlyer ROI360は、受信した取引単位のデータごとに、以下の処理を行います。

1. AppsFlyerは、**該当するストアで購入またはサブスクリプションを検証**し、不正でないことを確認します。
   * 検証に成功すると、購入またはサブスクリプションを記録します。
   * レシートの検証に失敗した場合、イベントはブロックされたアプリ内イベントのローデータレポートに表示されます。このレポートはProtect360の契約者が利用できます。
2. iOSのファミリー共有に関連する取引も含め、取引の重複を排除します。
3. AppsFlyerは、ストア手数料と税金を考慮して<strong>純収益（True Revenue）</strong>を算出します。
4. 検証・処理済みの取引について、内部的な購入イベントまたはライフサイクルイベントを生成します。

</Accordion>

<div id="how-is-the-postback-delivered" />

<Accordion title="ポストバックの配信方法">

IAPイベントは、AppsFlyerとパートナーの既存のポストバック連携を通じてパートナーに送信されます。

</Accordion>

<div id="what-are-the-iap-events" />

<Accordion title="IAPイベントの種類">

ROI360の契約者は、以下の収益が発生するイベントの名前を共有できます。

**イベント名**

| **イベント名** | **説明** |
| --- | --- |
| af\_purchase | ユーザーが購入したときに記録されます。 |
| af\_purchase\_refund | 購入に対して払い戻しが行われたときに記録されます。 |
| af\_ars\_trial\_converted | トライアル期間の終了後、通常価格での更新が開始されたときに記録されます。 |
| af\_ars\_subscription\_started | 割引価格または通常価格のサブスクリプションが開始されたときに記録されます。 |
| af\_ars\_subscription\_resumed | 解約または払い戻し済みのサブスクリプションが、通常価格で再開されたときに記録されます。 |
| af\_ars\_subscription\_refunded | サブスクリプションの利用者に払い戻しが行われたときに記録されます。 |
| af\_ars\_subscription\_renewed | サブスクリプションが自動更新されたときに記録されます。 |
| af\_ars\_subscription\_xgraded | 利用者が別の製品にアップグレード、ダウングレード、またはクロスグレードしたときに記録されます。 |

</Accordion>

<div data-zendesk-anchors="introduction=%E3%81%AF%E3%81%98%E3%82%81%E3%81%AB 01H7T1DS6SNC7X8GX4DGXT4GC0=%E3%81%AF%E3%81%98%E3%82%81%E3%81%AB 01H7T1DS6TYHE3A4XWBDNHCFCZ=what-revenue-types-are-reported-to-the-partners 01H7T1DS6T82RWQ4BBWNPQ6BT2=how-does-appsflyer-provide-revenue-signals-to-ua-partners set-up-roi360-for-partners=%E3%83%91%E3%83%BC%E3%83%88%E3%83%8A%E3%83%BC%E5%90%91%E3%81%91roi360%E3%81%AE%E8%A8%AD%E5%AE%9A 01H7T1DS6TDA8CX1ZF3GGE4EHB=%E3%83%91%E3%83%BC%E3%83%88%E3%83%8A%E3%83%BC%E5%90%91%E3%81%91roi360%E3%81%AE%E8%A8%AD%E5%AE%9A 01H7T1DS6T0QFB6K6R78PMVVB2=how-to-subscribe-to-the-roi360-ua-signals-report 01H7T1DS6TBNJBBR6M98RTVMFF=how-to-receive-roi360-postbacks-from-appsflyer roi360-ua-signals-report-for-ua-networks=ua%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E5%90%91%E3%81%91roi360-ua-signals%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88 01H7T1DS6T93844DMZY744ECQE=ua%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E5%90%91%E3%81%91roi360-ua-signals%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88 01H7T1DS6T4AF6GTETE6HZMYF7=what-are-the-report-data-sources 01H7T1DS6TDNTYDY4JF70F40SV=what-data-processing-is-performed-on-the-report-data 01H7T1DS6T94V4674AMNVCD4T6=how-is-the-report-data-delivered 01H7T1DS6T4F0QV5VE8XZVV1RY=what-is-the-report-data-freshness 01H7T1DS6TYER08FGK9GDKHFEG=what-are-the-report-fields 01H7T1DS6TH98NT4KGKPR7DRDM=download-the-report-data-sample inapp-ad-revenue-iaa-postbacks=%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E5%BA%83%E5%91%8A%E5%8F%8E%E7%9B%8Aiaa%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF 01H7T1DS6T0CN30EC97VARN80D=%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E5%BA%83%E5%91%8A%E5%8F%8E%E7%9B%8Aiaa%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF 01H7T1DS6TCA8338NAD9Q8CJWW=what-are-the-iaa-postback-data-sources 01H7T1DS6TQ2G43HSQMH8Y6Q4H=what-processing-is-performed-on-the-iaa-postback-data 01H7T1DS6TQZA3W9KE3783G9G1=how-is-the-postback-data-delivered inapp-purchase-iap-postbacks=%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E8%B3%BC%E5%85%A5iap%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF 01H7T1DS6TH8AV2ZTY3M8ZXPYA=%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E8%B3%BC%E5%85%A5iap%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF 01H7T1DS6TGF4XEMD4CRBD8QS2=what-are-the-iap-postback-data-sources 01H7T1DS6T9W85F40QQ2497RNW=what-data-processing-is-performed-on-the-iap-postback-data 01H7T1DS6VAPRMCGZ9YCPTA9EQ=how-is-the-postback-delivered 01H7T1DS6VKE2G6XR02VF4TWH4=what-are-the-iap-events" />
