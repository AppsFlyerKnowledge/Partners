---
title: ユーザー獲得を担うアドネットワーク向けの広告収益データ
metadata:
  keywords:
    - Ad Network
    - Partner
    - ad revenue
    - Data Locker
    - Ad Networks
    - Partners
    - ROI360
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-michael-talapov
    - ROI360
    - Ad Networks
  created_at: '2021-06-21T13:39:13Z'
  edited_at: '2026-11-12T12:01:46Z'
  id: 4402898251409
  locale: ja
  section: Data Locker
  section_id: 6551591547409
  url: https://support.appsflyer.com/hc/ja/articles/4402898251409
---
> **概要：** ユーザー獲得を担うアドネットワークは、広告収益データを受け取り、顧客のユーザー獲得（UA）キャンペーンの最適化に活用できます。

アドネットワークは、ユーザーの広告収益に関する有用なデータを含むレポートをData Locker経由で受け取れます。対象には、自社で配信したキャンペーンで獲得したユーザーだけでなく、ほかの媒体から流入したユーザーも含まれます。

このデータをキャンペーンのターゲティングや最適化のアルゴリズムに取り込むことで、ユーザー獲得によって生じた収益の全体像を把握し、ROASを重視したキャンペーンの改善に活用できます。

<div id="set-the-ad-revenue-report-in-data-locker" />

## Data Lockerでの広告収益レポートの設定

Data Lockerで広告収益レポートを利用するには、以下の対応が必要です。

* アドネットワークが<Anchor target="_blank" href="/partners/ja/docs/data-locker-for-partners#set-up-data-locker">パートナー向けData Lockerの利用を開始</Anchor>します。
* アドネットワークが[レポート出力設定](#configure-the-report-output-settings)を行い、[広告収益レポートを有効](#enable-the-ad-revenue-report)にします。
* 広告主が、アドネットワークにレポートの閲覧権限を付与します。<Anchor target="_blank" href="/marketers/ja/docs/share-ad-revenue-data-with-partners#ua-signals-for-ad-networks">広告主向けの手順を確認する</Anchor>

<div id="configure-the-report-output-settings" />

<Accordion title="レポート出力設定">

以下の手順でレポートの出力を設定します。

1. AppsFlyerで、**［レポート］** > <strong>［Data Locker］</strong>に移動します。
2. <strong>［レポート出力設定］</strong>で、<strong>［レポートを送信］</strong>を有効にします。
3. レポートファイルの出力条件を設定します。
   * レポート形式（Parquet / CSV）
   * 圧縮方式（Snappy / GZIP / 非圧縮）
   * 1ファイルあたりの最大行数
4. レポートファイルの出力先として表示されるパスを確認します。パスは接続設定に基づいて決まります。接続の設定方法は、<Anchor target="_blank" href="/partners/ja/docs/data-locker-for-partners#set-up-data-locker">Data Lockerの設定</Anchor>を参照してください。

</Accordion>

<div id="enable-the-ad-revenue-report" />

<Accordion title="広告収益レポートの有効化">

1. <strong>［Data Lockerの出力内容］</strong>で、レポートの種類として<strong>広告収益［日次］</strong>を選択します。
2. <strong>［接続を保存］</strong>をクリックします。
3. 広告主からアドネットワークに、レポートの閲覧権限が付与されていることを確認します。
4. 手順は、<Anchor target="_blank" href="/marketers/ja/docs/roi360-guide-ad-revenue-attribution#permission-to-get-ad-revenue-data">「アドネットワークが広告収益データを取得できるようにする」</Anchor>を参照してください。

</Accordion>

<div id="report-specification" />

## レポートの仕様

<div id="report-considerations" />

<Accordion title="レポートの構成と形式">

* 形式：UAパートナーのS3バケットにCSV形式で配信されます。
* 集計単位：デバイスレベルのディメンションと指標を含みます。
* データの補完：メディエーションパートナーからの広告収益データに、UAを担うアドネットワークに関連するアトリビューションデータを追加します。当該アドネットワークに関係のないディメンションは除外されます。
* 更新頻度：<Anchor target="_blank" href="/marketers/ja/docs/about-data-freshness-and-timezone-support#ad-revenue">日次。ある日のデータは翌日に配信されます</Anchor>。毎日17:00（<Anchor target="_blank" href="/marketers/ja/docs/about-data-freshness-and-timezone-support#daily">UTC</Anchor>）に、Data Lockerバケットのh=23フォルダにデータが書き込まれます。
* 対象アプリ：広告主から権限が付与されているすべてのアプリのデータが、1つのレポートに含まれます。
* レポートには、インストール、リアトリビューション、リエンゲージメント、再インストールのすべてのコンバージョンタイプのデータが含まれます。
* 通貨：米ドル（USD）。イベント収益は、イベントの発生日に米ドルに換算されます。
* <Anchor target="_blank" href="https://docs.google.com/spreadsheets/d/e/2PACX-1vSoV1U_pMUoTFhIpyYQmUI1zQWArY19c8gMmsfpRiAaGXVZEG4WqgSC26u5-fv32j8ZQN4uxtNgVkYs/pub?output=csv">サンプルレポートを確認する</Anchor>

</Accordion>

<div id="report-structure" />

<Accordion title="レポートのフィールド">

| **フィールド** | **説明** |
| --- | --- |
| Version | 秒単位のUNIXタイムスタンプ。例：1661315124 |
| app\_id | AppsFlyer上のアプリID |
| install\_time | <ul><li>インストールのタイムスタンプ：YYYY-MM-DD HH:MM:SS<br />例：2020-08-16 11:22:33</li><li>iOS 14以降のデバイスで同意が得られていないユーザーの場合、または広告主が高プライバシーモード（AP）を有効にしている場合、インストール時刻は最も近い正時に丸められます。</li></ul> |
| campaign, campaign\_id, adset\_name, adset\_id, ad\_name, ad\_name, ad\_id, site\_id | ユーザー獲得のアトリビューション先が、データを受け取るパートナーである場合にのみ値が入ります。 |
| idfa, idfv, advertising\_id | <ul><li>広告収益イベントが複数発生した場合、IDFA、IDFV、advertiser\_idなどの同じデバイスIDが複数の行に表示されることがあります。</li><li>iOS 14以降のデバイスで同意が得られていないユーザーの場合、または広告主が高プライバシーモード（AP）を有効にしている場合、この値は表示されません。</li></ul> |
| platform | デバイスのプラットフォーム：iOS、Android、Windows Mobile |
| country | <Anchor target="_blank" href="https://www.iso.org/iso-3166-country-codes.html">ISO 3166（alpha-2）</Anchor>に準拠した国コード。例：US、CN |
| original\_url | <ul><li>iOS 14以降のデバイスで同意が得られていないユーザーの場合、または広告主が高プライバシーモード（AP）を有効にしている場合、この値は表示されません。</li><li>ユーザー獲得のアトリビューション先が、データを受け取るパートナーである場合にのみ値が入ります。</li></ul> |
| ad\_unit |  |
| placement |  |
| mediation\_network |  |
| engagement\_type |  |

指標：

| **フィールド** | **説明** |
| --- | --- |
| impressions | ユーザーに広告が表示された回数 |
| revenue\_usd | 当該デバイスIDから発生した1日あたりの収益（米ドル）。**注意**：収益額が小さい場合、指数表記で表示されます。例：8.00E-05 |

</Accordion>

<div data-zendesk-anchors="set-the-ad-revenue-report-in-data-locker=data-locker%E3%81%A7%E3%81%AE%E5%BA%83%E5%91%8A%E5%8F%8E%E7%9B%8A%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88%E3%81%AE%E8%A8%AD%E5%AE%9A h_01H8Y7ABGVR7BNHEYVFKPFM4JN=data-locker%E3%81%A7%E3%81%AE%E5%BA%83%E5%91%8A%E5%8F%8E%E7%9B%8A%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88%E3%81%AE%E8%A8%AD%E5%AE%9A h_01H8Y7ABGV2T6GBE9BHJQM6FDF=configure-the-report-output-settings h_01H8Y7ABGVW6Y5RY7CVNM3EJZR=enable-the-ad-revenue-report report-specification=%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88%E3%81%AE%E4%BB%95%E6%A7%98 h_01H8Y7ABGVXJ9ZQCJ8BR0DST6W=%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88%E3%81%AE%E4%BB%95%E6%A7%98 h_01H8Y7ABGV0G4GJBRKKGNBSEC5=report-considerations h_01H8Y7ABGV81X0VFWTRMXGHYSA=report-structure" />
